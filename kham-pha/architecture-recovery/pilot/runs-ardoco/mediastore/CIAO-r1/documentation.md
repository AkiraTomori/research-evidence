% 3.1 — Architecture Overview – Component Diagram
# 3.1 Architecture Overview - Component Diagram

## 3.1.1 Purpose and Scope

This section gives the structural, component-level view of the MediaStore system as it exists in the source code. It identifies every deployable component, the business interfaces each one provides and requires, the shared library on which all of them depend, and the external resources they use. It is meant to be read alongside the deployment and runtime views, and every element in it can be traced to a class or configuration entry in the repository.

The system is a Java EE application split into one shared library project (`mediastore.basic`), ten EJB modules and one JSF web module (`mediastore.web`). The EJB modules are `audiowatermarking`, `cache`, `facade`, `mediaaccess`, `mediamanagement`, `packaging`, `reencoder`, `tagwatermarking`, `userdbadapter` and `usermanagement`.

A distinctive property of this architecture is that components do not reference each other at compile time. Each EJB extends `BaseEJB` and asks for a *required interface* by name. A runtime configuration (`ejbconfig.xml`, parsed by XStream) binds that name to a *provided interface* of another EJB, and `JNDIUtil` then resolves the binding through JNDI. The diagrams below therefore show the default wiring produced by `mediastore.basic.config.Main`, which writes the configuration file. The actual wiring is data-driven and can be changed by editing that file.

## 3.1.2 System-Level Component Diagram

Figure 3.1-1 (`fig-3-1-1-system-component-diagram`) shows all runtime components, their provided and required business interfaces under the default configuration, and their external resources.

```plantuml
@startuml fig-3-1-1-system-component-diagram
title MediaStore - System Component Diagram (default configuration from Main.java)
skinparam componentStyle uml2
skinparam shadowing false
left to right direction

rectangle "Web Tier" as WEBTIER {
  component "mediastore.web\n(JSF/PrimeFaces beans, MainFilter)" as WEB <<JSF web module>>
}

rectangle "EJB Tier (one EAR per EJB: mediastore.ear.*)" as EJBTIER {
  component "facade" as FAC <<Stateless EJB>>
  component "usermanagement" as UM <<Stateless EJB>>
  component "userdbadapter" as UDA <<Stateless EJB + JPA>>
  component "mediamanagement" as MM <<Stateless EJB>>
  component "mediaaccess" as MA <<Stateless EJB + JPA>>
  component "packaging" as PK <<Stateless EJB>>
  component "cache" as CA <<Stateless EJB + Singleton>>
  component "reencoder" as RE <<Stateless EJB>>
  component "tagwatermarking" as TW <<Stateless EJB>>
  component "audiowatermarking" as AW <<Stateless EJB>>
}

component "mediastore.basic\n(shared library: BaseEJB, config, data,\nexceptions, interfaces, utils)" as BASIC <<Java library>>

database "Persistence unit 'Mediastore'\n(tables: Audio, User)" as DB
folder "Audio repository directory\n(FILE_DIR_PATH)" as REPO
folder "Temp directory\n(TEMP_DIR_PATH)" as TMP
component "LAME executable\n(lame / lame.exe)" as LAME <<external program>>
artifact "ejbconfig.xml" as CFG
artifact "GlobalConstantsContainer.properties" as PROPS

() "IFacade" as IFacade
() "IUserManagement" as IUserManagement
() "IUserDBAdapter" as IUserDBAdapter
() "IMediaManagement" as IMediaManagement
() "IMediaAccess" as IMediaAccess
() "IDownloadMediaAccess" as IDownloadMediaAccess
() "IMediaAccessMaintenance" as IMediaAccessMaintenance
() "IPackaging" as IPackaging
() "IDownloadCache" as IDownloadCache
() "ICacheMaintenance" as ICacheMaintenance
() "IDownloadReEncoder" as IDownloadReEncoder
() "IDownloadTagWatermarking" as IDownloadTagWatermarking
() "IDownloadAudioWatermarking" as IDownloadAudioWatermarking

IFacade -- FAC
IUserManagement -- UM
IUserDBAdapter -- UDA
IMediaManagement -- MM
IMediaAccess -- MA
IDownloadMediaAccess -- MA
IMediaAccessMaintenance -- MA
IPackaging -- PK
IDownloadCache -- CA
ICacheMaintenance -- CA
IDownloadReEncoder -- RE
IDownloadTagWatermarking -- TW
IDownloadAudioWatermarking -- AW

WEB ..> IFacade : requires IFacade
FAC ..> IUserManagement : requires
FAC ..> IMediaManagement : requires
UM ..> IUserDBAdapter : requires
MM ..> IMediaAccess : requires
MM ..> IPackaging : requires
MM ..> IDownloadMediaAccess : requires IDownload
CA ..> IDownloadMediaAccess : requires IDownload
RE ..> IDownloadMediaAccess : requires IDownload
TW ..> IDownloadMediaAccess : requires IDownload
AW ..> IDownloadMediaAccess : requires IDownload

MA --> DB : JPA (entity Audio)
UDA --> DB : JPA (entity User)
MA --> REPO : read/write mp3
RE --> LAME : exec
AW --> LAME : exec

WEBTIER ..> BASIC : uses
EJBTIER ..> BASIC : extends BaseEJB, uses
BASIC ..> CFG : loads (XStream)
BASIC ..> PROPS : loads (java.util.Properties)
BASIC ..> TMP : temp files

note bottom of EJBTIER
  IDownload is a generic required interface.
  In the default configuration it is bound to
  IDownloadMediaAccess for MM, CA, RE, TW and AW.
  The provided IDownloadCache, IDownloadReEncoder,
  IDownloadTagWatermarking and IDownloadAudioWatermarking
  interfaces are not bound by default. They can be chained
  by editing ejbconfig.xml.
end note
@enduml
```

