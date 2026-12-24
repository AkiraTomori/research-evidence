# Sơ đồ có kiểm chứng: `com.ctrip.framework.apollo.common.dto`

- 18 class; đề xuất 17 quan hệ; **giữ 17** (17 trực tiếp, 0 gián tiếp), bỏ 0 (không có bằng chứng).
- Quét trước xác nhận 17; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.03; sinh $0.03/15s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  AccessKeyDTO -->|extends| BaseDTO
  AppDTO -->|extends| BaseDTO
  AppNamespaceDTO -->|extends| BaseDTO
  ClusterDTO -->|extends| BaseDTO
  CommitDTO -->|extends| BaseDTO
  GrayReleaseRuleDTO -->|extends| BaseDTO
  ItemChangeSets -->|extends| BaseDTO
  ItemDTO -->|extends| BaseDTO
  ItemInfoDTO -->|extends| BaseDTO
  NamespaceDTO -->|extends| BaseDTO
  NamespaceLockDTO -->|extends| BaseDTO
  ReleaseDTO -->|extends| BaseDTO
  ReleaseHistoryDTO -->|extends| BaseDTO
  GrayReleaseRuleDTO -->|contains rule items| GrayReleaseRuleItemDTO
  InstanceDTO -->|holds instance configs| InstanceConfigDTO
  InstanceConfigDTO -->|references release| ReleaseDTO
  ItemChangeSets -->|holds created, updated and deleted items| ItemDTO
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| AccessKeyDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/AccessKeyDTO.java:19 | ✅ | tên BaseDTO xuất hiện trong code của AccessKeyDTO |
| AppDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/AppDTO.java:22 | ✅ | tên BaseDTO xuất hiện trong code của AppDTO |
| AppNamespaceDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/AppNamespaceDTO.java:20 | ✅ | tên BaseDTO xuất hiện trong code của AppNamespaceDTO |
| ClusterDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/ClusterDTO.java:23 | ✅ | tên BaseDTO xuất hiện trong code của ClusterDTO |
| CommitDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/CommitDTO.java:19 | ✅ | tên BaseDTO xuất hiện trong code của CommitDTO |
| GrayReleaseRuleDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/GrayReleaseRuleDTO.java:24 | ✅ | tên BaseDTO xuất hiện trong code của GrayReleaseRuleDTO |
| ItemChangeSets->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/ItemChangeSets.java:25 | ✅ | tên BaseDTO xuất hiện trong code của ItemChangeSets |
| ItemDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/ItemDTO.java:20 | ✅ | tên BaseDTO xuất hiện trong code của ItemDTO |
| ItemInfoDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/ItemInfoDTO.java:20 | ✅ | tên BaseDTO xuất hiện trong code của ItemInfoDTO |
| NamespaceDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/NamespaceDTO.java:22 | ✅ | tên BaseDTO xuất hiện trong code của NamespaceDTO |
| NamespaceLockDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/NamespaceLockDTO.java:19 | ✅ | tên BaseDTO xuất hiện trong code của NamespaceLockDTO |
| ReleaseDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/ReleaseDTO.java:19 | ✅ | tên BaseDTO xuất hiện trong code của ReleaseDTO |
| ReleaseHistoryDTO->BaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/ReleaseHistoryDTO.java:22 | ✅ | tên BaseDTO xuất hiện trong code của ReleaseHistoryDTO |
| GrayReleaseRuleDTO->GrayReleaseRuleItemDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/GrayReleaseRuleDTO.java:34<br>apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/GrayReleaseRuleDTO.java:63<br>apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/GrayReleaseRuleDTO.java:67 | ✅ | tên GrayReleaseRuleItemDTO xuất hiện trong code của GrayReleaseRuleDTO |
| InstanceDTO->InstanceConfigDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/InstanceDTO.java:36<br>apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/InstanceDTO.java:80<br>apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/InstanceDTO.java:84 | ✅ | tên InstanceConfigDTO xuất hiện trong code của InstanceDTO |
| InstanceConfigDTO->ReleaseDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/InstanceConfigDTO.java:25<br>apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/InstanceConfigDTO.java:29<br>apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/InstanceConfigDTO.java:33 | ✅ | tên ReleaseDTO xuất hiện trong code của InstanceConfigDTO |
| ItemChangeSets->ItemDTO | supported | quét trước | apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/ItemChangeSets.java:27<br>apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/ItemChangeSets.java:28<br>apollo-common/src/main/java/com/ctrip/framework/apollo/common/dto/ItemChangeSets.java:29 | ✅ | tên ItemDTO xuất hiện trong code của ItemChangeSets |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
