# Sơ đồ có kiểm chứng: `org.apache.maven.repository.metadata`

- 21 class; đề xuất 39 quan hệ; **giữ 32** (32 trực tiếp, 0 gián tiếp), bỏ 7 (không có bằng chứng).
- Quét trước xác nhận 32; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.15; sinh $0.04/16s, kiểm lần 1 $0.10/32s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  ClasspathContainer -->|holds list of| ArtifactMetadata
  ClasspathTransformation -->|transforms graph| MetadataGraph
  ClasspathTransformation -->|produces| ClasspathContainer
  ClasspathTransformation -->|throws| MetadataGraphTransformationException
  DefaultClasspathTransformation -->|implements| ClasspathTransformation
  DefaultClasspathTransformation -->|resolves conflicts with| GraphConflictResolver
  DefaultClasspathTransformation -->|walks| MetadataGraph
  DefaultClasspathTransformation -->|visits| MetadataGraphVertex
  DefaultClasspathTransformation -->|follows| MetadataGraphEdge
  DefaultClasspathTransformation -->|builds| ClasspathContainer
  DefaultClasspathTransformation -->|throws| MetadataGraphTransformationException
  DefaultGraphConflictResolutionPolicy -->|implements| GraphConflictResolutionPolicy
  DefaultGraphConflictResolutionPolicy -->|chooses between| MetadataGraphEdge
  DefaultGraphConflictResolver -->|implements| GraphConflictResolver
  DefaultGraphConflictResolver -->|applies| GraphConflictResolutionPolicy
  DefaultGraphConflictResolver -->|resolves| MetadataGraph
  DefaultGraphConflictResolver -->|visits| MetadataGraphVertex
  DefaultGraphConflictResolver -->|selects| MetadataGraphEdge
  DefaultGraphConflictResolver -->|throws| GraphConflictResolutionException
  GraphConflictResolver -->|resolves conflicts in| MetadataGraph
  GraphConflictResolver -->|throws| GraphConflictResolutionException
  GraphConflictResolutionPolicy -->|selects edge| MetadataGraphEdge
  MetadataGraph -->|contains| MetadataGraphVertex
  MetadataGraph -->|contains| MetadataGraphEdge
  MetadataGraphEdge -->|connects| MetadataGraphVertex
  MetadataGraphVertex -->|wraps| ArtifactMetadata
  MetadataResolutionRequest -->|requests resolution of| ArtifactMetadata
  MetadataResolutionResult -->|holds tree| MetadataTreeNode
  MetadataResolutionResult -->|records errors| MetadataResolutionException
  MetadataSource -->|retrieves| ArtifactMetadata
  MetadataSource -->|throws| MetadataRetrievalException
  MetadataTreeNode -->|wraps| ArtifactMetadata
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| ClasspathContainer->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:33<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:34<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:44 | ✅ | tên ArtifactMetadata xuất hiện trong code của ClasspathContainer |
| ClasspathTransformation->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:42 | ✅ | tên MetadataGraph xuất hiện trong code của ClasspathTransformation |
| ClasspathTransformation->ClasspathContainer | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:42 | ✅ | tên ClasspathContainer xuất hiện trong code của ClasspathTransformation |
| ClasspathTransformation->MetadataGraphTransformationException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:43 | ✅ | tên MetadataGraphTransformationException xuất hiện trong code của ClasspathTransformation |
| DefaultClasspathTransformation->ClasspathTransformation | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:36<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:37 | ✅ | tên ClasspathTransformation xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->GraphConflictResolver | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:39 | ✅ | tên GraphConflictResolver xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:42<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:49<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:79 | ✅ | tên MetadataGraph xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:83<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:94 | ✅ | tên MetadataGraphVertex xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:124<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:127<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:128 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->ClasspathContainer | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:42<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:55<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:81 | ✅ | tên ClasspathContainer xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraphTransformationException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:43<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:69 | ✅ | tên MetadataGraphTransformationException xuất hiện trong code của DefaultClasspathTransformation |
| DefaultGraphConflictResolutionPolicy->GraphConflictResolutionPolicy | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:30<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:31 | ✅ | tên GraphConflictResolutionPolicy xuất hiện trong code của DefaultGraphConflictResolutionPolicy |
| DefaultGraphConflictResolutionPolicy->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:44 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultGraphConflictResolutionPolicy |
| DefaultGraphConflictResolver->GraphConflictResolver | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:34<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:35 | ✅ | tên GraphConflictResolver xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->GraphConflictResolutionPolicy | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:39<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:40<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:47 | ✅ | tên GraphConflictResolutionPolicy xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:44<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:72<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:77 | ✅ | tên MetadataGraph xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:54<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:67<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:81 | ✅ | tên MetadataGraphVertex xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:87<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:88<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:176 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->GraphConflictResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:47<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:60 | ✅ | tên GraphConflictResolutionException xuất hiện trong code của DefaultGraphConflictResolver |
| GraphConflictResolver->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolver.java:44 | ✅ | tên MetadataGraph xuất hiện trong code của GraphConflictResolver |
| GraphConflictResolver->GraphConflictResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolver.java:45 | ✅ | tên GraphConflictResolutionException xuất hiện trong code của GraphConflictResolver |
| GraphConflictResolutionPolicy->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolutionPolicy.java:31 | ✅ | tên MetadataGraphEdge xuất hiện trong code của GraphConflictResolutionPolicy |
| MetadataGraph->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:48<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:53 | ✅ | tên MetadataGraphVertex xuất hiện trong code của MetadataGraph |
| MetadataGraph->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:53<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:55<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:138 | ✅ | tên MetadataGraphEdge xuất hiện trong code của MetadataGraph |
| MetadataGraphEdge->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphEdge.java:44<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphEdge.java:46<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphEdge.java:141 | ✅ | tên MetadataGraphVertex xuất hiện trong code của MetadataGraphEdge |
| MetadataGraphVertex->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:29<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:35<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:40 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataGraphVertex |
| MetadataResolutionRequest->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:27<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:36<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:43 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataResolutionRequest |
| MetadataResolutionResult->MetadataTreeNode | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:32<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:49 | ✅ | tên MetadataTreeNode xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->MetadataResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:67<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:80 | ✅ | tên MetadataResolutionException xuất hiện trong code của MetadataResolutionResult |
| MetadataSource->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:35 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataSource |
| MetadataSource->MetadataRetrievalException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:36 | ✅ | tên MetadataRetrievalException xuất hiện trong code của MetadataSource |
| MetadataTreeNode->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:31<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:51<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:62 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataTreeNode |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| GraphConflictResolver->GraphConflictResolutionPolicy | not_supported | The GraphConflictResolver interface never references the policy. Only the policy's Javadoc says it is injected into the resolver, and that is a comment, not code. |
| GraphConflictResolutionPolicy->GraphConflictResolutionException | not_supported | apply() takes and returns MetadataGraphEdge and declares no exception. |
| MetadataResolution->MetadataGraph | not_supported | A search of MetadataResolution.java found no reference to MetadataGraph. |
| MetadataResolution->MetadataTreeNode | not_supported | A search of MetadataResolution.java found no reference to MetadataTreeNode. Its constructors take only ArtifactMetadata and ArtifactRepository. |
| MetadataResolutionRequest->MetadataResolutionRequestTypeEnum | not_supported | A search of MetadataResolutionRequest.java found no reference to the enum. Its fields are query, localRepository and remoteRepositories. |
| MetadataSource->MetadataResolutionRequest | not_supported | retrieve() takes ArtifactMetadata, a local repository and a list of remote repositories directly. It does not take a request object. |
| MetadataSource->MetadataResolutionResult | not_supported | retrieve() returns MetadataResolution, not MetadataResolutionResult. |