The diagram shows a layered call structure. The web module calls only `IFacade`. The facade delegates to user management and media management. User management calls the user database adapter, which is the only EJB besides media access that touches the database. Media management is the orchestrator for uploads and downloads: it calls media access for persistence, the packaging component for multi-file downloads, and the head of the download chain.

The download chain is the most flexible part of the design. `cache`, `reencoder`, `tagwatermarking` and `audiowatermarking` all provide a specialization of `IDownload` and all require `IDownload`, so they can be stacked in any order on top of `mediaaccess`.

## 3.1.3 Component Inventory

The table below lists every runtime component and its realizing classes. "Required (default)" refers to the wiring written by `Main.java`.

| Component | Module (source folder) | Type | Provided interfaces | Required (default) | Realizing classes |
|---|---|---|---|---|---|
| mediastore.web | mediastore.web (src, WebContent) | JSF web module | none (serves HTTP pages) | IFacade | DownloadBean, LoginBean, RegisterBean, SessionBean, UploadBean, WebBeanManager, MainFilter, MessageUtil, SessionUtil, resources/style.css |
| facade | mediastore.ejb.facade (src) | Stateless EJB | IFacade | IUserManagement, IMediaManagement | FacadeImpl |
| usermanagement | mediastore.ejb.usermanagement (ejbModule) | Stateless EJB | IUserManagement | IUserDBAdapter | UserManagementImpl, SecurityUtil |
| userdbadapter | mediastore.ejb.userdbadapter (src) | Stateless EJB with JPA | IUserDBAdapter | none | UserDBAdapterImpl, DbManager (Stateless), User (JPA entity) |
| mediamanagement | mediastore.ejb.mediamanagement (src) | Stateless EJB | IMediaManagement | IMediaAccess, IPackaging, IDownload | MediaManagementImpl |
| mediaaccess | mediastore.ejb.mediaaccess (src) | Stateless EJB with JPA | IMediaAccess, IDownloadMediaAccess, IMediaAccessMaintenance | none | MediaAccessImpl, DbManager (Stateless), Audio (JPA entity) |
| packaging | mediastore.ejb.packaging (src) | Stateless EJB | IPackaging | none | PackagingImpl |
| cache | mediastore.ejb.cache (ejbModule) | Stateless EJB plus Singleton | IDownloadCache, ICacheMaintenance | IDownload | CacheImpl, CacheSingleton (Singleton, LocalBean, bean-managed transactions), IdAndBitrate |
| reencoder | mediastore.ejb.reencoder (src) | Stateless EJB | IDownloadReEncoder | IDownload | ReEncoderImpl |
| tagwatermarking | mediastore.ejb.tagwatermarking (src) | Stateless EJB | IDownloadTagWatermarking | IDownload | TagWatermarkingImpl |
| audiowatermarking | mediastore.ejb.audiowatermarking (src) | Stateless EJB | IDownloadAudioWatermarking | IDownload | AudioWatermarkingImpl, WavFile, WavFileException |
| mediastore.basic | mediastore.basic (src) | Shared Java library | not applicable | not applicable | packages config, data, exceptions, interfaces, utils, and class BaseEJB |

## 3.1.4 Business Interface Catalogue

Every business interface extends the marker interface `IBusinessInterface`, which itself extends `Serializable`. Each interface has a `Local` and a `Remote` variant that adds only the `@Local` or `@Remote` annotation, and the providing EJB implements both. The table lists all interfaces defined in `mediastore.basic.interfaces`.

| Interface (Local and Remote variants exist) | Operations | Provider | Consumers (default) |
|---|---|---|---|
| IFacade | register, login, getFileList, downloadTest, upload, download | facade | mediastore.web via WebBeanManager |
| IUserManagement | register, login | usermanagement | facade |
| IUserDBAdapter | addUser, getUserData, removeAllData | userdbadapter | usermanagement |
| IMediaManagement | upload, getFileList, download | mediamanagement | facade |
| IMediaAccess | upload, getFileList | mediaaccess | mediamanagement |
| IMediaAccessMaintenance | removeAllData, trimToPayload | mediaaccess | no consumer in the code base |
| IPackaging | zip | packaging | mediamanagement |
| ICacheMaintenance | clear | cache | no consumer in the code base |
| IDownload (base type, no Local/Remote variant of its own) | download | abstract base of the five interfaces below | mediamanagement, cache, reencoder, tagwatermarking, audiowatermarking, as the required interface named IDownload |
| IDownloadMediaAccess | inherits download | mediaaccess | bound to every IDownload requirement by default |
| IDownloadCache | inherits download | cache | not bound by default |
| IDownloadReEncoder | inherits download | reencoder | not bound by default |
| IDownloadTagWatermarking | inherits download | tagwatermarking | not bound by default |
| IDownloadAudioWatermarking | inherits download | audiowatermarking | not bound by default |

## 3.1.5 Internal Structure of the Shared Library

Figure 3.1-2 (`fig-3-1-2-basic-library-components`) shows the internal dependencies among the packages of `mediastore.basic`.

