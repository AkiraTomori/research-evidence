# Sơ đồ có kiểm chứng: `org.apache.maven.repository.metadata`

- 21 class; đề xuất 42 quan hệ; **giữ 41** (41 trực tiếp, 0 gián tiếp), bỏ 1 (không có bằng chứng).
- Quét trước xác nhận 41; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.13; sinh $0.08/30s, kiểm lần 1 $0.02/17s, kiểm lần 2 $0.03/15s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  ClasspathContainer -->|holds classpath list of| ArtifactMetadata
  ClasspathContainer -->|exposes classpath as tree| MetadataTreeNode
  ClasspathContainer -->|throws| MetadataResolutionException
  DefaultClasspathTransformation -->|implements| ClasspathTransformation
  DefaultClasspathTransformation -->|transforms graph| MetadataGraph
  DefaultClasspathTransformation -->|produces| ClasspathContainer
  DefaultClasspathTransformation -->|cleans graph conflicts| GraphConflictResolver
  DefaultClasspathTransformation -->|visits vertices| MetadataGraphVertex
  DefaultClasspathTransformation -->|orders edges| MetadataGraphEdge
  DefaultClasspathTransformation -->|throws| MetadataGraphTransformationException
  ClasspathTransformation -->|input graph| MetadataGraph
  ClasspathTransformation -->|returns| ClasspathContainer
  ClasspathTransformation -->|throws| MetadataGraphTransformationException
  DefaultGraphConflictResolver -->|implements| GraphConflictResolver
  DefaultGraphConflictResolver -->|delegates conflict choice| GraphConflictResolutionPolicy
  DefaultGraphConflictResolver -->|resolves conflicts in| MetadataGraph
  DefaultGraphConflictResolver -->|traverses| MetadataGraphVertex
  DefaultGraphConflictResolver -->|selects| MetadataGraphEdge
  DefaultGraphConflictResolver -->|throws| GraphConflictResolutionException
  GraphConflictResolver -->|resolves| MetadataGraph
  GraphConflictResolver -->|throws| GraphConflictResolutionException
  DefaultGraphConflictResolutionPolicy -->|implements| GraphConflictResolutionPolicy
  DefaultGraphConflictResolutionPolicy -->|picks winning edge| MetadataGraphEdge
  GraphConflictResolutionPolicy -->|compares edges| MetadataGraphEdge
  MetadataGraph -->|contains vertices| MetadataGraphVertex
  MetadataGraph -->|contains edges| MetadataGraphEdge
  MetadataGraph -->|built from tree| MetadataTreeNode
  MetadataGraph -->|looks up vertices by| ArtifactMetadata
  MetadataGraph -->|throws| MetadataResolutionException
  MetadataGraphVertex -->|wraps| ArtifactMetadata
  MetadataTreeNode -->|holds| ArtifactMetadata
  MetadataTreeNode -->|throws| MetadataResolutionException
  MetadataResolution -->|wraps resolved| ArtifactMetadata
  MetadataResolutionRequest -->|query target| ArtifactMetadata
  MetadataResolutionResult -->|holds result tree| MetadataTreeNode
  MetadataResolutionResult -->|builds graph| MetadataGraph
  MetadataResolutionResult -->|graph type| MetadataResolutionRequestTypeEnum
  MetadataResolutionResult -->|throws| MetadataResolutionException
  MetadataSource -->|returns| MetadataResolution
  MetadataSource -->|retrieves for| ArtifactMetadata
  MetadataSource -->|throws| MetadataRetrievalException
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| ClasspathContainer->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:33<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:34<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:44 | ✅ | tên ArtifactMetadata xuất hiện trong code của ClasspathContainer |
| ClasspathContainer->MetadataTreeNode | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:71<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:76<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:77 | ✅ | tên MetadataTreeNode xuất hiện trong code của ClasspathContainer |
| ClasspathContainer->MetadataResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathContainer.java:71 | ✅ | tên MetadataResolutionException xuất hiện trong code của ClasspathContainer |
| DefaultClasspathTransformation->ClasspathTransformation | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:36<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:37 | ✅ | tên ClasspathTransformation xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:42<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:49<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:79 | ✅ | tên MetadataGraph xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->ClasspathContainer | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:42<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:55<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:81 | ✅ | tên ClasspathContainer xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->GraphConflictResolver | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:39 | ✅ | tên GraphConflictResolver xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:83<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:94 | ✅ | tên MetadataGraphVertex xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:124<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:127<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:128 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultClasspathTransformation |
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
| DefaultGraphConflictResolutionPolicy->GraphConflictResolutionPolicy | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:30<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:31 | ✅ | tên GraphConflictResolutionPolicy xuất hiện trong code của DefaultGraphConflictResolutionPolicy |
| DefaultGraphConflictResolutionPolicy->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:44 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultGraphConflictResolutionPolicy |
| GraphConflictResolutionPolicy->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolutionPolicy.java:31 | ✅ | tên MetadataGraphEdge xuất hiện trong code của GraphConflictResolutionPolicy |
| MetadataGraph->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:48<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:53 | ✅ | tên MetadataGraphVertex xuất hiện trong code của MetadataGraph |
| MetadataGraph->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:53<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:55<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:138 | ✅ | tên MetadataGraphEdge xuất hiện trong code của MetadataGraph |
| MetadataGraph->MetadataTreeNode | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:92<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:105<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:124 | ✅ | tên MetadataTreeNode xuất hiện trong code của MetadataGraph |
| MetadataGraph->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:137<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:156<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:174 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataGraph |
| MetadataGraph->MetadataResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:78<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:92<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:106 | ✅ | tên MetadataResolutionException xuất hiện trong code của MetadataGraph |
| MetadataGraphVertex->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:29<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:35<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:40 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataGraphVertex |
| MetadataTreeNode->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:31<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:51<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:62 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataTreeNode |
| MetadataTreeNode->MetadataResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:85<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:87 | ✅ | tên MetadataResolutionException xuất hiện trong code của MetadataTreeNode |
| MetadataResolution->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolution.java:32<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolution.java:37<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolution.java:41 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataResolution |
| MetadataResolutionRequest->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:27<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:36<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:43 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataResolutionRequest |
| MetadataResolutionResult->MetadataTreeNode | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:32<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:49 | ✅ | tên MetadataTreeNode xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:63<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:66 | ✅ | tên MetadataGraph xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->MetadataResolutionRequestTypeEnum | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:79<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:93<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:95 | ✅ | tên MetadataResolutionRequestTypeEnum xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->MetadataResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:67<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:80 | ✅ | tên MetadataResolutionException xuất hiện trong code của MetadataResolutionResult |
| MetadataSource->MetadataResolution | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:34 | ✅ | tên MetadataResolution xuất hiện trong code của MetadataSource |
| MetadataSource->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:35 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataSource |
| MetadataSource->MetadataRetrievalException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:36 | ✅ | tên MetadataRetrievalException xuất hiện trong code của MetadataSource |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| MetadataResolutionRequest->MetadataResolutionRequestTypeEnum | not_supported | MetadataResolutionRequest.java doesn't mention MetadataResolutionRequestTypeEnum. A grep of the repository found the enum used only in MetadataResolutionResult.java. The imports in MetadataResolutionRequest are only java.util.List and ArtifactRepository. |
