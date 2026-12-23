# System Context

MediaStore is a Java EE case-study system for storing, managing, and distributing audio media. It is a reference architecture for component-based performance modeling (Palladio Component Model). Each business capability is an independently deployable EJB component, wrapped in its own EAR, and a web tier (WAR) provides the user interface. Shared contracts, data types, configuration, and utilities live in a common `basic` module.

**Primary actors**
- **Anonymous Visitor / Registered User**: registers, logs in, uploads audio files, browses the catalog, and downloads media. Downloads can be re-encoded and watermarked.
- **Performance Engineer / Researcher**: uses the system as a case study whose architecture mirrors the Palladio performance model and its test workloads.

**External systems**
- **Relational Database**: stores media metadata and file content, and user records. It is accessed through two separate adapters, one for media and one for users.
- **File System**: holds cached and temporary media files.
- **LAME Encoder**: a native MP3 encoder invoked for re-encoding.
- **Jakarta/Java EE Application Server**: provides JNDI, EJB containers, and web hosting.

**System responsibility**: provide a secure, observable, component-structured media distribution service. Each download is a pipeline of cache lookup, retrieval, re-encoding, watermarking, and packaging.

```mermaid
C4Context
    title System Context diagram for MediaStore
    Person(user, "User", "Registers, logs in, uploads and downloads audio media")
    Person(engineer, "Performance Engineer", "Uses MediaStore as a component-based case study for performance prediction")
    System(mediastore, "MediaStore", "Java EE system for storing, managing and distributing watermarked and re-encoded audio media")
    SystemDb_Ext(db, "Relational Database", "Stores media metadata, audio content and user accounts")
    System_Ext(fs, "File System", "Stores cache and temporary media files")
    System_Ext(lame, "LAME Encoder", "Native MP3 encoder for re-encoding")
    System_Ext(appserver, "Java EE Application Server", "Hosts EJB, EAR and WAR deployments; provides JNDI")
    Rel(user, mediastore, "Uses", "HTTPS")
    Rel(engineer, mediastore, "Analyzes and models")
    Rel(mediastore, db, "Reads and writes", "JDBC")
    Rel(mediastore, fs, "Reads and writes files")
    Rel(mediastore, lame, "Invokes", "Process execution")
    Rel(mediastore, appserver, "Is deployed on", "JNDI, EJB")
```

# Containers

The system is a distributed-component modular architecture. The Maven parent aggregates one shared library, ten EJB modules (each packaged as its own EAR), and one WAR. Components communicate through business interfaces with Local and Remote variants, resolved by JNDI. The `basic` module is the shared kernel: contracts, DTOs, exceptions, configuration, and utilities. No EJB depends on another EJB's implementation; dependencies point inward to the shared contracts in `basic`.

| Container | Responsibility |
|---|---|
| **Web Application (WAR)** | JSF-style UI: login, registration, upload, download, session handling, request filtering |
| **Facade EJB** | Single entry point for the web tier, orchestrating use cases |
| **User Management EJB** | Authentication, registration, security helpers |
| **User DB Adapter EJB** | Persistence gateway for user data |
| **Media Management EJB** | Upload and metadata workflow |
| **Media Access EJB** | Persistence and retrieval of audio and metadata |
| **Cache EJB** | Singleton download cache keyed by id and bitrate, plus maintenance |
| **Re-Encoder EJB** | Bitrate conversion through LAME |
| **Audio Watermarking EJB** | Embeds watermarks in WAV audio |
| **Tag Watermarking EJB** | Embeds watermarks in ID3 tags |
| **Packaging EJB** | Bundles processed files for delivery |
| **Basic Shared Library** | Interfaces, data types, exceptions, configuration, utilities |