```plantuml
@startuml fig-3-1-2-basic-library-components
title mediastore.basic - Internal Component Diagram
skinparam componentStyle uml2
skinparam shadowing false

rectangle "mediastore.basic" {
  component "BaseEJB\n(initRequiredInterface, isLocal)" as BASEEJB
  component "config\nConfig, EJB, ProvidedInterface,\nRequiredInterface, InterfaceDetails,\nGlobalConstantsContainer, Main" as CONFIG
  component "interfaces\nIBusinessInterface and all\nI*, I*Local, I*Remote" as IFACES
  component "data\nAudioFile, AudioFileInfo, CurrentUser,\nUserRegData, FileContent,\nFileContentLocal, FileContentRemote" as DATA
  component "exceptions\nAppException, DbException,\nBadLoginDataException, ConversionException,\nFailedDownloadException, FailedUploadException,\nPropertiesException, UnknownServerException,\nUserAlreadyExistsException" as EXC
  component "utils\nFSUtil, JNDIUtil,\nLameUtil, PropertiesUtil" as UTILS
}

component "XStream" as XSTREAM <<third party>>
component "Apache Commons IO / Lang3" as COMMONS <<third party>>
component "javax.ejb, javax.naming" as JEE <<Java EE API>>

BASEEJB ..> CONFIG : loadConfig, EJB, InterfaceDetails
BASEEJB ..> IFACES : IBusinessInterface
BASEEJB ..> UTILS : JNDIUtil.find
CONFIG ..> IFACES : InterfaceDetails
CONFIG ..> XSTREAM : XML (de)serialization
UTILS ..> CONFIG : EJB, ProvidedInterface,\nGlobalConstantsContainer
UTILS ..> DATA : FileContent types
UTILS ..> EXC : ConversionException
UTILS ..> COMMONS : LameUtil
UTILS ..> JEE : JNDI InitialContext
DATA ..> UTILS : FileContent uses FSUtil
IFACES ..> DATA
IFACES ..> EXC
IFACES ..> JEE : @Local, @Remote
@enduml
```

Within the library, `config` models the wiring: `EJB` describes a deployed bean (name, host, port, application, module and bean name), `ProvidedInterface` and `RequiredInterface` describe its contracts, and `InterfaceDetails` caches a resolved proxy together with its local/remote flag. `GlobalConstantsContainer` reads the properties `TEMP_DIR_PATH`, `FILE_DIR_PATH` and `CACHE_CAPACITY` from `GlobalConstantsContainer.properties`, and reloads the file when its modification time changes.

`BaseEJB.initRequiredInterface` reloads the configuration, finds the required interface of the calling EJB, and compares the application name and host of caller and callee. When both are equal, `JNDIUtil` builds a `java:app/...Local` name, and otherwise a `java:global/<app>/<module>/<bean>!<interface>Remote` name. A previously resolved proxy is reused when the same binding is requested again.

The `data` package contains the transfer objects. `FileContent` is an abstract class with two concrete forms, `FileContentLocal` (a file path) and `FileContentRemote` (a byte array). Its `convertIfNeeded` method converts between the two forms depending on whether the next hop is local or remote.

## 3.1.6 Internal Structure of the Web Module

Figure 3.1-3 (`fig-3-1-3-web-module-components`) shows the web module.

```plantuml
@startuml fig-3-1-3-web-module-components
title mediastore.web - Internal Component Diagram
skinparam componentStyle uml2
skinparam shadowing false

rectangle "mediastore.web" {
  component "SessionBean\n(session scope)" as SB
  component "LoginBean\n(view scope)" as LB
  component "RegisterBean\n(request scope default)" as RB
  component "UploadBean\n(view scope)" as UB
  component "DownloadBean\n(view scope)" as DB
  component "WebBeanManager\n(with private nested WebBean)" as WBM
  component "MainFilter\n(servlet Filter)" as MF
  component "MessageUtil" as MU
  component "SessionUtil" as SU
  artifact "resources/style.css" as CSS
}

component "mediastore.basic\n(BaseEJB, IFacade, data, FSUtil)" as BASIC
component "PrimeFaces\n(UploadedFile, StreamedContent)" as PF <<third party>>
component "JSF / Servlet API" as JSF <<Java EE API>>
component "facade EJB" as FACADE

LB ..> SB : managed property
UB ..> SB : managed property
UB ..> DB : managed property
DB ..> SB : managed property
LB ..> WBM
RB ..> WBM
UB ..> WBM
DB ..> WBM
LB ..> MU
RB ..> MU
UB ..> MU
DB ..> MU
MF ..> SB : reads session attribute 'sessionBean'
WBM ..> BASIC : WebBean extends BaseEJB
WBM ..> FACADE : IFacade proxy via JNDI
UB ..> BASIC : FSUtil, AudioFile
DB ..> BASIC : FileContent
UB ..> PF
DB ..> PF
MU ..> JSF
MF ..> JSF
SU ..> JSF
@enduml
```

`WebBeanManager` wraps a private nested class `WebBean`, which extends `BaseEJB` with the EJB name `webbean`. This gives the web layer the same configuration-driven JNDI lookup as the EJBs. The configuration entry for `webbean` has empty application and module names and requires `IFacade`. `MainFilter` redirects unauthenticated users to the login page, redirects authenticated users away from the login and register pages, and removes the session bean on logout. `SessionUtil` is present but is not referenced by any other class in the code base.

## 3.1.7 Internal Structure of the EJB Components with More Than One Class

Figure 3.1-4 (`fig-3-1-4-ejb-internal-components`) shows the EJB modules that contain collaborating classes. The remaining modules (`facade`, `mediamanagement`, `packaging`, `reencoder`, `tagwatermarking`) consist of a single implementation class, as listed in the inventory table.

