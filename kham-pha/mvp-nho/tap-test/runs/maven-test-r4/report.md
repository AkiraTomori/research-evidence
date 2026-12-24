# Sơ đồ có kiểm chứng: `org.apache.maven.repository.metadata`

- 21 class; đề xuất 41 quan hệ; **giữ 36** (36 trực tiếp, 0 gián tiếp), bỏ 5 (không có bằng chứng).
- Quét trước xác nhận 36; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.14; sinh $0.08/26s, kiểm lần 1 $0.06/25s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  DefaultClasspathTransformation -->|implements| ClasspathTransformation
  DefaultClasspathTransformation -->|resolves graph conflicts via| GraphConflictResolver
  DefaultClasspathTransformation -->|transforms dependency graph| MetadataGraph
  DefaultClasspathTransformation -->|visits entry and vertices| MetadataGraphVertex
  DefaultClasspathTransformation -->|builds classpath into| ClasspathContainer
  DefaultClasspathTransformation -->|adds artifacts to classpath| ArtifactMetadata
  DefaultClasspathTransformation -->|throws| MetadataGraphTransformationException
  ClasspathTransformation -->|takes graph as input| MetadataGraph
  ClasspathTransformation -->|produces| ClasspathContainer
  ClasspathTransformation -->|throws| MetadataGraphTransformationException
  DefaultGraphConflictResolver -->|implements| GraphConflictResolver
  DefaultGraphConflictResolver -->|delegates edge selection to| GraphConflictResolutionPolicy
  DefaultGraphConflictResolver -->|resolves and builds clean graph| MetadataGraph
  DefaultGraphConflictResolver -->|processes vertices| MetadataGraphVertex
  DefaultGraphConflictResolver -->|cleans incident edges| MetadataGraphEdge
  DefaultGraphConflictResolver -->|throws| GraphConflictResolutionException
  GraphConflictResolver -->|resolves conflicts in| MetadataGraph
  GraphConflictResolver -->|throws| GraphConflictResolutionException
  GraphConflictResolutionPolicy -->|selects among edges| MetadataGraphEdge
  DefaultGraphConflictResolutionPolicy -->|implements| GraphConflictResolutionPolicy
  DefaultGraphConflictResolutionPolicy -->|picks closest/newest edge| MetadataGraphEdge
  MetadataGraph -->|contains vertices| MetadataGraphVertex
  MetadataGraph -->|contains edges| MetadataGraphEdge
  MetadataGraphEdge -->|connects source and target| MetadataGraphVertex
  MetadataGraphVertex -->|wraps artifact metadata| ArtifactMetadata
  ClasspathContainer -->|holds classpath entries| ArtifactMetadata
  ClasspathContainer -->|exposes classpath as tree| MetadataTreeNode
  ClasspathContainer -->|throws| MetadataResolutionException
  MetadataTreeNode -->|node artifact| ArtifactMetadata
  MetadataSource -->|returns| MetadataResolution
  MetadataSource -->|retrieves metadata for| ArtifactMetadata
  MetadataSource -->|throws| MetadataRetrievalException
  MetadataResolutionRequest -->|requests resolution of| ArtifactMetadata
  MetadataResolutionResult -->|holds resolved graph| MetadataGraph
  MetadataResolutionResult -->|records exceptions| MetadataResolutionException
  MetadataRetrievalException -->|records failing artifact| ArtifactMetadata
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| DefaultClasspathTransformation->ClasspathTransformation | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:36<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:37 | ✅ | tên ClasspathTransformation xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->GraphConflictResolver | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:39 | ✅ | tên GraphConflictResolver xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:42<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:49<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:79 | ✅ | tên MetadataGraph xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:83<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:94 | ✅ | tên MetadataGraphVertex xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->ClasspathContainer | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:42<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:55<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:81 | ✅ | tên ClasspathContainer xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:58<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:96 | ✅ | tên ArtifactMetadata xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraphTransformationException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:43<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:69 | ✅ | tên MetadataGraphTransformationException xuất hiện trong code của DefaultClasspathTransformation |
| ClasspathTransformation->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:42 | ✅ | tên MetadataGraph xuất hiện trong code của ClasspathTransformation |
| ClasspathTransformation->ClasspathContainer | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:42 | ✅ | tên ClasspathContainer xuất hiện trong code của ClasspathTransformation |
| ClasspathTransformation->MetadataGraphTransformationException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:43 | ✅ | tên MetadataGraphTransformationException xuất hiện trong code của ClasspathTransformation |
| DefaultGraphConflictResolver->GraphConflictResolver | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:34<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:35 | ✅ | tên GraphConflictResolver xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->GraphConflictResolutionPolicy | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:39<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:40<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:47 | ✅ | tên GraphConflictResolutionPolicy xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:44<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:72<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:77 | ✅ | tên MetadataGraph xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:54<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:67<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:81 | ✅ | tên MetadataGraphVertex xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:87<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:88<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:176 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->GraphConflictResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:47<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:60 | ✅ | tên GraphConflictResolutionException xuất hiện trong code của DefaultGraphConflictResolver |
| GraphConflictResolver->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolver.java:44 | ✅ | tên MetadataGraph xuất hiện trong code của GraphConflictResolver |
| GraphConflictResolver->GraphConflictResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolver.java:45 | ✅ | tên GraphConflictResolutionException xuất hiện trong code của GraphConflictResolver |
| GraphConflictResolutionPolicy->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolutionPolicy.java:31 | ✅ | tên MetadataGraphEdge xuất hiện trong code của GraphConflictResolutionPolicy |
| DefaultGraphConflictResolutionPolicy->GraphConflictResolutionPolicy | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:30<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:31 | ✅ | tên GraphConflictResolutionPolicy xuất hiện trong code của DefaultGraphConflictResolutionPolicy |
| DefaultGraphConflictResolutionPolicy->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:44 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultGraphConflictResolutionPolicy |
| MetadataGraph->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:48<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:53 | ✅ | tên MetadataGraphVertex xuất hiện trong code của MetadataGraph |
| MetadataGraph->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:53<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:55<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:138 | ✅ | tên MetadataGraphEdge xuất hiện trong code của MetadataGraph |
| MetadataGraphEdge->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphEdge.java:44<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphEdge.java:46<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphEdge.java:141 | ✅ | tên MetadataGraphVertex xuất hiện trong code của MetadataGraphEdge |
| MetadataGraphVertex->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:29<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:35<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:40 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataGraphVertex |
| ClasspathContainer->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:33<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:34<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:44 | ✅ | tên ArtifactMetadata xuất hiện trong code của ClasspathContainer |
| ClasspathContainer->MetadataTreeNode | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:71<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:76<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:77 | ✅ | tên MetadataTreeNode xuất hiện trong code của ClasspathContainer |
| ClasspathContainer->MetadataResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:71 | ✅ | tên MetadataResolutionException xuất hiện trong code của ClasspathContainer |
| MetadataTreeNode->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:31<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:51<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:62 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataTreeNode |
| MetadataSource->MetadataResolution | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:34 | ✅ | tên MetadataResolution xuất hiện trong code của MetadataSource |
| MetadataSource->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:35 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataSource |
| MetadataSource->MetadataRetrievalException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:36 | ✅ | tên MetadataRetrievalException xuất hiện trong code của MetadataSource |
| MetadataResolutionRequest->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:27<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:36<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:43 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataResolutionRequest |
| MetadataResolutionResult->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:63<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:66 | ✅ | tên MetadataGraph xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->MetadataResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:67<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:80 | ✅ | tên MetadataResolutionException xuất hiện trong code của MetadataResolutionResult |
| MetadataRetrievalException->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataRetrievalException.java:28<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataRetrievalException.java:42<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataRetrievalException.java:48 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataRetrievalException |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| GraphConflictResolutionPolicy->GraphConflictResolutionException | not_supported | The interface only declares apply(MetadataGraphEdge, MetadataGraphEdge). It has no throws clause and no reference to GraphConflictResolutionException. |
| MetadataGraphEdge->ArtifactMetadata | not_supported | The edge class refers to MetadataGraphVertex (source and target) and ArtifactScopeEnum. A search of the file found no ArtifactMetadata reference. |
| MetadataResolution->MetadataTreeNode | not_supported | MetadataResolution holds an ArtifactMetadata and a collection of ArtifactRepository. A search found no MetadataTreeNode reference. |
| MetadataResolutionRequest->MetadataResolutionRequestTypeEnum | not_supported | The request class has the query (ArtifactMetadata) and repository fields. A search found no use of the type enum. |
| MetadataResolutionResult->ArtifactMetadata | not_supported | The result class uses MetadataTreeNode directly. A search found no direct ArtifactMetadata reference. The link is only indirect, through MetadataTreeNode. |
