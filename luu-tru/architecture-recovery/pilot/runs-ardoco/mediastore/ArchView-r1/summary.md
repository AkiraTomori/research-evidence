# MediaStore: Consolidated Repository Report

## 1. Overview
MediaStore is a Java EE case study (GlassFish 4, EJB 3.2, JSF/PrimeFaces) from KIT's SDQ group. It is an MP3 upload/download service built from loosely coupled EJB components. It also serves as the reference implementation for a **Palladio Component Model (PCM)** performance and reliability model. The repo mirrors the SVN project (Implementation + Model only) and is licensed GPL v3.

The repository has two parts:
- **`Implementation/`**: the running Java EE system (Maven multi-module).
- **`Model/MediaStore3_Model`**: the PCM model of implementation v1.0, plus the simulation and analysis experiments run against it.

## 2. Implementation

### 2.1 Build structure
`mediastore-parent/pom.xml` aggregates the modules. Each functional component has an `ejb` module (code) and an `ear` module (packaging, deployed separately).

### 2.2 Components

| Module | Role |
|---|---|
| `mediastore.basic` | Shared library: data classes, interfaces, config, utilities |
| `mediastore.web` | JSF/PrimeFaces WAR: login, register, upload and download beans; `MainFilter` for session/redirect control |
| `ejb.facade` (`FacadeImpl`) | Single entry point for the web tier; delegates to usermanagement and mediamanagement |
| `ejb.usermanagement` | Registration and login; `SecurityUtil` does salted SHA-512 hashing |
| `ejb.userdbadapter` | JPA persistence of `User` (`DbManager`, `UserDBAdapterImpl`) |
| `ejb.mediamanagement` | Orchestrates upload and download; zips multi-file downloads via packaging |
| `ejb.mediaaccess` | JPA persistence of `Audio` metadata plus file-system storage; terminal element of the download chain |
| `ejb.packaging` | ZIP creation for multi-file downloads |
| `ejb.cache` | Guava cache (`CacheSingleton`, keyed by `IdAndBitrate`) |
| `ejb.reencoder` | Re-encodes MP3 to a target bitrate via the LAME executable |
| `ejb.tagwatermarking` | Writes the downloader's login into an MP3 comment tag (jaudiotagger) |
| `ejb.audiowatermarking` | Decodes to WAV, adds an inaudible low-amplitude sine signal encoding the login in binary (1 Hz or 10 kHz frequency-shift keying), then re-encodes. `WavFile` is third-party WAV I/O. |

### 2.3 Key infrastructure (`mediastore.basic`)
- **`BaseEJB`**: base class for all EJBs. `initRequiredInterface()` resolves a required interface via config and JNDI, and caches it. `isLocal()` reports whether the callee is in the same app.
- **`config/*`** (`Config`, `EJB`, `ProvidedInterface`, `RequiredInterface`, `InterfaceDetails`): runtime architecture description loaded with XStream from `ejbconfig.xml` (hardcoded `C:\ejbconfig.xml`). `config/Main` generates the file.
- **`ejbconfig.xml`**: declares which EJB provides and requires which interface, so wiring is **reconfigurable without a rebuild**, e.g. swapping the `IDownload` implementation behind MediaManagement.
- **`utils/JNDIUtil`, `PropertiesUtil`**: build `java:app/...` (local) or `java:global/...` (remote) JNDI names.
- **`data/FileContent`** (`FileContentLocal` / `FileContentRemote`): payload is either a temp-file `Path` or a `byte[]`; `convertIfNeeded()` switches depending on call locality.
- **`utils/FSUtil`, `LameUtil`**: temp-file handling and LAME invocation.
- **`GlobalConstantsContainer(.properties)`**: temp dir, audio storage dir, cache capacity.
- **`interfaces/*`**: business interfaces (`IFacade`, `IDownload`, `IMediaAccess`, `IPackaging`, `IUserManagement`, `IUserDBAdapter`, ...), each with `@Local` and `@Remote` variants.
- **`createDDL.sql` / `dropDDL.sql`**: schema scripts (in mediaaccess and userdbadapter).

### 2.4 Architecture
- **Layering**: Web → Facade → {UserManagement → UserDBAdapter → DB} and {MediaManagement → MediaAccess / Packaging / download chain}.
- **Pluggable download chain**: Cache, Reencoder, TagWatermarking and AudioWatermarking all implement `IDownload` and call a `next` `IDownload`, ending at `MediaAccess` (`IDownloadMediaAccess`). Order is set purely in `ejbconfig.xml`.
- **Local/remote duality**: each EJB can run in the same app (file-path passing) or on another host (byte arrays). A `local` flag propagates through every call, so one codebase supports single-server and distributed deployments, mirroring the PCM allocation variants.
- **Mixed persistence**: JPA (EclipseLink, JTA data source `jdbc/Mediastore`) for metadata; file system for audio.
- **Patterns**: Chain of Responsibility/Decorator (download pipeline), Facade, configuration-driven DI with Service Locator (`BaseEJB` + JNDI), Strategy/Adapter (Local/Remote content, DB adapter), Singleton (`CacheSingleton`, bean-managed transactions).

## 3. PCM Model (`Model/MediaStore3_Model`)

