# Sơ đồ có kiểm chứng: `org.apache.maven.repository.metadata`

- 21 class; đề xuất 48 quan hệ; **giữ 43** (43 trực tiếp, 0 gián tiếp), bỏ 5 (không có bằng chứng).
- Quét trước xác nhận 43; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.12; sinh $0.06/22s, kiểm lần 1 $0.07/27s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  ClasspathContainer -->|holds list of artifacts| ArtifactMetadata
  ClasspathContainer -->|builds classpath tree| MetadataTreeNode
  ClasspathContainer -->|throws| MetadataResolutionException
  DefaultClasspathTransformation -->|implements| ClasspathTransformation
  DefaultClasspathTransformation -->|transforms graph| MetadataGraph
  DefaultClasspathTransformation -->|traverses vertices| MetadataGraphVertex
  DefaultClasspathTransformation -->|traverses edges| MetadataGraphEdge
  DefaultClasspathTransformation -->|produces classpath| ClasspathContainer
  DefaultClasspathTransformation -->|resolves conflicts| GraphConflictResolver
  DefaultClasspathTransformation -->|throws| MetadataGraphTransformationException
  ClasspathTransformation -->|input graph| MetadataGraph
  ClasspathTransformation -->|returns classpath| ClasspathContainer
  ClasspathTransformation -->|throws| MetadataGraphTransformationException
  DefaultGraphConflictResolver -->|implements| GraphConflictResolver
  DefaultGraphConflictResolver -->|applies policy| GraphConflictResolutionPolicy
  DefaultGraphConflictResolver -->|resolves graph| MetadataGraph
  DefaultGraphConflictResolver -->|selects edges| MetadataGraphEdge
  DefaultGraphConflictResolver -->|walks vertices| MetadataGraphVertex
  DefaultGraphConflictResolver -->|throws| GraphConflictResolutionException
  DefaultGraphConflictResolutionPolicy -->|implements| GraphConflictResolutionPolicy
  DefaultGraphConflictResolutionPolicy -->|chooses between edges| MetadataGraphEdge
  GraphConflictResolutionPolicy -->|compares edges| MetadataGraphEdge
  GraphConflictResolver -->|resolves graph| MetadataGraph
  GraphConflictResolver -->|throws| GraphConflictResolutionException
  MetadataGraph -->|contains vertices| MetadataGraphVertex
  MetadataGraph -->|contains edges| MetadataGraphEdge
  MetadataGraph -->|built from tree| MetadataTreeNode
  MetadataGraph -->|throws| MetadataResolutionException
  MetadataGraphVertex -->|wraps artifact| ArtifactMetadata
  MetadataTreeNode -->|node artifact| ArtifactMetadata
  MetadataTreeNode -->|throws| MetadataResolutionException
  MetadataResolutionResult -->|builds graph| MetadataGraph
  MetadataResolutionResult -->|holds resolved tree| MetadataTreeNode
  MetadataResolutionResult -->|transforms to classpath| ClasspathTransformation
  MetadataResolutionResult -->|resolves conflicts| GraphConflictResolver
  MetadataResolutionResult -->|returns classpath| ClasspathContainer
  MetadataResolutionResult -->|throws| MetadataResolutionException
  MetadataResolutionResult -->|throws| GraphConflictResolutionException
  MetadataResolutionResult -->|throws| MetadataGraphTransformationException
  MetadataResolutionRequest -->|requested artifact| ArtifactMetadata
  MetadataSource -->|retrieves metadata for| ArtifactMetadata
  MetadataSource -->|returns resolution| MetadataResolution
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
| DefaultClasspathTransformation->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:83<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:94 | ✅ | tên MetadataGraphVertex xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:124<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:127<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:128 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->ClasspathContainer | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:42<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:55<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:81 | ✅ | tên ClasspathContainer xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->GraphConflictResolver | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:39 | ✅ | tên GraphConflictResolver xuất hiện trong code của DefaultClasspathTransformation |
| DefaultClasspathTransformation->MetadataGraphTransformationException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:43<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultClasspathTransformation.java:69 | ✅ | tên MetadataGraphTransformationException xuất hiện trong code của DefaultClasspathTransformation |
| ClasspathTransformation->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:42 | ✅ | tên MetadataGraph xuất hiện trong code của ClasspathTransformation |
| ClasspathTransformation->ClasspathContainer | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:42 | ✅ | tên ClasspathContainer xuất hiện trong code của ClasspathTransformation |
| ClasspathTransformation->MetadataGraphTransformationException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/ClasspathTransformation.java:43 | ✅ | tên MetadataGraphTransformationException xuất hiện trong code của ClasspathTransformation |
| DefaultGraphConflictResolver->GraphConflictResolver | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:34<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:35 | ✅ | tên GraphConflictResolver xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->GraphConflictResolutionPolicy | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:39<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:40<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:47 | ✅ | tên GraphConflictResolutionPolicy xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:44<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:72<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:77 | ✅ | tên MetadataGraph xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:87<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:88<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:176 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:54<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:67<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:81 | ✅ | tên MetadataGraphVertex xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolver->GraphConflictResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:47<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolver.java:60 | ✅ | tên GraphConflictResolutionException xuất hiện trong code của DefaultGraphConflictResolver |
| DefaultGraphConflictResolutionPolicy->GraphConflictResolutionPolicy | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:30<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:31 | ✅ | tên GraphConflictResolutionPolicy xuất hiện trong code của DefaultGraphConflictResolutionPolicy |
| DefaultGraphConflictResolutionPolicy->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/DefaultGraphConflictResolutionPolicy.java:44 | ✅ | tên MetadataGraphEdge xuất hiện trong code của DefaultGraphConflictResolutionPolicy |
| GraphConflictResolutionPolicy->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolutionPolicy.java:31 | ✅ | tên MetadataGraphEdge xuất hiện trong code của GraphConflictResolutionPolicy |
| GraphConflictResolver->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolver.java:44 | ✅ | tên MetadataGraph xuất hiện trong code của GraphConflictResolver |
| GraphConflictResolver->GraphConflictResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/GraphConflictResolver.java:45 | ✅ | tên GraphConflictResolutionException xuất hiện trong code của GraphConflictResolver |
| MetadataGraph->MetadataGraphVertex | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:48<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:53 | ✅ | tên MetadataGraphVertex xuất hiện trong code của MetadataGraph |
| MetadataGraph->MetadataGraphEdge | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:53<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:55<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:138 | ✅ | tên MetadataGraphEdge xuất hiện trong code của MetadataGraph |
| MetadataGraph->MetadataTreeNode | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:92<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:105<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:124 | ✅ | tên MetadataTreeNode xuất hiện trong code của MetadataGraph |
| MetadataGraph->MetadataResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:78<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:92<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraph.java:106 | ✅ | tên MetadataResolutionException xuất hiện trong code của MetadataGraph |
| MetadataGraphVertex->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:29<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:35<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataGraphVertex.java:40 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataGraphVertex |
| MetadataTreeNode->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:31<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:51<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:62 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataTreeNode |
| MetadataTreeNode->MetadataResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:85<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataTreeNode.java:87 | ✅ | tên MetadataResolutionException xuất hiện trong code của MetadataTreeNode |
| MetadataResolutionResult->MetadataGraph | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:63<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:66 | ✅ | tên MetadataGraph xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->MetadataTreeNode | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:32<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:45<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:49 | ✅ | tên MetadataTreeNode xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->ClasspathTransformation | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:38<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:58 | ✅ | tên ClasspathTransformation xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->GraphConflictResolver | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:40<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:59 | ✅ | tên GraphConflictResolver xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->ClasspathContainer | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:109<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:126 | ✅ | tên ClasspathContainer xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->MetadataResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:62<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:67<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:80 | ✅ | tên MetadataResolutionException xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->GraphConflictResolutionException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:67<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:80 | ✅ | tên GraphConflictResolutionException xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionResult->MetadataGraphTransformationException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:110<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionResult.java:125 | ✅ | tên MetadataGraphTransformationException xuất hiện trong code của MetadataResolutionResult |
| MetadataResolutionRequest->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:27<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:36<br>maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataResolutionRequest.java:43 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataResolutionRequest |
| MetadataSource->ArtifactMetadata | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:35 | ✅ | tên ArtifactMetadata xuất hiện trong code của MetadataSource |
| MetadataSource->MetadataResolution | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:34 | ✅ | tên MetadataResolution xuất hiện trong code của MetadataSource |
| MetadataSource->MetadataRetrievalException | supported | quét trước | maven-compat/src/main/java/org/apache/maven/repository/metadata/MetadataSource.java:36 | ✅ | tên MetadataRetrievalException xuất hiện trong code của MetadataSource |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| GraphConflictResolver->GraphConflictResolutionPolicy | not_supported | GraphConflictResolver is an interface whose only method is resolveConflicts(MetadataGraph, ArtifactScopeEnum). It doesn't reference the policy. Only a comment in the policy file says the policy is injected into the resolver. |
| MetadataGraphEdge->ArtifactMetadata | not_supported | A search of MetadataGraphEdge.java found no reference to ArtifactMetadata. |
| MetadataResolutionResult->ArtifactMetadata | not_supported | A search of MetadataResolutionResult.java found no reference to ArtifactMetadata. The class uses MetadataTreeNode, GraphConflictResolver and the request type enum. |
| MetadataResolutionRequest->MetadataResolutionRequestTypeEnum | not_supported | The request class has only the fields query, localRepository and remoteRepositories. It doesn't use the type enum. |
| MetadataResolution->MetadataTreeNode | not_supported | MetadataResolution holds an ArtifactMetadata and a collection of repositories. A search of MetadataResolution.java found no reference to MetadataTreeNode. |
