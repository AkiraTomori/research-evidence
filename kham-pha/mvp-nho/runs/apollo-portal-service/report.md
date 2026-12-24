# Sơ đồ có kiểm chứng: `com.ctrip.framework.apollo.portal.service`

- 25 class; agent đề xuất 14 quan hệ; **giữ 14**, bỏ 0 (không có bằng chứng).
- Quét trước xác nhận 14; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.03; sinh $0.03/19s.

```mermaid
flowchart LR
  AppNamespaceDeletionService -->|deletes app namespaces via| AppNamespaceService
  AppNamespaceService -->|initializes namespace roles| RoleInitializationService
  AppNamespaceService -->|assigns/removes role permissions| RolePermissionService
  AppNamespaceService -->|looks up app| AppService
  AppService -->|creates default app namespace| AppNamespaceService
  AppService -->|initializes app roles| RoleInitializationService
  AppService -->|manages app role permissions| RolePermissionService
  NamespaceService -->|reads app namespace definitions| AppNamespaceService
  NamespaceService -->|checks/cleans namespace permissions| RolePermissionService
  NamespaceService -->|loads/deletes releases| ReleaseService
  NamespaceService -->|loads items| ItemService
  NamespaceService -->|handles branches| NamespaceBranchService
  NamespaceBranchService -->|finds namespaces| NamespaceService
  NamespaceBranchService -->|releases branch| ReleaseService
```

## Quan hệ giữ lại

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| AppNamespaceDeletionService->AppNamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceDeletionService.java:57<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceDeletionService.java:62 | ✅ | tên AppNamespaceService xuất hiện trong code của AppNamespaceDeletionService |
| AppNamespaceService->RoleInitializationService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:50<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:55 | ✅ | tên RoleInitializationService xuất hiện trong code của AppNamespaceService |
| AppNamespaceService->RolePermissionService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:52<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:56 | ✅ | tên RolePermissionService xuất hiện trong code của AppNamespaceService |
| AppNamespaceService->AppService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:51<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppNamespaceService.java:55 | ✅ | tên AppService xuất hiện trong code của AppNamespaceService |
| AppService->AppNamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:59<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:70 | ✅ | tên AppNamespaceService xuất hiện trong code của AppService |
| AppService->RoleInitializationService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:60<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:71 | ✅ | tên RoleInitializationService xuất hiện trong code của AppService |
| AppService->RolePermissionService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:61<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/AppService.java:72 | ✅ | tên RolePermissionService xuất hiện trong code của AppService |
| NamespaceService->AppNamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:80<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:89 | ✅ | tên AppNamespaceService xuất hiện trong code của NamespaceService |
| NamespaceService->RolePermissionService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:83<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:91 | ✅ | tên RolePermissionService xuất hiện trong code của NamespaceService |
| NamespaceService->ReleaseService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:79<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:89 | ✅ | tên ReleaseService xuất hiện trong code của NamespaceService |
| NamespaceService->ItemService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:78<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:88 | ✅ | tên ItemService xuất hiện trong code của NamespaceService |
| NamespaceService->NamespaceBranchService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:82<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceService.java:90 | ✅ | tên NamespaceBranchService xuất hiện trong code của NamespaceService |
| NamespaceBranchService->NamespaceService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceBranchService.java:41<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceBranchService.java:47 | ✅ | tên NamespaceService xuất hiện trong code của NamespaceBranchService |
| NamespaceBranchService->ReleaseService | supported | quét trước | apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceBranchService.java:44<br>apollo-portal/src/main/java/com/ctrip/framework/apollo/portal/service/NamespaceBranchService.java:49 | ✅ | tên ReleaseService xuất hiện trong code của NamespaceBranchService |

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