```plantuml
@startuml fig-3-1-4-ejb-internal-components
title EJB Modules with Internal Collaborators
skinparam componentStyle uml2
skinparam shadowing false

rectangle "cache" {
  component "CacheImpl" as CIMPL
  component "CacheSingleton" as CSING
  component "IdAndBitrate" as IDB
}
rectangle "mediaaccess" {
  component "MediaAccessImpl" as MAIMPL
  component "DbManager (mediaaccess)" as MADB
  component "Audio (entity)" as AUDIO
}
rectangle "userdbadapter" {
  component "UserDBAdapterImpl" as UDIMPL
  component "DbManager (userdbadapter)" as UDDB
  component "User (entity)" as USER
}
rectangle "usermanagement" {
  component "UserManagementImpl" as UMIMPL
  component "SecurityUtil" as SEC
}
rectangle "audiowatermarking" {
  component "AudioWatermarkingImpl" as AWIMPL
  component "WavFile" as WAV
  component "WavFileException" as WAVEX
}

component "Guava Cache" as GUAVA <<third party>>
component "jaudiotagger" as JAT <<third party>>
component "mediastore.basic\n(GlobalConstantsContainer, FSUtil, LameUtil)" as BASIC
database "Persistence unit 'Mediastore'" as PU

CIMPL ..> CSING : @EJB injection
CIMPL ..> IDB : cache key
CSING ..> IDB
CSING ..> GUAVA
CSING ..> BASIC : cache capacity
MAIMPL ..> MADB : @EJB injection
MADB ..> AUDIO
MADB ..> PU : @PersistenceContext
MAIMPL ..> BASIC : file dir, FSUtil
UDIMPL ..> UDDB : @EJB injection
UDDB ..> USER
UDDB ..> PU : @PersistenceContext
UMIMPL ..> SEC : hashing, verification
AWIMPL ..> WAV
WAV ..> WAVEX
AWIMPL ..> JAT : tag copy
AWIMPL ..> BASIC : LameUtil, FSUtil
@enduml
```

The responsibilities of the collaborators are as follows. `CacheSingleton` holds a Guava cache with a maximum size taken from `CACHE_CAPACITY`, keyed by `IdAndBitrate`, and counts hits and misses. `DbManager` in `mediaaccess` persists and queries `Audio` entities through named queries, including `findAll`, `findByID`, `clear`, `clearExceptFromUser` and `getCount`. `DbManager` in `userdbadapter` does the same for `User` entities, with the queries `clear`, `findAll` and `findByEmail`. Both `DbManager` classes declare `@PersistenceContext(name = "Mediastore")`, so both refer to a persistence unit of the same name. `SecurityUtil` computes a salted SHA-512 hash, with a 10-byte salt appended to the digest and Base64-encoded, and verifies passwords against it. `WavFile` is a self-contained WAV reader and writer used by the audio watermarking algorithm.

## 3.1.8 External Dependencies

The following table lists third-party libraries and external resources evident in the code, together with the components that use them.

| Dependency | Used by | Purpose |
|---|---|---|
| XStream | mediastore.basic (Config, Main) | Reads and writes the EJB wiring file ejbconfig.xml |
| Guava (com.google.common.cache) | cache (CacheSingleton) | Bounded in-memory cache of AudioFile objects |
| jaudiotagger | audiowatermarking, tagwatermarking | Reads and writes ID3 tags of MP3 files |
| Apache Commons IO | mediastore.basic (LameUtil), mediaaccess | Stream closing and directory cleaning |
| Apache Commons Lang3 (SystemUtils) | mediastore.basic (LameUtil), audiowatermarking, reencoder | Operating-system detection for the LAME executable name |
| LAME executable | reencoder, audiowatermarking (through LameUtil) | MP3 encoding and decoding as an external process |
| JPA (javax.persistence) | mediaaccess, userdbadapter | Persistence of Audio and User entities |
| JNDI with com.sun.enterprise.naming.SerialInitContextFactory, ORB host and port | mediastore.basic (JNDIUtil, PropertiesUtil) | Location and invocation of EJBs; default port 3700 in Main.java |
| PrimeFaces | mediastore.web (UploadBean, DownloadBean) | File upload and streamed download |
| JSF and Servlet API | mediastore.web | Managed beans, faces messages, request filter |
| ejbconfig.xml | mediastore.basic (Config) | Wiring of required to provided interfaces |
| GlobalConstantsContainer.properties | mediastore.basic (GlobalConstantsContainer) | Temp directory, audio repository directory, cache capacity |

## 3.1.9 Observations for Validation by the Development Team

The following points result from reading the code and are listed so that the team can confirm or correct them.

| Observation | Evidence |
|---|---|
| The configuration is read from the hard-coded path `C:\ejbconfig.xml` by `Config.loadConfig`, while `Main` writes `ejbconfig.xml` into the current working directory. | Config.java, Main.java |
| In the default configuration every EJB has a distinct application name (`mediastore.ear.<name>`). Calls between EJBs are therefore treated as remote, and `FileContentRemote` byte arrays are exchanged. Local calls (`java:app/...Local`, `FileContentLocal` paths) occur only when two EJBs share application name and host in the configuration. | BaseEJB.initRequiredInterface, JNDIUtil |
| `Main` registers the re-encoder interface under the name `IDownloadReencoder`, while the interface class is `IDownloadReEncoder`. `ProvidedInterface.getFullName` derives the class name from this string. | Main.java, ProvidedInterface.java |
| `IMediaAccessMaintenance` and `ICacheMaintenance` are provided but have no consumer in the code base, and `Config.isReconfigurable` always returns true. | Main.java, Config.java |
| The web module reaches the EJB tier only through `IFacade`, and `webbean` is configured with empty application and module names, so its lookups are always remote. | WebBeanManager.java, Main.java |
| Password verification takes place in `usermanagement`, because `UserDBAdapterImpl.getUserData` returns the stored user by e-mail without comparing passwords. In `userdbadapter.DbManager.saveUser`, the variable `userExists` is overwritten with `false`, so the duplicate-user check is effectively disabled. | UserManagementImpl.java, DbManager.java |