```mermaid
C4Container
    title Container diagram for MediaStore
    Person(user, "User", "Uses MediaStore")
    System_Ext(lame, "LAME Encoder", "Native MP3 encoder")
    System_Ext(fs, "File System", "Cache and temp files")
    SystemDb_Ext(db, "Relational Database", "Media and user data")
    Container_Boundary(ms, "MediaStore") {
        Container(web, "Web Application", "WAR, JSF Managed Beans, Servlet Filter", "User interface and session handling")
        Container(facade, "Facade EJB", "EJB / EAR", "Use-case orchestration entry point")
        Container(um, "User Management EJB", "EJB / EAR", "Authentication and registration")
        Container(udb, "User DB Adapter EJB", "EJB / EAR", "User persistence gateway")
        Container(mm, "Media Management EJB", "EJB / EAR", "Upload and metadata workflow")
        Container(ma, "Media Access EJB", "EJB / EAR", "Audio and metadata persistence")
        Container(cache, "Cache EJB", "Singleton EJB / EAR", "Download cache")
        Container(re, "Re-Encoder EJB", "EJB / EAR", "Bitrate conversion")
        Container(aw, "Audio Watermarking EJB", "EJB / EAR", "WAV watermarking")
        Container(tw, "Tag Watermarking EJB", "EJB / EAR", "Tag watermarking")
        Container(pk, "Packaging EJB", "EJB / EAR", "Packaging of results")
        Container(basic, "Basic Shared Library", "Java JAR", "Contracts, DTOs, exceptions, config, utilities")
    }
    Rel(user, web, "Uses", "HTTPS")
    Rel(web, facade, "Invokes", "EJB via JNDI")
    Rel(web, basic, "Depends on")
    Rel(facade, um, "Delegates login and registration", "EJB")
    Rel(facade, mm, "Delegates upload and metadata", "EJB")
    Rel(facade, cache, "Looks up and stores downloads", "EJB")
    Rel(facade, ma, "Retrieves media", "EJB")
    Rel(facade, re, "Re-encodes", "EJB")
    Rel(facade, aw, "Watermarks audio", "EJB")
    Rel(facade, tw, "Watermarks tags", "EJB")
    Rel(facade, pk, "Packages", "EJB")
    Rel(um, udb, "Persists users", "EJB")
    Rel(mm, ma, "Stores media", "EJB")
    Rel(udb, db, "Reads and writes", "JDBC")
    Rel(ma, db, "Reads and writes", "JDBC")
    Rel(cache, fs, "Caches files")
    Rel(re, lame, "Invokes", "Process")
    Rel(facade, basic, "Depends on")
    Rel(um, basic, "Depends on")
    Rel(mm, basic, "Depends on")
    Rel(ma, basic, "Depends on")
    Rel(cache, basic, "Depends on")
    Rel(re, basic, "Depends on")
    Rel(aw, basic, "Depends on")
    Rel(tw, basic, "Depends on")
    Rel(pk, basic, "Depends on")
    Rel(udb, basic, "Depends on")
```

**Architectural styles**
- **Component-based, modular distributed architecture**: one deployable per component, coupled only through contracts.
- **Layered**: Web, then Facade, then Services, then Persistence adapters, then External.
- **Facade pattern**: the Facade EJB hides the download pipeline from the web tier.
- **Pipes-and-filters** for downloads: cache, access, re-encode, watermark, package.
- **Ports and adapters**: the `IUserDBAdapter` and `IMediaAccess` contracts isolate persistence.
- **Shared kernel**: `basic` is the only module every container may depend on.

## Container: Basic Shared Library

```mermaid
C4Component
    title Component diagram for Basic Shared Library
    Container_Boundary(basic, "Basic Shared Library") {
        Component(interfaces, "Interfaces", "Java interfaces", "Business, Local and Remote contracts for every EJB")
        Component(data, "Data", "DTOs", "AudioFile, AudioFileInfo, FileContent, CurrentUser, UserRegData")
        Component(exceptions, "Exceptions", "Exception hierarchy", "AppException and specialized failures")
        Component(config, "Config", "Annotations and loader", "Declares provided and required interfaces, global constants, bootstrap")
        Component(utils, "Utils", "Helpers", "FSUtil, LameUtil, JNDIUtil, PropertiesUtil")
        Component(base, "BaseEJB", "Base class", "Common EJB behavior, service lookup and config access")
    }
    Rel(interfaces, data, "Uses")
    Rel(interfaces, exceptions, "Declares")
    Rel(utils, config, "Reads settings from")
    Rel(utils, data, "Uses")
    Rel(utils, exceptions, "Throws")
    Rel(config, interfaces, "Describes")
    Rel(base, interfaces, "Implements")
    Rel(base, config, "Uses")
    Rel(base, utils, "Uses")
    Rel(data, utils, "Uses")
```

Interfaces are the architectural center (fan-in 13). Config drives interface wiring, with annotations that record provided and required interfaces so the architecture is declared in code and matches the performance model.

## Container: Web Application

