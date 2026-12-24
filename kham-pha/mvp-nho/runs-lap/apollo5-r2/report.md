# Sơ đồ có kiểm chứng: `com.ctrip.framework.apollo.portal.service`

- 25 class; đề xuất 39 quan hệ; **giữ 38** (38 trực tiếp, 0 gián tiếp), bỏ 1 (không có bằng chứng).
- Quét trước xác nhận 38; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.09; sinh $0.06/11s, kiểm lần 1 $0.03/9s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp (qua class cha/interface).

```mermaid
flowchart LR
  AppNamespaceDeletionService -->|deletes app namespaces via| AppNamespaceService
  AppNamespaceService -->|initializes namespace roles| RoleInitializationService
  AppNamespaceService -->|looks up owning app| AppService
  AppNamespaceService -->|manages role permissions| RolePermissionService
  AppService -->|creates default cluster| ClusterService
  AppService -->|creates default app namespace| AppNamespaceService
  AppService -->|initializes app roles| RoleInitializationService
  AppService -->|assigns role permissions| RolePermissionService
  AppService -->|removes app favorites| FavoriteService
  ClusterService -->|initializes cluster roles| RoleInitializationService
  ClusterService -->|manages role permissions| RolePermissionService
  CommitService -->|enriches commit user info| AdditionalUserInfoEnrichService
  ConfigsExportService -->|reads apps to export| AppService
  ConfigsExportService -->|reads clusters to export| ClusterService
  ConfigsExportService -->|reads namespaces to export| NamespaceService
  ConfigsExportService -->|reads app namespaces to export| AppNamespaceService
  ConfigsImportService -->|imports config items| ItemService
  ConfigsImportService -->|creates apps on import| AppService
  ConfigsImportService -->|creates clusters on import| ClusterService
  ConfigsImportService -->|creates namespaces on import| NamespaceService
  ConfigsImportService -->|creates app namespaces on import| AppNamespaceService
  ConfigsImportService -->|initializes roles on import| RoleInitializationService
  NamespaceBranchService -->|resolves namespaces| NamespaceService
  NamespaceBranchService -->|updates branch items| ItemService
  NamespaceBranchService -->|releases and merges branches| ReleaseService
  NamespaceService -->|loads namespace items| ItemService
  NamespaceService -->|loads namespace releases| ReleaseService
  NamespaceService -->|reads app namespace definitions| AppNamespaceService
  NamespaceService -->|counts instances| InstanceService
  NamespaceService -->|loads gray release branches| NamespaceBranchService
  NamespaceService -->|checks and removes roles| RolePermissionService
  NamespaceService -->|enriches user info| AdditionalUserInfoEnrichService
  NamespaceService -->|resolves clusters| ClusterService
  ReleaseHistoryService -->|loads release details| ReleaseService
  ReleaseHistoryService -->|enriches operator info| AdditionalUserInfoEnrichService
  AdditionalUserInfoEnrichServiceImpl -->|implements| AdditionalUserInfoEnrichService
  SystemRoleManagerService -->|manages system permissions| RolePermissionService
  SystemRoleManagerService -->|initializes system roles| RoleInitializationService
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| AppNamespaceDeletionService->AppNamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceDeletionService.java:57<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceDeletionService.java:62 | ✅ | tên AppNamespaceService xuất hiện trong code của AppNamespaceDeletionService |
| AppNamespaceService->RoleInitializationService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:50<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:55 | ✅ | tên RoleInitializationService xuất hiện trong code của AppNamespaceService |
| AppNamespaceService->AppService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:51<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:55 | ✅ | tên AppService xuất hiện trong code của AppNamespaceService |
| AppNamespaceService->RolePermissionService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:52<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:56 | ✅ | tên RolePermissionService xuất hiện trong code của AppNamespaceService |
| AppService->ClusterService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:58<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:70 | ✅ | tên ClusterService xuất hiện trong code của AppService |
| AppService->AppNamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:59<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:70 | ✅ | tên AppNamespaceService xuất hiện trong code của AppService |
| AppService->RoleInitializationService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:60<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:71 | ✅ | tên RoleInitializationService xuất hiện trong code của AppService |
| AppService->RolePermissionService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:61<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:72 | ✅ | tên RolePermissionService xuất hiện trong code của AppService |
| AppService->FavoriteService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:62<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:72 | ✅ | tên FavoriteService xuất hiện trong code của AppService |
| ClusterService->RoleInitializationService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ClusterService.java:33<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ClusterService.java:37 | ✅ | tên RoleInitializationService xuất hiện trong code của ClusterService |
| ClusterService->RolePermissionService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ClusterService.java:34<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ClusterService.java:38 | ✅ | tên RolePermissionService xuất hiện trong code của ClusterService |
| CommitService->AdditionalUserInfoEnrichService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/CommitService.java:32<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/CommitService.java:35 | ✅ | tên AdditionalUserInfoEnrichService xuất hiện trong code của CommitService |
| ConfigsExportService->AppService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsExportService.java:59<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsExportService.java:71 | ✅ | tên AppService xuất hiện trong code của ConfigsExportService |
| ConfigsExportService->ClusterService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsExportService.java:61<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsExportService.java:71 | ✅ | tên ClusterService xuất hiện trong code của ConfigsExportService |
| ConfigsExportService->NamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsExportService.java:63<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsExportService.java:72 | ✅ | tên NamespaceService xuất hiện trong code của ConfigsExportService |
| ConfigsExportService->AppNamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsExportService.java:65<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsExportService.java:72 | ✅ | tên AppNamespaceService xuất hiện trong code của ConfigsExportService |
| ConfigsImportService->ItemService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:69<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:77 | ✅ | tên ItemService xuất hiện trong code của ConfigsImportService |
| ConfigsImportService->AppService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:70<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:77 | ✅ | tên AppService xuất hiện trong code của ConfigsImportService |
| ConfigsImportService->ClusterService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:71<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:78 | ✅ | tên ClusterService xuất hiện trong code của ConfigsImportService |
| ConfigsImportService->NamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:72<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:78 | ✅ | tên NamespaceService xuất hiện trong code của ConfigsImportService |
| ConfigsImportService->AppNamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:73<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:79 | ✅ | tên AppNamespaceService xuất hiện trong code của ConfigsImportService |
| ConfigsImportService->RoleInitializationService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:75<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ConfigsImportService.java:80 | ✅ | tên RoleInitializationService xuất hiện trong code của ConfigsImportService |
| NamespaceBranchService->NamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceBranchService.java:41<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceBranchService.java:47 | ✅ | tên NamespaceService xuất hiện trong code của NamespaceBranchService |
| NamespaceBranchService->ItemService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceBranchService.java:42<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceBranchService.java:47 | ✅ | tên ItemService xuất hiện trong code của NamespaceBranchService |
| NamespaceBranchService->ReleaseService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceBranchService.java:44<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceBranchService.java:49 | ✅ | tên ReleaseService xuất hiện trong code của NamespaceBranchService |
| NamespaceService->ItemService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:78<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:88 | ✅ | tên ItemService xuất hiện trong code của NamespaceService |
| NamespaceService->ReleaseService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:79<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:89 | ✅ | tên ReleaseService xuất hiện trong code của NamespaceService |
| NamespaceService->AppNamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:80<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:89 | ✅ | tên AppNamespaceService xuất hiện trong code của NamespaceService |
| NamespaceService->InstanceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:81<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:90 | ✅ | tên InstanceService xuất hiện trong code của NamespaceService |
| NamespaceService->NamespaceBranchService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:82<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:90 | ✅ | tên NamespaceBranchService xuất hiện trong code của NamespaceService |
| NamespaceService->RolePermissionService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:83<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:91 | ✅ | tên RolePermissionService xuất hiện trong code của NamespaceService |
| NamespaceService->AdditionalUserInfoEnrichService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:84<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:92 | ✅ | tên AdditionalUserInfoEnrichService xuất hiện trong code của NamespaceService |
| NamespaceService->ClusterService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:85<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:93 | ✅ | tên ClusterService xuất hiện trong code của NamespaceService |
| ReleaseHistoryService->ReleaseService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ReleaseHistoryService.java:49<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ReleaseHistoryService.java:53 | ✅ | tên ReleaseService xuất hiện trong code của ReleaseHistoryService |
| ReleaseHistoryService->AdditionalUserInfoEnrichService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ReleaseHistoryService.java:50<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/ReleaseHistoryService.java:54 | ✅ | tên AdditionalUserInfoEnrichService xuất hiện trong code của ReleaseHistoryService |
| AdditionalUserInfoEnrichServiceImpl->AdditionalUserInfoEnrichService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AdditionalUserInfoEnrichServiceImpl.java:38 | ✅ | tên AdditionalUserInfoEnrichService xuất hiện trong code của AdditionalUserInfoEnrichServiceImpl |
| SystemRoleManagerService->RolePermissionService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/SystemRoleManagerService.java:44<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/SystemRoleManagerService.java:50 | ✅ | tên RolePermissionService xuất hiện trong code của SystemRoleManagerService |
| SystemRoleManagerService->RoleInitializationService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/SystemRoleManagerService.java:48<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/SystemRoleManagerService.java:51 | ✅ | tên RoleInitializationService xuất hiện trong code của SystemRoleManagerService |

## Quan hệ gián tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| FavoriteService->RolePermissionService | not_supported | FavoriteService does not import or reference RolePermissionService. Its only dependencies are FavoriteRepository and UserService. Its checkUserOperatePermission at line 130 is a private method that checks the user, not a call to RolePermissionService. RolePermissionService does not reference FavoriteService either. |