% 4 — Components
## 4. Components

### 4.1 Purpose and Scope

This section decomposes each container of the MediaStore system into its internal components, namely the Java classes, interfaces and packages that make up the implementation. It records the responsibility of every component and its collaborations with other components, expressed as calls, inheritance, interface implementation, injection and imports. No diagram is included here, as the component diagrams belong to a separate section. The decomposition follows the eclipse project layout of the repository. It comprises the shared library `mediastore.basic`, ten EJB modules (`audiowatermarking`, `cache`, `facade`, `mediaaccess`, `mediamanagement`, `packaging`, `reencoder`, `tagwatermarking`, `userdbadapter`, `usermanagement`) and the web module `mediastore.web`.

Every Java type found in the source is listed, so the tables can be checked against the codebase. The XHTML pages and deployment descriptors (for example `persistence.xml` and `web.xml`) are not part of the supplied source and are therefore not described as components. Where the implementation shows a behaviour that a reviewer may find surprising, it is stated explicitly in the "Implementation Observations" subsection (4.14).

A recurring pattern shapes most of the tables. Each EJB extends `BaseEJB`, declares an `ejbName`, and resolves its collaborators lazily through `initRequiredInterface`. That method reads the XML configuration, and a JNDI lookup then yields either a `Local` or a `Remote` variant of the required business interface. The download path forms a configurable chain, because every chain member requires `IDownload` and the target is chosen only in the configuration.

### 4.2 Container: mediastore.basic (Shared Library) - Package config

| Component | Responsibility | Interactions |
|---|---|---|
| Config | Static registry of all EJB descriptors. `loadConfig` reads `C:\ejbconfig.xml` with XStream, re-reads only when the file timestamp changed, and stores the result in a map keyed by EJB name. `isReconfigurable` returns a hard-coded `true`. | Uses XStream and the types EJB, ProvidedInterface and RequiredInterface for deserialisation. Called by BaseEJB (`loadConfig`, `getEJBs`, `isReconfigurable`) and by ProvidedInterface (`getProvidingEJB`). Also called by Main to verify the written file. |
| EJB | Configuration descriptor of one deployable bean (name, host, port, appName, moduleName, beanName) with maps of provided and required interfaces. Implements `equals` and a diagnostic `toString`. | Aggregates ProvidedInterface and RequiredInterface. Read by BaseEJB, JNDIUtil and PropertiesUtil. Created and populated by Main. Annotated for XStream. |
| GlobalConstantsContainer | Reads `GlobalConstantsContainer.properties` from the working directory and reloads it when its timestamp changes. Exposes `TEMP_DIR_PATH`, `FILE_DIR_PATH`, `CACHE_CAPACITY` and the file separator. | Uses `java.util.Properties` and file I/O. Called by FSUtil (temp directory and separator), MediaAccessImpl (file directory) and CacheSingleton (cache capacity). |
| InterfaceDetails | Value object that caches a resolved business-interface proxy together with its ProvidedInterface, the calling EJB descriptor and a local/remote flag. | Holds IBusinessInterface, ProvidedInterface and EJB. Created and stored by BaseEJB in `loadedInterfaces`. Queried by `BaseEJB.isLocal`. |
| Main | Stand-alone bootstrap program that builds the whole EJB topology in code (eleven EJB descriptors including `webbean`, their provided interfaces and required interfaces) and serialises it to `ejbconfig.xml` with XStream. It then reloads it through Config and prints it. | Uses EJB, ProvidedInterface, RequiredInterface, Config and XStream. Run by developers only. No runtime component calls it. |
| ProvidedInterface | Describes an interface offered by an EJB: providing EJB name and simple interface name. Derives the fully qualified interface name in the `basic.interfaces` package and resolves the providing EJB. | Calls `Config.getEJBs`. Referenced by EJB, RequiredInterface, InterfaceDetails, JNDIUtil and PropertiesUtil. |
| RequiredInterface | Describes a dependency of an EJB: a logical name (for example `IDownload`) bound to a concrete ProvidedInterface. This binding is where the download chain is wired. | Holds a ProvidedInterface. Read by BaseEJB through `EJB.getRequiredInterface`. |

### 4.3 Container: mediastore.basic - Packages data and exceptions

