# Sơ đồ có kiểm chứng: `org.apache.maven.repository.metadata`

- 21 class; đề xuất 36 quan hệ; **giữ 30** (30 trực tiếp, 0 gián tiếp), bỏ 6 (không có bằng chứng).
- Quét trước xác nhận 30; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.12; sinh $0.04/21s, kiểm lần 1 $0.07/33s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  ClasspathTransformation -->|transforms graph into classpath| MetadataGraph
  ClasspathTransformation -->|produces| ClasspathContainer
  ClasspathTransformation -->|throws| MetadataGraphTransformationException
  DefaultClasspathTransformation -->|implements| ClasspathTransformation
  DefaultClasspathTransformation -->|resolves conflicts before building class| GraphConflictResolver
  DefaultClasspathTransformation -->|reads graph| MetadataGraph
  DefaultClasspathTransformation -->|builds| ClasspathContainer
  DefaultClasspathTransformation -->|visits vertices| MetadataGraphVertex
  DefaultClasspathTransformation -->|follows edges| MetadataGraphEdge
  ClasspathContainer -->|holds classpath artifacts| ArtifactMetadata
  GraphConflictResolver -->|resolves conflicts in| MetadataGraph
  GraphConflictResolver -->|throws| GraphConflictResolutionException
  DefaultGraphConflictResolver -->|implements| GraphConflictResolver
  DefaultGraphConflictResolver -->|uses policy to pick edges| GraphConflictResolutionPolicy
  DefaultGraphConflictResolver -->|prunes graph| MetadataGraph
  DefaultGraphConflictResolver -->|inspects vertices| MetadataGraphVertex
  DefaultGraphConflictResolver -->|compares edges| MetadataGraphEdge
  DefaultGraphConflictResolutionPolicy -->|implements| GraphConflictResolutionPolicy
  DefaultGraphConflictResolutionPolicy -->|chooses between edges| MetadataGraphEdge
  GraphConflictResolutionPolicy -->|selects winning edge| MetadataGraphEdge
  MetadataGraph -->|contains vertices| MetadataGraphVertex
  MetadataGraph -->|contains edges| MetadataGraphEdge
  MetadataGraphVertex -->|wraps artifact metadata| ArtifactMetadata
  MetadataSource -->|retrieves metadata for| ArtifactMetadata
  MetadataSource -->|throws| MetadataRetrievalException
  MetadataResolutionResult -->|holds resolved tree| MetadataTreeNode
  MetadataResolutionResult -->|records exceptions| MetadataResolutionException
  MetadataResolutionRequest -->|requests resolution of| ArtifactMetadata
  MetadataTreeNode -->|node artifact| ArtifactMetadata
  MetadataRetrievalException -->|reports failing artifact| ArtifactMetadata
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| ClasspathTransformation->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:42 | ✅ | tên MetadataGraph xuất hiện trong code của ClasspathTransformation |
| ClasspathTransformation->ClasspathContainer | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:42 | ✅ | tên ClasspathContainer xuất hiện trong code của ClasspathTransformation |
| ClasspathTransformation->MetadataGraphTransformationException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:43 | ✅ | tên MetadataGraphTransformationException xuất hiện trong code của ClasspathTransformation |
| DefaultClasspathTransformation->ClasspathTransformation | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:36<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:37 | ✅ | tên ClasspathTransformation xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->GraphConflictResolver | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:39 | ✅ | tên GraphConflictResolver xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:42<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:49<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:79 | ✅ | tên MetadataGraph xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->ClasspathContainer | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:42<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:55<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:81 | ✅ | tên ClasspathContainer xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:83<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:94 | ✅ | tên MetadataGraphVertex xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:124<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:127<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:128 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultClasspathTransformation |
| ClasspathContainer->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:33<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:34<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:44 | ✅ | tên ArtifactMetadata xuất hiện trong code của ClasspathContainer |
| GraphConflictResolver->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolver.java:44 | ✅ | tên MetadataGraph xuất hiện trong code của GraphConflictResolver |
| GraphConflictResolver->GraphConflictResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolver.java:45 | ✅ | tên GraphConflictResolutionException xuất hiện trong code của GraphConflictResolver |
| DefaultGraphConflictResolver->GraphConflictResolver | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:34<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:35 | ✅ | tên GraphConflictResolver xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->GraphConflictResolutionPolicy | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:39<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:40<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:47 | ✅ | tên GraphConflictResolutionPolicy xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:44<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:72<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:77 | ✅ | tên MetadataGraph xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:54<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:67<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:81 | ✅ | tên MetadataGraphVertex xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:87<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:88<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:176 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolutionPolicy->GraphConflictResolutionPolicy | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:30<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:31 | ✅ | tên GraphConflictResolutionPolicy xuất hiện trong code của DefaultGraphConflictResolutionPolicy |
| DefaultGraphConflictResolutionPolicy->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:44 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultGraphConflictResolutionPolicy |
| GraphConflictResolutionPolicy->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolutionPolicy.java:31 | ✅ | tên MetadataGraphEdge xuất hiện trong code của GraphConflictResolutionPolicy |
| MetadataGraph->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:48<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:53 | ✅ | tên MetadataGraphVertex xuất hiện trong code của MetadataGraph |
| MetadataGraph->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:53<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:55<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:138 | ✅ | tên MetadataGraphEdge xuất hiện trong code của MetadataGraph |
| MetadataGraphVertex->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:29<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:35<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:40 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataGraphVertex |
| MetadataSource->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:35 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataSource |
| MetadataSource->MetadataRetrievalException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:36 | ✅ | tên MetadataRetrievalException xuất hiện trong code của MetadataSource |
| MetadataResolutionResult->MetadataTreeNode | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:32<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:49 | ✅ | tên MetadataTreeNode xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->MetadataResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:67<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:80 | ✅ | tên MetadataResolutionException xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionRequest->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:27<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:36<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:43 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataResolutionRequest |
| MetadataTreeNode->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:31<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:51<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:62 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataTreeNode |
| MetadataRetrievalException->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataRetrievalException.java:28<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataRetrievalException.java:42<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataRetrievalException.java:48 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataRetrievalException |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| GraphConflictResolver->GraphConflictResolutionPolicy | not_supported | The GraphConflictResolver interface never references the policy. Only the implementation, DefaultGraphConflictResolver, injects it, at line 39. So the dependency is in the implementation class, not in the diagram's component file. |
| MetadataGraphEdge->ArtifactMetadata | not_supported | The only import in MetadataGraphEdge is ArtifactScopeEnum. A grep for ArtifactMetadata in that file found no match. |
| MetadataSource->MetadataResolutionRequest | not_supported | retrieve() takes an ArtifactMetadata and repositories, and returns a MetadataResolution. MetadataResolutionRequest does not appear in MetadataSource. |
| MetadataSource->MetadataResolutionResult | not_supported | retrieve() returns MetadataResolution, not MetadataResolutionResult. MetadataResolutionResult does not appear in MetadataSource. |
| MetadataResolution->MetadataTreeNode | not_supported | MetadataResolution holds an ArtifactMetadata and repositories. A grep for MetadataTreeNode in that file found no match. |
| MetadataResolutionRequest->MetadataResolutionRequestTypeEnum | not_supported | A grep for MetadataResolutionRequestTypeEnum in MetadataResolutionRequest.java found no match. The enum is used in MetadataResolutionResult instead. |