```mermaid
C4Component
    title Component diagram for Web Application
    Container(facade, "Facade EJB", "EJB", "Use-case entry point")
    Container(basic, "Basic Shared Library", "JAR", "Contracts and DTOs")
    Container_Boundary(web, "Web Application") {
        Component(filter, "MainFilter", "Servlet Filter", "Request interception, session and authentication guarding")
        Component(mgr, "WebBeanManager", "Managed bean support", "Resolves the facade and shares service references")
        Component(login, "LoginBean", "JSF Managed Bean", "Login flow")
        Component(reg, "RegisterBean", "JSF Managed Bean", "Registration flow")
        Component(up, "UploadBean", "JSF Managed Bean", "Upload flow")
        Component(down, "DownloadBean", "JSF Managed Bean", "Download flow")
        Component(sess, "SessionBean", "Session-scoped bean", "Holds current user state")
        Component(wutil, "Web Utils", "SessionUtil, MessageUtil", "Session access and UI messages")
    }
    Rel(filter, sess, "Checks session")
    Rel(login, mgr, "Uses")
    Rel(reg, mgr, "Uses")
    Rel(up, mgr, "Uses")
    Rel(down, mgr, "Uses")
    Rel(login, sess, "Updates")
    Rel(login, wutil, "Uses")
    Rel(down, wutil, "Uses")
    Rel(mgr, facade, "Looks up and invokes", "JNDI / EJB")
    Rel(mgr, basic, "Uses interfaces, DTOs and exceptions")
```

The beans are thin controllers. Business logic is excluded from the web tier and reached through the facade, which keeps the UI replaceable.

## Container: Facade EJB

```mermaid
C4Component
    title Component diagram for Facade EJB
    Container(web, "Web Application", "WAR", "Caller")
    Container(svc, "Service EJBs", "EJB", "User, Media, Cache, Re-Encoder, Watermarking, Packaging")
    Container(basic, "Basic Shared Library", "JAR", "Contracts")
    Container_Boundary(f, "Facade EJB") {
        Component(impl, "FacadeImpl", "Stateless Session Bean", "Implements IFacade and orchestrates login, registration, upload and the download pipeline")
    }
    Rel(web, impl, "Calls", "IFacadeLocal/Remote")
    Rel(impl, svc, "Delegates via contracts", "JNDI")
    Rel(impl, basic, "Implements contracts, maps exceptions")
```

## Container: User Management EJB

```mermaid
C4Component
    title Component diagram for User Management EJB
    Container(udb, "User DB Adapter EJB", "EJB", "Persistence")
    Container(basic, "Basic Shared Library", "JAR", "Contracts")
    Container_Boundary(um, "User Management EJB") {
        Component(impl, "UserManagementImpl", "Stateless Session Bean", "Implements IUserManagement: authentication and registration")
        Component(sec, "SecurityUtil", "Helper", "Password hashing and credential checks")
    }
    Rel(impl, sec, "Uses")
    Rel(impl, udb, "Persists through IUserDBAdapter")
    Rel(impl, basic, "Implements contracts, DTOs, exceptions")
```

## Container: User DB Adapter EJB

```mermaid
C4Component
    title Component diagram for User DB Adapter EJB
    SystemDb_Ext(db, "Relational Database", "User tables")
    Container(basic, "Basic Shared Library", "JAR", "Contracts")
    Container_Boundary(u, "User DB Adapter EJB") {
        Component(impl, "UserDBAdapterImpl", "Stateless Session Bean", "Implements IUserDBAdapter; user CRUD")
        Component(dbm, "DbManager", "Connection manager", "JDBC connection handling")
        Component(user, "User", "Entity", "User persistence model")
    }
    Rel(impl, dbm, "Uses")
    Rel(impl, user, "Maps to")
    Rel(dbm, db, "Connects", "JDBC")
    Rel(impl, basic, "Implements contracts, throws DbException")
```

## Container: Media Management EJB

```mermaid
C4Component
    title Component diagram for Media Management EJB
    Container(ma, "Media Access EJB", "EJB", "Persistence")
    Container(basic, "Basic Shared Library", "JAR", "Contracts")
    Container_Boundary(m, "Media Management EJB") {
        Component(impl, "MediaManagementImpl", "Stateless Session Bean", "Implements IMediaManagement: upload validation and file listing")
    }
    Rel(impl, ma, "Stores and queries via IMediaAccess")
    Rel(impl, basic, "Implements contracts, DTOs")
```

## Container: Media Access EJB

```mermaid
C4Component
    title Component diagram for Media Access EJB
    SystemDb_Ext(db, "Relational Database", "Media tables")
    Container(basic, "Basic Shared Library", "JAR", "Contracts")
    Container_Boundary(m, "Media Access EJB") {
        Component(impl, "MediaAccessImpl", "Stateless Session Bean", "Implements IMediaAccess and IMediaAccessMaintenance")
        Component(dbm, "DbManager", "Connection manager", "JDBC connection handling")
        Component(audio, "Audio", "Entity", "Audio persistence model")
    }
    Rel(impl, dbm, "Uses")
    Rel(impl, audio, "Maps to")
    Rel(dbm, db, "Connects", "JDBC")
    Rel(impl, basic, "Implements contracts, DTOs, exceptions")
```