| Component | Responsibility | Interactions |
|---|---|---|
| AudioFile | Serialisable transfer object pairing an AudioFileInfo with a FileContent. Delegates all metadata accessors to the info object. | Composes AudioFileInfo and FileContent. Used by IDownload, IFacade, IMediaAccess, IMediaManagement, IPackaging and by all download-chain EJBs, DbManager (mediaaccess), PackagingImpl and UploadBean. |
| AudioFileInfo | Serialisable metadata record (id, album, artist, bitrate, genre, release year, title, uploader). Derives the file name as artist, title and `.mp3`, with spaces replaced by underscores. | Used by AudioFile, IFacade, IMediaAccess, IMediaManagement, MediaAccessImpl, DbManager (mediaaccess), DownloadBean and UploadBean. |
| CurrentUser | Serialisable record of the logged-in user (id, names, email, password hash) returned by login. | Produced by the userdbadapter DbManager and returned through IUserDBAdapter, IUserManagement and IFacade. Stored by SessionBean and read by DownloadBean and UploadBean. |
| FileContent | Abstract payload that is either a path or a byte array. `convertIfNeeded` converts between local (file path) and remote (bytes) representations and deletes the source temp file when converting from local to remote. | Subclassed by FileContentLocal and FileContentRemote. Calls FSUtil (`pathToBytes`, `bytesToPath`). Called by CacheImpl, FacadeImpl and MediaManagementImpl. |
| FileContentLocal | Payload holding a `java.nio.file.Path` for same-host calls. `isLocal` returns true. | Extends FileContent. Used by FSUtil, MediaAccessImpl, PackagingImpl, ReEncoderImpl, TagWatermarkingImpl, AudioWatermarkingImpl, DownloadBean and UploadBean. |
| FileContentRemote | Payload holding a byte array for cross-host calls. `isLocal` returns false. | Extends FileContent. Used by the same components as FileContentLocal plus FacadeImpl. |
| UserRegData | Serialisable registration data (names, email, password). | Created by RegisterBean and consumed by IFacade, IUserManagement, IUserDBAdapter, UserManagementImpl and the userdbadapter DbManager. UserManagementImpl overwrites the password with the salted hash. |
| AppException | Abstract root of the application's checked exceptions. | Extended by every exception below. |
| BadLoginDataException | Signals invalid credentials (German message). | Thrown by the userdbadapter DbManager and UserManagementImpl. Caught by LoginBean. |
| ConversionException | Signals a failed audio conversion or LAME initialisation. | Thrown by LameUtil. Caught by AudioWatermarkingImpl and ReEncoderImpl. |
| DbException | Abstract base for persistence-related errors. | Extended by UserAlreadyExistsException. |
| FailedDownloadException | Signals a missing or unreadable audio file. | Thrown by the mediaaccess DbManager, MediaAccessImpl and TagWatermarkingImpl. Declared in IDownload, IFacade and IMediaManagement. Caught by DownloadBean. |
| FailedUploadException | Signals a failure while storing an audio file, with the cause attached. | Thrown by MediaAccessImpl. Declared in IFacade, IMediaAccess and IMediaManagement. Caught by UploadBean. |
| PropertiesException | Signals configuration or property errors. | Extends AppException. No usage appears in the supplied source. |
| UnknownServerException | Generic server error with a fixed message. | Extends AppException. No usage appears in the supplied source. |
| UserAlreadyExistsException | Signals a duplicate registration by email. | Extends DbException. Declared by IUserDBAdapter, IUserManagement and IFacade. Caught by RegisterBean. |

### 4.4 Container: mediastore.basic - Package interfaces

Every business interface below has a `Local` variant annotated `@Local` and a `Remote` variant annotated `@Remote`. Both only extend the business interface. The variants are the types used in the JNDI name, which ends in `Local` or `Remote`.

| Component | Responsibility | Interactions |
|---|---|---|
| IBusinessInterface | Marker root of all business interfaces. Extends Serializable and bounds the generic type in `BaseEJB.initRequiredInterface`. | Extended by all interfaces below. Used by BaseEJB, InterfaceDetails and WebBeanManager. |
| IDownload | Contract of every stage of the download chain: `download(ids, bitrates, downloaderLogin, local)` returning a list of AudioFile. | Extended by IDownloadAudioWatermarking, IDownloadCache, IDownloadMediaAccess, IDownloadReEncoder and IDownloadTagWatermarking. Required by CacheImpl, AudioWatermarkingImpl, ReEncoderImpl, TagWatermarkingImpl and MediaManagementImpl. |
| IDownloadAudioWatermarking (Local, Remote) | Download-chain stage offering audio watermarking. | Implemented by AudioWatermarkingImpl. |
| IDownloadCache (Local, Remote) | Download-chain stage offering caching. | Implemented by CacheImpl. |
| IDownloadMediaAccess (Local, Remote) | Terminal download stage that reads files from storage. | Implemented by MediaAccessImpl. The Main configuration binds all `IDownload` requirements to it. |
| IDownloadReEncoder (Local, Remote) | Download-chain stage offering bitrate re-encoding. | Implemented by ReEncoderImpl. |
| IDownloadTagWatermarking (Local, Remote) | Download-chain stage offering ID3 tag watermarking. | Implemented by TagWatermarkingImpl. |
| ICacheMaintenance (Local, Remote) | Administrative operation `clear` for the cache. | Implemented by CacheImpl. |
| IFacade (Local, Remote) | Entry contract for clients: register, login, getFileList, upload, download and downloadTest. | Implemented by FacadeImpl. Required by the web beans through WebBeanManager. |
| IMediaAccess (Local, Remote) | Storage contract: `upload` and `getFileList`. | Implemented by MediaAccessImpl. Required by MediaManagementImpl. |
| IMediaAccessMaintenance (Local, Remote) | Maintenance operations `removeAllData` and `trimToPayload`. | Implemented by MediaAccessImpl. |
| IMediaManagement (Local, Remote) | Orchestration contract: upload, getFileList and download returning a single FileContent. | Implemented by MediaManagementImpl. Required by FacadeImpl. |
| IPackaging (Local, Remote) | Contract `zip` that packs several AudioFile objects into one FileContent. | Implemented by PackagingImpl. Required by MediaManagementImpl. |
| IUserDBAdapter (Local, Remote) | Persistence contract for users: `addUser`, `getUserData`, `removeAllData`. | Implemented by UserDBAdapterImpl. Required by UserManagementImpl. |
| IUserManagement (Local, Remote) | User contract: `register` and `login`. | Implemented by UserManagementImpl. Required by FacadeImpl. |

### 4.5 Container: mediastore.basic - Package utils and BaseEJB