### 3.1 Model artifacts
- **`ms.repository`**: components (those above plus `DB`, `FileStorage`, `DownloadLoadBalancer`, `ParallelWatermarking`), interfaces and SEFFs. Resource demands are empirical `DoublePDF` distributions; internal failure probabilities are annotated.
- **`*.system`**: one assembly per variant: `base`, `cache`, `audio_wm`, `audio_wm_replicas`, `parallel_audio_wm_replicas`.
- **`*.allocation`**: component-to-server mappings, e.g. `distr_reenc` (reencoder on Server2), `audio_wm_distr` (dedicated watermarking server), plus replica and parallel variants.
- **`ms.resourceenvironment`**: three servers (processor-sharing CPU, MTTF about 12 years, MTTR 2 h) and a network link.
- **`*.usagemodel`**: `*_usage_all` (closed workload, population 2) and `*_usage_realistic` (open workload, `Exp(0.00004)`, 60% register, 80/20 download/upload, gamma-distributed user delays; rationale in `readme_ms_usage_realistic.txt`).
- **`representations.aird`**: Sirius diagram representations.
- **Middleware**: all runs use `Glassfish.repository` for both `mwRepositoryFile` and `rmiRepositoryFile`.

### 3.2 System variants evaluated
`base`, `cache`, `distr_reenc` (distributed re-encoder), `audio_wm`, `audio_wm dedicated replicas`, and `parallel audio_wm dedicated replicas`. The variants map to the modular EAR/EJB decomposition and compare each architectural alternative against the baseline for response time and reliability.

## 4. Experiment Layer (`launches/`)
Each Eclipse `.launch` file runs one variant under one workload on one engine. Names encode variant × workload × sample size (1k, 10k or 100k measurements) × engine.

| Launch type | Engine | Naming / notes |
|---|---|---|
| `SimuLaunching` | SimuCom (simulation) | `ms <variant> <usage> <N>.launch`; `simulateLinkingResources=true` |
| `SimuLizarLaunching` | SimuLizar (model interpreter) | `simulizar_` prefix; newer re-runs; `simulateLinkingResources=false`; project `MediaStore3_Model` |
| `PCMSolverLaunchConfigurationType.Reliability` | Analytical Markov solver (`POINTSOFFAILURE`) | `ms <variant> realistic Reliability.launch`; base, cache, `audio_wm`, `distr_reenc` |

**Workloads** (`usageFile`): `*_usage_all`, `*_usage_realistic`, and replica-specific realistic usage models for `audio_wm_replicas` and `parallel_audio_wm_replicas`.

**Notable settings**
- Shared across runs: EDP2 persistence, connector `ConnectorConfig.featureconfig`, 95% confidence level, batch size 200, minimum 60 batches. `useFixedSeed=false`; failure simulation is off.
- `ms base realistic Reliability.launch` is the only run with `doSensitivityAnalysis=true` (`ms_base.sensitivity`, output `sensitivity-results.txt`).
- `ms audio_wm realistic 100k.launch` is the only one with a confidence-interval stop condition, keyed on `RealisticUsageScenario`.
- The `simulizar_ms audio_wm all 1k/10k` launches add SimuLizar-specific attributes (`actionModelFile`, `monitorRepositoryFile`, `reconfigurationRulesFolder`, `serviceLevelObjectiveRepositoryFile`).
- `datasourceID` varies (0 for most, 3 for 100k and replica runs, 5 for `ms cache realistic 100k`). It is likely a persistence-backend selector, but this is unconfirmed.
- `.settings/org.eclipse.core.resources.prefs` sets UTF-8 for model and diagram files and hints at older model names (`mediastore-many-servers`, `mediastore-three-servers`).

## 5. Caveats and Issues

**Implementation**
- Windows-specific assumptions: `C:\` config path, `\\` separators, `lame.exe`.
- Prototype-level security: `UserDBAdapter.saveUser` forces `userExists = false` (`TODO: Remove me after performance tests`), so duplicate users are never rejected. `User.toString()` prints the password.
- Checked-in artifacts: `build/` and Eclipse `.classpath` files; one `build/classes/META-INF/persistence.xml` contains a hardcoded DB credential.
- Stale artifacts: old compiled RMI classes in `ejb.userdbadapter/build/classes`; an `EInterface` enum from an earlier design in `ejb.facade/build/classes/project/`.

**Model and experiments**
- Two project-name generations coexist: `MediaStore Model v3` (older) and `MediaStore3_Model` (newer). `simulizar_ms audio_wm dedicated replicas realistic 10k.launch` still references the old name and would likely fail to resolve.
- `distr_reenc` launches, including its Reliability run, reuse the `ms_base_usage_*` models rather than a dedicated usage model.
- Near-duplicate launch XML differing in only a few attributes makes the experiment matrix error-prone to maintain.

## 6. Summary
MediaStore pairs a runnable, configuration-reconfigurable EJB system with a matching PCM model. The same architectural alternatives (caching, re-encoding, tag and audio watermarking, replication, parallelism, local vs. distributed deployment) exist both in code and in the model. The launch matrix evaluates them with SimuCom, SimuLizar and the reliability solver. The main weaknesses are Windows-bound configuration, prototype security shortcuts and some stale artifacts and references.