## Container: Cache EJB

```mermaid
C4Component
    title Component diagram for Cache EJB
    System_Ext(fs, "File System", "Cached files")
    Container(basic, "Basic Shared Library", "JAR", "Contracts, config, utilities")
    Container_Boundary(c, "Cache EJB") {
        Component(impl, "CacheImpl", "Stateless Session Bean", "Implements IDownloadCache and ICacheMaintenance")
        Component(single, "CacheSingleton", "Singleton Session Bean", "Shared cache state")
        Component(key, "IdAndBitrate", "Value object", "Composite cache key")
    }
    Rel(impl, single, "Reads and writes")
    Rel(single, key, "Indexes by")
    Rel(single, fs, "Persists cached files")
    Rel(impl, basic, "Implements contracts, uses config")
```

## Container: Re-Encoder EJB

```mermaid
C4Component
    title Component diagram for Re-Encoder EJB
    System_Ext(lame, "LAME Encoder", "Native MP3 encoder")
    Container(basic, "Basic Shared Library", "JAR", "Contracts and utilities")
    Container_Boundary(r, "Re-Encoder EJB") {
        Component(impl, "ReEncoderImpl", "Stateless Session Bean", "Implements IDownloadReEncoder; converts bitrate")
    }
    Rel(impl, lame, "Invokes via LameUtil", "Process")
    Rel(impl, basic, "Uses contracts, FSUtil, LameUtil, ConversionException")
```

## Container: Audio Watermarking EJB

```mermaid
C4Component
    title Component diagram for Audio Watermarking EJB
    Container(basic, "Basic Shared Library", "JAR", "Contracts and utilities")
    Container_Boundary(a, "Audio Watermarking EJB") {
        Component(impl, "AudioWatermarkingImpl", "Stateless Session Bean", "Implements IDownloadAudioWatermarking")
        Component(wav, "WavFile", "Codec", "Reads and writes WAV samples")
        Component(wex, "WavFileException", "Exception", "WAV format errors")
    }
    Rel(impl, wav, "Uses")
    Rel(wav, wex, "Throws")
    Rel(impl, basic, "Implements contracts, uses utilities")
```

## Container: Tag Watermarking EJB

```mermaid
C4Component
    title Component diagram for Tag Watermarking EJB
    Container(basic, "Basic Shared Library", "JAR", "Contracts and DTOs")
    Container_Boundary(t, "Tag Watermarking EJB") {
        Component(impl, "TagWatermarkingImpl", "Stateless Session Bean", "Implements IDownloadTagWatermarking")
    }
    Rel(impl, basic, "Implements contracts, uses DTOs and exceptions")
```

## Container: Packaging EJB

```mermaid
C4Component
    title Component diagram for Packaging EJB
    Container(basic, "Basic Shared Library", "JAR", "Contracts and utilities")
    Container_Boundary(p, "Packaging EJB") {
        Component(impl, "PackagingImpl", "Stateless Session Bean", "Implements IPackaging; bundles files for delivery")
    }
    Rel(impl, basic, "Implements contracts, uses DTOs and FSUtil")
```

# Components

The component diagrams above are grouped per container. The cross-container design rules they share:

- **Contract-first interfaces**: every EJB has a business interface plus Local and Remote variants. A provider can be swapped or relocated from in-VM to remote without code changes in its callers.
- **Dependency inversion**: implementations depend on `basic.interfaces`, `basic.data`, and `basic.exceptions`, never on each other. The facade's calls to the services go through contracts and JNDI lookups.
- **Centralized exception model**: `AppException` is the root of the error hierarchy. `DbException`, `ConversionException`, `FailedUploadException`, and `FailedDownloadException` carry domain meaning across component boundaries.
- **Declarative architecture metadata**: `ProvidedInterface`, `RequiredInterface`, and `InterfaceDetails` annotations in `config` keep the deployed structure consistent with the architectural model.
- **Mild cycles in the shared kernel**: `basic` packages reference each other (for example `data` to `utils`, `utils` to `config`). The shared library is treated as a single cohesive unit, so this is accepted rather than layered strictly.
- **Isolated persistence**: only the Media Access and User DB Adapter EJBs touch the database, so schema changes stay local.
- **Tradeoff**: fine-grained deployment units give per-component scaling, replaceability, and model fidelity for performance analysis. The costs are lookup overhead and the packaging complexity of eleven deployables.