| Component | Responsibility | Interactions |
|---|---|---|
| FSUtil | File-system helper. Builds unique temp file names, writes FileContent or bytes to disk (creating folders), reads or consumes files into memory, converts between bytes and paths, and chooses the extension (`mp3` for one file, `zip` otherwise). | Uses GlobalConstantsContainer, FileContent, FileContentLocal and FileContentRemote. Called by FileContent, AudioWatermarkingImpl, MediaAccessImpl, PackagingImpl, ReEncoderImpl, TagWatermarkingImpl, FacadeImpl, MediaManagementImpl and UploadBean. |
| JNDIUtil | Performs the JNDI lookup. Builds `java:app/...` names for local calls and `java:global/app/...` names for remote calls, appending the interface name with the `Local` or `Remote` suffix. | Uses PropertiesUtil, EJB and ProvidedInterface. Called by BaseEJB. |
| LameUtil | Wrapper around the external LAME encoder. Extracts `lame.exe` from the classpath, encodes and decodes MP3, and executes the process. | Uses ConversionException, Apache Commons IO and Lang3, and `Runtime.exec`. Called by AudioWatermarkingImpl and ReEncoderImpl. |
| PropertiesUtil | Creates JNDI environment properties (GlassFish `SerialInitContextFactory`, ORB host and port) from the providing EJB descriptor. | Reads ProvidedInterface and EJB. Called by JNDIUtil. |
| BaseEJB | Abstract base of all EJBs and of the web-side WebBean. `initRequiredInterface` loads the configuration, resolves the required interface, decides local versus remote (same appName and host), performs the JNDI lookup, and caches the proxy. `isLocal` reports the cached decision. | Uses Config, EJB, InterfaceDetails, ProvidedInterface, RequiredInterface and JNDIUtil. Extended by every `*Impl` class and by WebBeanManager.WebBean. |

### 4.6 Container: mediastore.ejb.audiowatermarking

| Component | Responsibility | Interactions |
|---|---|---|
| AudioWatermarkingImpl | Stateless bean at the audio-watermarking stage of the download chain. It fetches files from the next stage, decodes MP3 to WAV, overlays an inaudible two-frequency tone that encodes the downloader login in binary, re-encodes to MP3 at the requested bitrate, and restores the ID3 tag. It returns local or remote content depending on the caller. | Extends BaseEJB and implements IDownloadAudioWatermarkingRemote and IDownloadAudioWatermarkingLocal. Calls the next IDownload obtained in `@PostConstruct`, plus LameUtil, FSUtil, WavFile and jaudiotagger. |
| WavFile | Self-contained reader and writer of PCM WAV files with frame-level access for several numeric sample types. | Used by AudioWatermarkingImpl. Throws WavFileException. |
| WavFileException | Checked exception for invalid or unsupported WAV data. | Thrown by WavFile. Caught by AudioWatermarkingImpl. |

### 4.7 Container: mediastore.ejb.cache

| Component | Responsibility | Interactions |
|---|---|---|
| CacheImpl | Stateless bean at the cache stage. It serves requests from the cache, forwards only the missing (id, bitrate) pairs to the next stage, converts content to the caller's local/remote form, stores results, and exposes `clear`. | Extends BaseEJB and implements IDownloadCache and ICacheMaintenance (Local and Remote). Injects CacheSingleton with `@EJB`. Calls the next IDownload and uses IdAndBitrate and FileContent. |
| CacheSingleton | Singleton with bean-managed transactions wrapping a Guava cache whose capacity comes from the configuration. It counts hits and misses and logs the hit rate. | Used by CacheImpl. Reads GlobalConstantsContainer. Stores AudioFile values keyed by IdAndBitrate. |
| IdAndBitrate | Serialisable cache key composed of audio id and bitrate, with `equals` and `hashCode`. | Used by CacheImpl and CacheSingleton. |

### 4.8 Container: mediastore.ejb.facade

| Component | Responsibility | Interactions |
|---|---|---|
| FacadeImpl | Stateless entry point for clients. It delegates register and login to user management, and upload, list and download to media management. It converts file content to the representation required by the callee or caller. `downloadTest` is a test hook that downloads and casts the result to FileContentRemote. | Extends BaseEJB and implements IFacadeRemote and IFacadeLocal. Requires IUserManagement and IMediaManagement via `initRequiredInterface`. Uses FSUtil and FileContent. |

### 4.9 Container: mediastore.ejb.mediaaccess

| Component | Responsibility | Interactions |
|---|---|---|
| MediaAccessImpl | Stateless bean at the storage end. It writes uploaded files to `FILE_DIR/artist/album/filename`, persists their metadata, reads files for download (as a temp copy or in memory), and provides maintenance operations (`removeAllData`, `trimToPayload`). | Extends BaseEJB and implements IMediaAccess, IDownloadMediaAccess and IMediaAccessMaintenance (Local and Remote). Injects DbManager with `@EJB`. Uses GlobalConstantsContainer, FSUtil, FileContentLocal, FileContentRemote and Commons IO. |
| DbManager (mediaaccess) | Stateless JPA data-access bean for the Audio entity (persistence context `Mediastore`). It saves, lists and finds audio metadata by id, counts, and clears rows (all, or all except one user). | Used by MediaAccessImpl. Uses Audio, AudioFile, AudioFileInfo and FailedDownloadException. |
| Audio | JPA entity (table generator `audio`) with named queries `clearExceptFromUser`, `clear`, `findAll`, `findByTitle`, `findByID` and `getCount`. | Used by DbManager (mediaaccess). |

### 4.10 Container: mediastore.ejb.mediamanagement

