# Sơ đồ có kiểm chứng: `org.apache.maven.lifecycle.internal`

- 33 class; đề xuất 44 quan hệ; **giữ 41** (41 trực tiếp, 0 gián tiếp), bỏ 3 (không có bằng chứng).
- Quét trước xác nhận 40; quét kế thừa 0; agent xác nhận 1; bằng chứng agent dẫn không khớp tên đích: 1.
- Chi phí theo giá API $0.11; sinh $0.06/20s, kiểm lần 1 $0.05/13s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp (qua class cha/interface).

```mermaid
flowchart LR
  LifecycleStarter -->|fires session events| ExecutionEventCatapult
  LifecycleStarter -->|calculates project build list| BuildListCalculator
  LifecycleStarter -->|logs build plan| LifecycleDebugLogger
  LifecycleStarter -->|computes task segments| LifecycleTaskSegmentCalculator
  LifecycleStarter -->|creates| ReactorContext
  LifecycleStarter -->|creates| ProjectIndex
  LifecycleStarter -->|creates| ReactorBuildStatus
  LifecycleStarter -->|builds and passes on| ProjectBuildList
  BuildListCalculator -->|creates| ProjectBuildList
  BuildListCalculator -->|creates per project| ProjectSegment
  BuildListCalculator -->|iterates| TaskSegment
  ProjectBuildList -->|contains| ProjectSegment
  ProjectBuildList -->|groups by| TaskSegment
  ProjectSegment -->|belongs to| TaskSegment
  ReactorContext -->|holds| ProjectIndex
  ReactorContext -->|holds| ReactorBuildStatus
  DefaultLifecycleTaskSegmentCalculator -->|implements| LifecycleTaskSegmentCalculator
  DefaultLifecycleTaskSegmentCalculator -->|creates| TaskSegment
  DefaultLifecycleTaskSegmentCalculator -->|resolves goals| MojoDescriptorCreator
  DefaultLifecycleTaskSegmentCalculator -->|resolves plugin prefixes| LifecyclePluginResolver
  MojoDescriptorCreator -->|resolves plugin versions| LifecyclePluginResolver
  DefaultLifecycleExecutionPlanCalculator -->|implements| LifecycleExecutionPlanCalculator
  DefaultLifecycleExecutionPlanCalculator -->|creates mojo descriptors| MojoDescriptorCreator
  DefaultLifecycleExecutionPlanCalculator -->|resolves plugins| LifecyclePluginResolver
  DefaultLifecycleExecutionPlanCalculator -->|configures mojo executions| DefaultMojoExecutionConfigurator
  DefaultLifecycleExecutionPlanCalculator -->|maps lifecycle phases| DefaultLifecycleMappingDelegate
  DefaultLifecycleExecutionPlanCalculator -->|creates| ExecutionPlanItem
  LifecycleModuleBuilder -->|executes project mojos| MojoExecutor
  LifecycleModuleBuilder -->|fires project events| ExecutionEventCatapult
  LifecycleModuleBuilder -->|updates build status| ReactorContext
  MojoExecutor -->|resolves dependencies| LifecycleDependencyResolver
  MojoExecutor -->|fires mojo events| ExecutionEventCatapult
  MojoExecutor -->|tracks dependency needs| DependencyContext
  MojoExecutor -->|records phases| PhaseRecorder
  MojoExecutor -->|looks up projects| ProjectIndex
  LifecycleDependencyResolver -->|creates project artifacts| ProjectArtifactFactory
  DefaultProjectArtifactFactory -->|implements| ProjectArtifactFactory
  DefaultExecutionEventCatapult -->|implements| ExecutionEventCatapult
  DefaultExecutionEventCatapult -->|creates| DefaultExecutionEvent
  LifecycleDebugLogger -->|logs| ProjectSegment
  LifecycleDebugLogger -->|logs| TaskSegment
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| LifecycleStarter->ExecutionEventCatapult | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:47 | ✅ | tên ExecutionEventCatapult xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->BuildListCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:56 | ✅ | tên BuildListCalculator xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->LifecycleDebugLogger | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:59 | ✅ | tên LifecycleDebugLogger xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->LifecycleTaskSegmentCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:62 | ✅ | tên LifecycleTaskSegmentCalculator xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->ReactorContext | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:73<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:102 | ✅ | tên ReactorContext xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->ProjectIndex | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:94 | ✅ | tên ProjectIndex xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->ReactorBuildStatus | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:101 | ✅ | tên ReactorBuildStatus xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->ProjectBuildList | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:74 | ✅ | tên ProjectBuildList xuất hiện trong code của LifecycleStarter |
| BuildListCalculator->ProjectBuildList | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:38<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:64 | ✅ | tên ProjectBuildList xuất hiện trong code của BuildListCalculator |
| BuildListCalculator->ProjectSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:39<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:57 | ✅ | tên ProjectSegment xuất hiện trong code của BuildListCalculator |
| BuildListCalculator->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:38<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:43 | ✅ | tên TaskSegment xuất hiện trong code của BuildListCalculator |
| ProjectBuildList->ProjectSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectBuildList.java:44<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectBuildList.java:45<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectBuildList.java:47 | ✅ | tên ProjectSegment xuất hiện trong code của ProjectBuildList |
| ProjectBuildList->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectBuildList.java:57<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectBuildList.java:67 | ✅ | tên TaskSegment xuất hiện trong code của ProjectBuildList |
| ProjectSegment->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectSegment.java:60<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectSegment.java:68<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectSegment.java:85 | ✅ | tên TaskSegment xuất hiện trong code của ProjectSegment |
| ReactorContext->ProjectIndex | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:34<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:42<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:59 | ✅ | tên ProjectIndex xuất hiện trong code của ReactorContext |
| ReactorContext->ReactorBuildStatus | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:38<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:44<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:51 | ✅ | tên ReactorBuildStatus xuất hiện trong code của ReactorContext |
| DefaultLifecycleTaskSegmentCalculator->LifecycleTaskSegmentCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:53<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:54 | ✅ | tên LifecycleTaskSegmentCalculator xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultLifecycleTaskSegmentCalculator->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:63<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:79<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:83 | ✅ | tên TaskSegment xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultLifecycleTaskSegmentCalculator->MojoDescriptorCreator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:56 | ✅ | tên MojoDescriptorCreator xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultLifecycleTaskSegmentCalculator->LifecyclePluginResolver | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:59 | ✅ | tên LifecyclePluginResolver xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| MojoDescriptorCreator->LifecyclePluginResolver | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoDescriptorCreator.java:78<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoDescriptorCreator.java:86 | ✅ | tên LifecyclePluginResolver xuất hiện trong code của MojoDescriptorCreator |
| DefaultLifecycleExecutionPlanCalculator->LifecycleExecutionPlanCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:68<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:69 | ✅ | tên LifecycleExecutionPlanCalculator xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->MojoDescriptorCreator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:80<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:101<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:290 | ✅ | tên MojoDescriptorCreator xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->LifecyclePluginResolver | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:83<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:102 | ✅ | tên LifecyclePluginResolver xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->DefaultMojoExecutionConfigurator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:108 | ✅ | tên DefaultMojoExecutionConfigurator xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->DefaultLifecycleMappingDelegate | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:85 | ✅ | tên DefaultLifecycleMappingDelegate xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->ExecutionPlanItem | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:125 | ✅ | tên ExecutionPlanItem xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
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
| LifecycleDebugLogger->ProjectSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleDebugLogger.java:74<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleDebugLogger.java:75 | ✅ | tên ProjectSegment xuất hiện trong code của LifecycleDebugLogger |
| LifecycleDebugLogger->TaskSegment | supported | agent lần 1 | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleDebugLogger.java:78<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleDebugLogger.java:79 | 📝 | The logger calls projectBuild.getTaskSegment().getTasks() and .isAggregating(). It reaches TaskSegment through ProjectSegment. |

## Quan hệ gián tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| TaskSegment->LifecycleTask | not_supported | TaskSegment only mentions LifecycleTask in a comment. Its tasks are held as Object, so it has no code reference to LifecycleTask. |
| TaskSegment->GoalTask | not_supported | TaskSegment only mentions GoalTask in a comment. Its tasks are held as Object, so it has no code reference to GoalTask. |
| LifecycleModuleBuilder->ProjectSegment | not_supported | A grep of LifecycleModuleBuilder found no reference to ProjectSegment. It only takes TaskSegment parameters. |
