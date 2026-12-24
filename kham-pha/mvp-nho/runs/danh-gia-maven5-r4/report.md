# Sơ đồ có kiểm chứng: `org.apache.maven.lifecycle.internal`

- 33 class; đề xuất 58 quan hệ; **giữ 41** (40 trực tiếp, 1 gián tiếp), bỏ 17 (không có bằng chứng).
- Quét trước xác nhận 40; quét kế thừa 0; agent xác nhận 1; bằng chứng agent dẫn không khớp tên đích: 1.
- Chi phí theo giá API $0.12; kiểm lần 1 $0.12/42s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp (qua class cha/interface).

```mermaid
flowchart LR
  LifecycleStarter -->|calculates project build list| BuildListCalculator
  LifecycleStarter -->|calculates task segments| LifecycleTaskSegmentCalculator
  LifecycleStarter -->|fires session events| ExecutionEventCatapult
  LifecycleStarter -->|creates reactor context| ReactorContext
  LifecycleStarter -->|tracks reactor build status| ReactorBuildStatus
  LifecycleStarter -->|indexes projects| ProjectIndex
  LifecycleStarter -->|iterates task segments| TaskSegment
  LifecycleStarter -->|uses build list| ProjectBuildList
  BuildListCalculator -->|produces| ProjectBuildList
  BuildListCalculator -->|creates segments| ProjectSegment
  BuildListCalculator -->|reads task segments| TaskSegment
  ProjectBuildList -->|contains| ProjectSegment
  ProjectSegment -->|holds task segment| TaskSegment
  ReactorContext -->|holds status| ReactorBuildStatus
  ReactorContext -->|holds index| ProjectIndex
  LifecycleModuleBuilder -->|executes plan mojos| MojoExecutor
  LifecycleModuleBuilder -->|fires project events| ExecutionEventCatapult
  LifecycleModuleBuilder -->|updates build status| ReactorContext
  LifecycleModuleBuilder -->|builds task segment| TaskSegment
  MojoExecutor -->|resolves dependencies| LifecycleDependencyResolver
  MojoExecutor -->|fires mojo events| ExecutionEventCatapult
  MojoExecutor -->|tracks dependency requirements| DependencyContext
  MojoExecutor -->|records phases| PhaseRecorder
  MojoExecutor -->|looks up projects| ProjectIndex
  DefaultLifecycleExecutionPlanCalculator -->|implements| LifecycleExecutionPlanCalculator
  DefaultLifecycleExecutionPlanCalculator -->|creates mojo descriptors| MojoDescriptorCreator
  DefaultLifecycleExecutionPlanCalculator -->|maps lifecycle to plan| DefaultLifecycleMappingDelegate
  DefaultLifecycleExecutionPlanCalculator -->|configures mojo executions| DefaultMojoExecutionConfigurator
  DefaultLifecycleExecutionPlanCalculator -->|resolves plugin versions| LifecyclePluginResolver
  DefaultLifecycleExecutionPlanCalculator -->|creates items| ExecutionPlanItem
  DefaultLifecycleTaskSegmentCalculator -->|implements| LifecycleTaskSegmentCalculator
  DefaultLifecycleTaskSegmentCalculator -->|parses goals| MojoDescriptorCreator
  DefaultLifecycleTaskSegmentCalculator -->|creates| TaskSegment
  DefaultLifecycleTaskSegmentCalculator -->|creates| GoalTask
  DefaultLifecycleTaskSegmentCalculator -->|creates| LifecycleTask
  DefaultLifecycleTaskSegmentCalculator -->|resolves plugin versions| LifecyclePluginResolver
  DefaultExecutionEventCatapult -->|implements| ExecutionEventCatapult
  DefaultExecutionEventCatapult -->|creates events| DefaultExecutionEvent
  DefaultProjectArtifactFactory -->|implements| ProjectArtifactFactory
  LifecycleDebugLogger -->|logs plan items| ExecutionPlanItem
  LifecycleDebugLogger --o|gián tiếp| TaskSegment
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| LifecycleStarter->BuildListCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:56 | ✅ | tên BuildListCalculator xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->LifecycleTaskSegmentCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:62 | ✅ | tên LifecycleTaskSegmentCalculator xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->ExecutionEventCatapult | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:47 | ✅ | tên ExecutionEventCatapult xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->ReactorContext | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:73<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:102 | ✅ | tên ReactorContext xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->ReactorBuildStatus | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:101 | ✅ | tên ReactorBuildStatus xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->ProjectIndex | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:94 | ✅ | tên ProjectIndex xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:84 | ✅ | tên TaskSegment xuất hiện trong code của LifecycleStarter |
| LifecycleStarter->ProjectBuildList | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleStarter.java:74 | ✅ | tên ProjectBuildList xuất hiện trong code của LifecycleStarter |
| BuildListCalculator->ProjectBuildList | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:38<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:64 | ✅ | tên ProjectBuildList xuất hiện trong code của BuildListCalculator |
| BuildListCalculator->ProjectSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:39<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:57 | ✅ | tên ProjectSegment xuất hiện trong code của BuildListCalculator |
| BuildListCalculator->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:38<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/BuildListCalculator.java:43 | ✅ | tên TaskSegment xuất hiện trong code của BuildListCalculator |
| ProjectBuildList->ProjectSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectBuildList.java:44<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectBuildList.java:45<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectBuildList.java:47 | ✅ | tên ProjectSegment xuất hiện trong code của ProjectBuildList |
| ProjectSegment->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectSegment.java:60<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectSegment.java:68<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ProjectSegment.java:85 | ✅ | tên TaskSegment xuất hiện trong code của ProjectSegment |
| ReactorContext->ReactorBuildStatus | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:38<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:44<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:51 | ✅ | tên ReactorBuildStatus xuất hiện trong code của ReactorContext |
| ReactorContext->ProjectIndex | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:34<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:42<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/ReactorContext.java:59 | ✅ | tên ProjectIndex xuất hiện trong code của ReactorContext |
| LifecycleModuleBuilder->MojoExecutor | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleModuleBuilder.java:52 | ✅ | tên MojoExecutor xuất hiện trong code của LifecycleModuleBuilder |
| LifecycleModuleBuilder->ExecutionEventCatapult | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleModuleBuilder.java:58 | ✅ | tên ExecutionEventCatapult xuất hiện trong code của LifecycleModuleBuilder |
| LifecycleModuleBuilder->ReactorContext | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleModuleBuilder.java:72<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleModuleBuilder.java:79 | ✅ | tên ReactorContext xuất hiện trong code của LifecycleModuleBuilder |
| LifecycleModuleBuilder->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleModuleBuilder.java:72<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleModuleBuilder.java:81 | ✅ | tên TaskSegment xuất hiện trong code của LifecycleModuleBuilder |
| MojoExecutor->LifecycleDependencyResolver | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:86<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:381 | ✅ | tên LifecycleDependencyResolver xuất hiện trong code của MojoExecutor |
| MojoExecutor->ExecutionEventCatapult | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:89 | ✅ | tên ExecutionEventCatapult xuất hiện trong code của MojoExecutor |
| MojoExecutor->DependencyContext | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:100<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:106<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:149 | ✅ | tên DependencyContext xuất hiện trong code của MojoExecutor |
| MojoExecutor->PhaseRecorder | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:151<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:172 | ✅ | tên PhaseRecorder xuất hiện trong code của MojoExecutor |
| MojoExecutor->ProjectIndex | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:146<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:170<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/MojoExecutor.java:181 | ✅ | tên ProjectIndex xuất hiện trong code của MojoExecutor |
| DefaultLifecycleExecutionPlanCalculator->LifecycleExecutionPlanCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:68<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:69 | ✅ | tên LifecycleExecutionPlanCalculator xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->MojoDescriptorCreator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:80<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:101<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:290 | ✅ | tên MojoDescriptorCreator xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->DefaultLifecycleMappingDelegate | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:85 | ✅ | tên DefaultLifecycleMappingDelegate xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->DefaultMojoExecutionConfigurator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:108 | ✅ | tên DefaultMojoExecutionConfigurator xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->LifecyclePluginResolver | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:83<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:102 | ✅ | tên LifecyclePluginResolver xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleExecutionPlanCalculator->ExecutionPlanItem | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleExecutionPlanCalculator.java:125 | ✅ | tên ExecutionPlanItem xuất hiện trong code của DefaultLifecycleExecutionPlanCalculator |
| DefaultLifecycleTaskSegmentCalculator->LifecycleTaskSegmentCalculator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:53<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:54 | ✅ | tên LifecycleTaskSegmentCalculator xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultLifecycleTaskSegmentCalculator->MojoDescriptorCreator | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:56 | ✅ | tên MojoDescriptorCreator xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultLifecycleTaskSegmentCalculator->TaskSegment | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:63<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:79<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:83 | ✅ | tên TaskSegment xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultLifecycleTaskSegmentCalculator->GoalTask | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:103 | ✅ | tên GoalTask xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultLifecycleTaskSegmentCalculator->LifecycleTask | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:112 | ✅ | tên LifecycleTask xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultLifecycleTaskSegmentCalculator->LifecyclePluginResolver | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultLifecycleTaskSegmentCalculator.java:59 | ✅ | tên LifecyclePluginResolver xuất hiện trong code của DefaultLifecycleTaskSegmentCalculator |
| DefaultExecutionEventCatapult->ExecutionEventCatapult | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultExecutionEventCatapult.java:34<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultExecutionEventCatapult.java:35 | ✅ | tên ExecutionEventCatapult xuất hiện trong code của DefaultExecutionEventCatapult |
| DefaultExecutionEventCatapult->DefaultExecutionEvent | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultExecutionEventCatapult.java:46 | ✅ | tên DefaultExecutionEvent xuất hiện trong code của DefaultExecutionEventCatapult |
| DefaultProjectArtifactFactory->ProjectArtifactFactory | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/DefaultProjectArtifactFactory.java:37 | ✅ | tên ProjectArtifactFactory xuất hiện trong code của DefaultProjectArtifactFactory |
| LifecycleDebugLogger->ExecutionPlanItem | supported | quét trước | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleDebugLogger.java:102 | ✅ | tên ExecutionPlanItem xuất hiện trong code của LifecycleDebugLogger |

## Quan hệ gián tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| LifecycleDebugLogger->TaskSegment | supported | agent lần 1 | maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleDebugLogger.java:78<br>maven-core/src/main/java/org/apache/maven/lifecycle/internal/LifecycleDebugLogger.java:79 | 📝 | It calls projectBuild.getTaskSegment().getTasks() and isAggregating(). The use is indirect and TaskSegment isn't named as a type. |

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| LifecycleStarter->LifecycleModuleBuilder | not_supported | LifecycleStarter doesn't reference LifecycleModuleBuilder. The builder classes (SingleThreadedBuilder, MultiThreadedBuilder) hold it. |
| LifecycleStarter->BuildThreadFactory | not_supported | Only MultiThreadedBuilder creates BuildThreadFactory. LifecycleStarter doesn't. |
| BuildListCalculator->ProjectIndex | not_supported | BuildListCalculator never references ProjectIndex. It builds ProjectSegment objects. |
| TaskSegment->GoalTask | not_supported | GoalTask appears only in a comment. The tasks are held as Object. |
| TaskSegment->LifecycleTask | not_supported | LifecycleTask appears only in a comment. The tasks are held as Object. |
| GoalTask->LifecycleTask | not_supported | GoalTask is a standalone class with no reference to LifecycleTask. |
| LifecycleModuleBuilder->LifecycleExecutionPlanCalculator | not_supported | No reference to LifecycleExecutionPlanCalculator was found in this file. |
| LifecycleModuleBuilder->ProjectSegment | not_supported | The file takes a TaskSegment and ReactorContext. It doesn't use ProjectSegment. |
| LifecycleModuleBuilder->ProjectArtifactFactory | not_supported | No reference to ProjectArtifactFactory. LifecycleDependencyResolver holds it. |
| MojoExecutor->ExecutionPlanItem | not_supported | MojoExecutor works with List<MojoExecution>. It has no ExecutionPlanItem reference. |
| MojoExecutor->LifecycleExecutionPlanCalculator | not_supported | No reference to LifecycleExecutionPlanCalculator was found. |
| MojoExecutor->ReactorContext | not_supported | MojoExecutor takes a ProjectIndex parameter. It has no ReactorContext reference. |
| LifecycleDependencyResolver->DependencyContext | not_supported | The grep found no DependencyContext reference in this file. MojoExecutor uses DependencyContext. |
| DefaultLifecycleExecutionPlanCalculator->DefaultLifecyclePluginAnalyzer | not_supported | No reference to DefaultLifecyclePluginAnalyzer or LifeCyclePluginAnalyzer was found in this file. |
| DefaultLifecycleMappingDelegate->ExecutionPlanItem | not_supported | No ExecutionPlanItem reference was found in this file. |
| LifecyclePluginResolver->DefaultLifecyclePluginAnalyzer | not_supported | LifecyclePluginResolver has no reference to the analyzer. |
| CompoundProjectExecutionListener->ProjectSegment | not_supported | No ProjectSegment reference was found in this file. |