| Component | Responsibility | Interactions |
|---|---|---|
| MediaManagementImpl | Stateless orchestrator. Upload and listing are delegated to media access. Download validates that ids and bitrates match, calls the head of the download chain, zips results through packaging when more than one file is returned, and converts the final content for the caller. | Extends BaseEJB and implements IMediaManagementRemote and IMediaManagementLocal. Requires IMediaAccess, IDownload and IPackaging. Uses FSUtil and FileContent. |

### 4.11 Container: mediastore.ejb.packaging, reencoder and tagwatermarking

| Component | Responsibility | Interactions |
|---|---|---|
| PackagingImpl | Stateless bean that creates a ZIP archive of the given audio files, either in memory or as a temp file depending on `localCall`. | Extends BaseEJB and implements IPackagingRemote and IPackagingLocal. Uses FSUtil, FileContentLocal and FileContentRemote. Called by MediaManagementImpl. |
| ReEncoderImpl | Stateless chain stage that re-encodes each downloaded file to the requested bitrate via LAME and returns local or remote content. | Extends BaseEJB and implements IDownloadReEncoderRemote and IDownloadReEncoderLocal. Calls the next IDownload, FSUtil and LameUtil. |
| TagWatermarkingImpl | Stateless chain stage that writes a comment ID3 tag (`<login> has downloaded this file from Mediastore`) to each file. | Extends BaseEJB and implements IDownloadTagWatermarkingRemote and IDownloadTagWatermarkingLocal. Calls the next IDownload, FSUtil and jaudiotagger. |

### 4.12 Container: mediastore.ejb.userdbadapter and mediastore.ejb.usermanagement

| Component | Responsibility | Interactions |
|---|---|---|
| UserDBAdapterImpl | Stateless adapter that exposes user persistence as a business interface (`addUser`, `getUserData`, `removeAllData`). | Extends BaseEJB and implements IUserDBAdapterRemote and IUserDBAdapterLocal. Injects DbManager (userdbadapter). |
| DbManager (userdbadapter) | Stateless JPA bean for the User entity. It saves users, looks them up by email and clears the table. | Used by UserDBAdapterImpl. Uses User, CurrentUser, UserRegData, BadLoginDataException and UserAlreadyExistsException. |
| User | JPA entity (identity id, names, unique-intended email, password) with named queries `clear`, `findAll` and `findByEmail`. | Used by DbManager (userdbadapter). |
| UserManagementImpl | Stateless bean for registration and login. It hashes the password on registration, and on login fetches the user and verifies the password against the stored hash. | Extends BaseEJB and implements IUserManagementRemote and IUserManagementLocal. Requires IUserDBAdapter. Uses SecurityUtil. |
| SecurityUtil | Static helper computing a salted SHA-512 hash (10-byte random salt appended to the digest, Base64 MIME encoded) and verifying passwords by re-hashing with the stored salt. | Called by UserManagementImpl. |

### 4.13 Container: mediastore.web

| Component | Responsibility | Interactions |
|---|---|---|
| DownloadBean | View-scoped JSF bean that lists available audio, collects the selected files and bitrates, validates that each bitrate is 128, 192, 256 or 320, requests the download and exposes a PrimeFaces StreamedContent. | Uses SessionBean (managed property), WebBeanManager (IFacade), MessageUtil, FileContentLocal and FileContentRemote. Called by UploadBean through `addAudioToList`. |
| LoginBean | View-scoped bean handling login. On success it stores the user in SessionBean, sets `isLoggedIn` and navigates to `index`. | Uses WebBeanManager (IFacade), SessionBean and MessageUtil. |
| RegisterBean | Request-scoped bean that builds UserRegData and calls IFacade `register`, then navigates to `login`. | Uses WebBeanManager (IFacade) and MessageUtil. |
| SessionBean | Session-scoped holder of the current user and the login flag. | Used by LoginBean, DownloadBean, UploadBean and MainFilter. |
| UploadBean | View-scoped bean that wraps the uploaded file and metadata into an AudioFile (as bytes or temp path, depending on locality), calls IFacade `upload` and updates the DownloadBean list. | Uses SessionBean and DownloadBean (managed properties), WebBeanManager, FSUtil and MessageUtil. |
| WebBeanManager | Static gateway that gives web beans access to business interfaces. Its private inner class WebBean extends BaseEJB with the name `webbean`. | Calls BaseEJB methods. Used by DownloadBean, LoginBean, RegisterBean and UploadBean. |
| MainFilter | Servlet filter that redirects anonymous users to the login page, redirects logged-in users away from login and register, handles logout by removing the session bean, and lets static resources pass. | Uses SessionBean read from the HTTP session. |
| MessageUtil | Adds error, info and success messages to the JSF FacesContext. | Called by all beans. |
| SessionUtil | Helper that checks whether a session contains a `currentUser` attribute. | Not referenced elsewhere in the supplied source. |
| style.css | Static stylesheet resource (WebContent/resources) for background, logo, menu bar and main container. | Referenced by the XHTML pages, which are not part of the supplied source. |

### 4.14 Implementation Observations

Several details visible in the code are relevant when validating this decomposition. `Config` reads `C:\ejbconfig.xml`, whereas `Main` writes `ejbconfig.xml` into the working directory, so the file must be placed manually. In `Main`, the reencoder interface is declared as `IDownloadReencoder` while the Java type is `IDownloadReEncoder`, which would break the JNDI name unless the XML is corrected. The userdbadapter `DbManager.saveUser` overrides its duplicate check with `userExists = false`, so duplicate emails are not rejected at present. `login` in `DbManager` looks the user up by email only, and the password check is performed in `UserManagementImpl`. Finally, `MediaAccessImpl` builds paths with a backslash separator, which ties it to Windows hosts, and LAME initialisation is attempted only on Windows.