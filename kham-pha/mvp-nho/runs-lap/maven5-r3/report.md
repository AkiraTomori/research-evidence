# Sơ đồ có kiểm chứng: `org.apache.maven.lifecycle.internal`

- 33 class; đề xuất 42 quan hệ; **giữ 34** (34 trực tiếp, 0 gián tiếp), bỏ 8 (không có bằng chứng).
- Quét trước xác nhận 34; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.21; sinh $0.06/24s, kiểm lần 1 $0.09/28s, kiểm lần 2 $0.05/10s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp (qua class cha/interface).

```mermaid
flowchart LR
  LifecycleStarter -->|fires session events| ExecutionEventCatapult
  LifecycleStarter -->|computes project build list| BuildListCalculator
  LifecycleStarter -->|logs debug info| LifecycleDebugLogger
  LifecycleStarter -->|calculates task segments| LifecycleTaskSegmentCalculator
  LifecycleStarter -->|creates reactor context| ReactorContext
  BuildListCalculator -->|creates| ProjectBuildList
  BuildListCalculator -->|creates| ProjectSegment
  BuildListCalculator -->|iterates over| TaskSegment
  ProjectBuildList -->|contains| ProjectSegment
  ProjectSegment -->|executes| TaskSegment
  DefaultLifecycleTaskSegmentCalculator -->|implements| LifecycleTaskSegmentCalculator
  DefaultLifecycleTaskSegmentCalculator -->|resolves goal descriptors| MojoDescriptorCreator
  DefaultLifecycleTaskSegmentCalculator -->|resolves plugin versions| LifecyclePluginResolver
  DefaultLifecycleTaskSegmentCalculator -->|creates| TaskSegment
  MojoDescriptorCreator -->|resolves plugin versions| LifecyclePluginResolver
  DefaultLifecycleExecutionPlanCalculator -->|implements| LifecycleExecutionPlanCalculator
  DefaultLifecycleExecutionPlanCalculator -->|creates mojo descriptors| MojoDescriptorCreator
  DefaultLifecycleExecutionPlanCalculator -->|resolves plugin versions| LifecyclePluginResolver
  DefaultLifecycleExecutionPlanCalculator -->|computes lifecycle mappings| DefaultLifecycleMappingDelegate
  DefaultLifecycleExecutionPlanCalculator -->|configures mojo executions| DefaultMojoExecutionConfigurator
  LifecycleModuleBuilder -->|executes mojos| MojoExecutor
  LifecycleModuleBuilder -->|fires project events| ExecutionEventCatapult
  LifecycleModuleBuilder -->|updates build status| ReactorContext
  MojoExecutor -->|resolves mojo dependencies| LifecycleDependencyResolver
  MojoExecutor -->|fires mojo events| ExecutionEventCatapult
  MojoExecutor -->|tracks dependency requirements| DependencyContext
  MojoExecutor -->|records phases| PhaseRecorder
  MojoExecutor -->|looks up projects| ProjectIndex
  LifecycleDependencyResolver -->|creates project artifacts| ProjectArtifactFactory
  DefaultProjectArtifactFactory -->|implements| ProjectArtifactFactory
  DefaultExecutionEventCatapult -->|implements| ExecutionEventCatapult
  DefaultExecutionEventCatapult -->|creates events| DefaultExecutionEvent
  ReactorContext -->|holds| ProjectIndex
  ReactorContext -->|holds| ReactorBuildStatus
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| LifecycleStarter->ExecutionEventCatapult | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:47 | ✅ | tên ExecutionEventCatapult xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->BuildListCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:56 | ✅ | tên BuildListCalculator xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->LifecycleDebugLogger | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:59 | ✅ | tên LifecycleDebugLogger xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->LifecycleTaskSegmentCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:62 | ✅ | tên LifecycleTaskSegmentCalculator xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->ReactorContext | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:73<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:102 | ✅ | tên ReactorContext xuất hiện trong code của LifecycleStarter |
| BuildListCalculator->ProjectBuildList | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:38<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:64 | ✅ | tên ProjectBuildList xuất hiện trong code của BuildListCalculator |
| BuildListCalculator->ProjectSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:39<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:57 | ✅ | tên ProjectSegment xuất hiện trong code của BuildListCalculator |
| BuildListCalculator->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:38<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:43 | ✅ | tên TaskSegment xuất hiện trong code của BuildListCalculator |
| ProjectBuildList->ProjectSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectBuildList.java:44<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectBuildList.java:45<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectBuildList.java:47 | ✅ | tên ProjectSegment xuất hiện trong code của ProjectBuildList |
| ProjectSegment->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectSegment.java:60<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectSegment.java:68<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectSegment.java:85 | ✅ | tên TaskSegment xuất hiện trong code của ProjectSegment |
| DefaultLifecycleTaskSegmentCalculator->LifecycleTaskSegmentCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:53<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:54 | ✅ | tên LifecycleTaskSegmentCalculator xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultLifecycleTaskSegmentCalculator->MojoDescriptorCreator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:56 | ✅ | tên MojoDescriptorCreator xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultLifecycleTaskSegmentCalculator->LifecyclePluginResolver | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:59 | ✅ | tên LifecyclePluginResolver xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultLifecycleTaskSegmentCalculator->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:63<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:79<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:83 | ✅ | tên TaskSegment xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| MojoDescriptorCreator->LifecyclePluginResolver | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoDescriptorCreator.java:78<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoDescriptorCreator.java:86 | ✅ | tên LifecyclePluginResolver xuất hiện trong code của MojoDescriptorCreator |
| DefaultLifecycleExecutionPlanCalculator->LifecycleExecutionPlanCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:68<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:69 | ✅ | tên LifecycleExecutionPlanCalculator xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->MojoDescriptorCreator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:80<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:101<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:290 | ✅ | tên MojoDescriptorCreator xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->LifecyclePluginResolver | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:83<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:102 | ✅ | tên LifecyclePluginResolver xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->DefaultLifecycleMappingDelegate | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:85 | ✅ | tên DefaultLifecycleMappingDelegate xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->DefaultMojoExecutionConfigurator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:108 | ✅ | tên DefaultMojoExecutionConfigurator xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| LifecycleModuleBuilder->MojoExecutor | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleModuleBuilder.java:52 | ✅ | tên MojoExecutor xuất hiện trong code của LifecycleModuleBuilder |
| LifecycleModuleBuilder->ExecutionEventCatapult | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleModuleBuilder.java:58 | ✅ | tên ExecutionEventCatapult xuất hiện trong code của LifecycleModuleBuilder |
| LifecycleModuleBuilder->ReactorContext | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleModuleBuilder.java:72<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleModuleBuilder.java:79 | ✅ | tên ReactorContext xuất hiện trong code của LifecycleModuleBuilder |
| MojoExecutor->LifecycleDependencyResolver | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:86<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:381 | ✅ | tên LifecycleDependencyResolver xuất hiện trong code của MojoExecutor |
| MojoExecutor->ExecutionEventCatapult | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:89 | ✅ | tên ExecutionEventCatapult xuất hiện trong code của MojoExecutor |
| MojoExecutor->DependencyContext | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:100<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:106<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:149 | ✅ | tên DependencyContext xuất hiện trong code của MojoExecutor |
| MojoExecutor->PhaseRecorder | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:151<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:172 | ✅ | tên PhaseRecorder xuất hiện trong code của MojoExecutor |
| MojoExecutor->ProjectIndex | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:146<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:170<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:181 | ✅ | tên ProjectIndex xuất hiện trong code của MojoExecutor |
| LifecycleDependencyResolver->ProjectArtifactFactory | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleDependencyResolver.java:75 | ✅ | tên ProjectArtifactFactory xuất hiện trong code của LifecycleDependencyResolver |
| DefaultProjectArtifactFactory->ProjectArtifactFactory | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultProjectArtifactFactory.java:37 | ✅ | tên ProjectArtifactFactory xuất hiện trong code của DefaultProjectArtifactFactory |
| DefaultExecutionEventCatapult->ExecutionEventCatapult | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultExecutionEventCatapult.java:34<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultExecutionEventCatapult.java:35 | ✅ | tên ExecutionEventCatapult xuất hiện trong code của DefaultExecutionEventCatapult |
| DefaultExecutionEventCatapult->DefaultExecutionEvent | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultExecutionEventCatapult.java:46 | ✅ | tên DefaultExecutionEvent xuất hiện trong code của DefaultExecutionEventCatapult |
| ReactorContext->ProjectIndex | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:34<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:42<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:59 | ✅ | tên ProjectIndex xuất hiện trong code của ReactorContext |
| ReactorContext->ReactorBuildStatus | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:38<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:44<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:51 | ✅ | tên ReactorBuildStatus xuất hiện trong code của ReactorContext |

## Quan hệ gián tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| TaskSegment->GoalTask | not_supported | TaskSegment only mentions GoalTask in a comment and holds tasks as Object. DefaultLifecycleTaskSegmentCalculator is what creates GoalTask and adds it to the segment. |
| TaskSegment->LifecycleTask | not_supported | TaskSegment only mentions LifecycleTask in a comment and holds tasks as Object. DefaultLifecycleTaskSegmentCalculator is what creates LifecycleTask and adds it to the segment. |
| LifecycleModuleBuilder->LifecycleExecutionPlanCalculator | not_supported | LifecycleModuleBuilder never references LifecycleExecutionPlanCalculator. Its injected fields are MojoExecutor, BuilderCommon and ExecutionEventCatapult. It gets the plan through builderCommon.resolveBuildPlan(...). The calculator is a field of BuilderCommon, so the dependency is indirect, not direct. |
| LifecycleModuleBuilder->ProjectSegment | not_supported | LifecycleModuleBuilder takes a TaskSegment and never references ProjectSegment. BuildListCalculator creates ProjectSegment. |
| MojoExecutor->ExecutionPlanItem | not_supported | A grep of MojoExecutor.java for ExecutionPlanItem found no match. |
| DefaultLifecyclePluginAnalyzer->LifecyclePluginResolver | not_supported | A grep of DefaultLifecyclePluginAnalyzer.java for Resolver and ExecutionPlanItem found no match. |
| DefaultLifecycleMappingDelegate->ExecutionPlanItem | not_supported | The delegate works with MojoExecution lists and BuildPluginManager. It has no ExecutionPlanItem reference. |
| CompoundProjectExecutionListener->DefaultExecutionEvent | not_supported | The listener uses ProjectExecutionEvent from org.apache.maven.execution, not DefaultExecutionEvent. |
