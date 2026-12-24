# Sơ đồ có kiểm chứng: `org.jabref.gui`

- 24 class; đề xuất 50 quan hệ; **giữ 41** (40 trực tiếp, 1 gián tiếp), bỏ 9 (không có bằng chứng).
- Quét trước xác nhận 40; quét kế thừa 0; agent xác nhận 1; bằng chứng agent dẫn không khớp tên đích: 1.
- Chi phí theo giá API $0.20; sinh $0.04/22s, kiểm lần 1 $0.16/41s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  MainApplication -->|starts the GUI| JabRefGUI
  MainApplication -->|installs exception handler| FallbackExceptionHandler
  JabRefGUI -->|creates and shows main frame| JabRefFrame
  JabRefGUI -->|uses global state| Globals
  JabRefFrame -->|manages library tabs| LibraryTab
  JabRefFrame -->|tracks active database and tab| StateManager
  JabRefFrame -->|creates dialog service| JabRefDialogService
  JabRefFrame -->|uses global services| Globals
  JabRefFrame -->|offers console action| OpenConsoleAction
  JabRefFrame -->|offers email action| SendAsEMailAction
  LibraryTab -->|tracks panel mode| BasePanelMode
  LibraryTab -->|updates selection and state| StateManager
  LibraryTab -->|shows dialogs| DialogService
  LibraryTab -->|belongs to frame| JabRefFrame
  LibraryTab -->|updates entry timestamps| UpdateTimestampListener
  LibraryTab -->|uses global services| Globals
  JabRefDialogService -->|implements| DialogService
  JabRefDialogService -->|creates dialogs| FXDialog
  WaitForSaveFinishedDialog -->|shows wait dialog| DialogService
  WaitForSaveFinishedDialog -->|checks saving state| LibraryTab
  DefaultInjector -->|injects dialog service| DialogService
  DefaultInjector -->|gets main frame| JabRefGUI
  DefaultInjector -->|injects global instances| Globals
  DefaultInjector -->|injects state manager| StateManager
  EntryTypeView -->|binds to view model| EntryTypeViewModel
  EntryTypeView -->|uses dialogs| DialogService
  EntryTypeView -->|gets state| StateManager
  EntryTypeViewModel -->|shows dialogs| DialogService
  EntryTypeViewModel -->|gets active database| StateManager
  EntryTypeViewModel -->|adds new entry| LibraryTab
  ClipBoardManager -->|uses entries data format| DragAndDropDataFormats
  ClipBoardManager -->|uses entry types manager| Globals
  DragAndDropHelper -->|reads drag data| DragAndDropDataFormats
  OpenConsoleAction -->|gets current database| StateManager
  OpenConsoleAction -->|reports errors| DialogService
  SendAsEMailAction -->|gets selected entries| StateManager
  SendAsEMailAction -->|reports status| DialogService
  Globals -->|holds clipboard manager| ClipBoardManager
  Globals -->|holds state manager| StateManager
  Globals -->|holds executor service| JabRefExecutorService
  FallbackExceptionHandler --o|gián tiếp| DialogService
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| MainApplication->JabRefGUI | supported | quét trước | src/main/java/org/jabref/gui/MainApplication.java:31 | ✅ | tên JabRefGUI xuất hiện trong code của MainApplication |
| MainApplication->FallbackExceptionHandler | supported | quét trước | src/main/java/org/jabref/gui/MainApplication.java:29 | ✅ | tên FallbackExceptionHandler xuất hiện trong code của MainApplication |
| JabRefGUI->JabRefFrame | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:40<br>src/main/java/org/jabref/gui/JabRefGUI.java:57<br>src/main/java/org/jabref/gui/JabRefGUI.java:117 | ✅ | tên JabRefFrame xuất hiện trong code của JabRefGUI |
| JabRefGUI->Globals | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:61<br>src/main/java/org/jabref/gui/JabRefGUI.java:63<br>src/main/java/org/jabref/gui/JabRefGUI.java:112 | ✅ | tên Globals xuất hiện trong code của JabRefGUI |
| JabRefFrame->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:269<br>src/main/java/org/jabref/gui/JabRefFrame.java:288<br>src/main/java/org/jabref/gui/JabRefFrame.java:473 | ✅ | tên LibraryTab xuất hiện trong code của JabRefFrame |
| JabRefFrame->StateManager | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:172 | ✅ | tên StateManager xuất hiện trong code của JabRefFrame |
| JabRefFrame->JabRefDialogService | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:191 | ✅ | tên JabRefDialogService xuất hiện trong code của JabRefFrame |
| JabRefFrame->Globals | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:164<br>src/main/java/org/jabref/gui/JabRefFrame.java:189<br>src/main/java/org/jabref/gui/JabRefFrame.java:190 | ✅ | tên Globals xuất hiện trong code của JabRefFrame |
| JabRefFrame->OpenConsoleAction | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:947<br>src/main/java/org/jabref/gui/JabRefFrame.java:1131 | ✅ | tên OpenConsoleAction xuất hiện trong code của JabRefFrame |
| JabRefFrame->SendAsEMailAction | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:916 | ✅ | tên SendAsEMailAction xuất hiện trong code của JabRefFrame |
| LibraryTab->BasePanelMode | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:98<br>src/main/java/org/jabref/gui/LibraryTab.java:395<br>src/main/java/org/jabref/gui/LibraryTab.java:399 | ✅ | tên BasePanelMode xuất hiện trong code của LibraryTab |
| LibraryTab->StateManager | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:87<br>src/main/java/org/jabref/gui/LibraryTab.java:124<br>src/main/java/org/jabref/gui/LibraryTab.java:826 | ✅ | tên StateManager xuất hiện trong code của LibraryTab |
| LibraryTab->DialogService | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:85 | ✅ | tên DialogService xuất hiện trong code của LibraryTab |
| LibraryTab->JabRefFrame | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:83<br>src/main/java/org/jabref/gui/LibraryTab.java:122<br>src/main/java/org/jabref/gui/LibraryTab.java:403 | ✅ | tên JabRefFrame xuất hiện trong code của LibraryTab |
| LibraryTab->UpdateTimestampListener | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:154<br>src/main/java/org/jabref/gui/LibraryTab.java:274 | ✅ | tên UpdateTimestampListener xuất hiện trong code của LibraryTab |
| LibraryTab->Globals | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:119<br>src/main/java/org/jabref/gui/LibraryTab.java:293<br>src/main/java/org/jabref/gui/LibraryTab.java:506 | ✅ | tên Globals xuất hiện trong code của LibraryTab |
| JabRefDialogService->DialogService | supported | quét trước | src/main/java/org/jabref/gui/JabRefDialogService.java:68 | ✅ | tên DialogService xuất hiện trong code của JabRefDialogService |
| JabRefDialogService->FXDialog | supported | quét trước | src/main/java/org/jabref/gui/JabRefDialogService.java:83<br>src/main/java/org/jabref/gui/JabRefDialogService.java:84<br>src/main/java/org/jabref/gui/JabRefDialogService.java:92 | ✅ | tên FXDialog xuất hiện trong code của JabRefDialogService |
| WaitForSaveFinishedDialog->DialogService | supported | quét trước | src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:14<br>src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:16 | ✅ | tên DialogService xuất hiện trong code của WaitForSaveFinishedDialog |
| WaitForSaveFinishedDialog->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:20<br>src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:21<br>src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:25 | ✅ | tên LibraryTab xuất hiện trong code của WaitForSaveFinishedDialog |
| DefaultInjector->DialogService | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:32 | ✅ | tên DialogService xuất hiện trong code của DefaultInjector |
| DefaultInjector->JabRefGUI | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:33 | ✅ | tên JabRefGUI xuất hiện trong code của DefaultInjector |
| DefaultInjector->Globals | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:35<br>src/main/java/org/jabref/gui/DefaultInjector.java:37<br>src/main/java/org/jabref/gui/DefaultInjector.java:39 | ✅ | tên Globals xuất hiện trong code của DefaultInjector |
| DefaultInjector->StateManager | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:42 | ✅ | tên StateManager xuất hiện trong code của DefaultInjector |
| EntryTypeView->EntryTypeViewModel | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:70<br>src/main/java/org/jabref/gui/EntryTypeView.java:125 | ✅ | tên EntryTypeViewModel xuất hiện trong code của EntryTypeView |
| EntryTypeView->DialogService | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:66<br>src/main/java/org/jabref/gui/EntryTypeView.java:73 | ✅ | tên DialogService xuất hiện trong code của EntryTypeView |
| EntryTypeView->StateManager | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:51 | ✅ | tên StateManager xuất hiện trong code của EntryTypeView |
| EntryTypeViewModel->DialogService | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:53<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:61 | ✅ | tên DialogService xuất hiện trong code của EntryTypeViewModel |
| EntryTypeViewModel->StateManager | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:55<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:62 | ✅ | tên StateManager xuất hiện trong code của EntryTypeViewModel |
| EntryTypeViewModel->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:52<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:60 | ✅ | tên LibraryTab xuất hiện trong code của EntryTypeViewModel |
| ClipBoardManager->DragAndDropDataFormats | supported | quét trước | src/main/java/org/jabref/gui/ClipBoardManager.java:91<br>src/main/java/org/jabref/gui/ClipBoardManager.java:153 | ✅ | tên DragAndDropDataFormats xuất hiện trong code của ClipBoardManager |
| ClipBoardManager->Globals | supported | quét trước | src/main/java/org/jabref/gui/ClipBoardManager.java:151 | ✅ | tên Globals xuất hiện trong code của ClipBoardManager |
| DragAndDropHelper->DragAndDropDataFormats | supported | quét trước | src/main/java/org/jabref/gui/DragAndDropHelper.java:32<br>src/main/java/org/jabref/gui/DragAndDropHelper.java:35 | ✅ | tên DragAndDropDataFormats xuất hiện trong code của DragAndDropHelper |
| OpenConsoleAction->StateManager | supported | quét trước | src/main/java/org/jabref/gui/OpenConsoleAction.java:20<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:30<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:42 | ✅ | tên StateManager xuất hiện trong code của OpenConsoleAction |
| OpenConsoleAction->DialogService | supported | quét trước | src/main/java/org/jabref/gui/OpenConsoleAction.java:22<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:30<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:42 | ✅ | tên DialogService xuất hiện trong code của OpenConsoleAction |
| SendAsEMailAction->StateManager | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:45<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:47 | ✅ | tên StateManager xuất hiện trong code của SendAsEMailAction |
| SendAsEMailAction->DialogService | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:43<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:47 | ✅ | tên DialogService xuất hiện trong code của SendAsEMailAction |
| Globals->ClipBoardManager | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:76<br>src/main/java/org/jabref/gui/Globals.java:94<br>src/main/java/org/jabref/gui/Globals.java:96 | ✅ | tên ClipBoardManager xuất hiện trong code của Globals |
| Globals->StateManager | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:49 | ✅ | tên StateManager xuất hiện trong code của Globals |
| Globals->JabRefExecutorService | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:114<br>src/main/java/org/jabref/gui/Globals.java:159 | ✅ | tên JabRefExecutorService xuất hiện trong code của Globals |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| FallbackExceptionHandler->DialogService | supported | agent lần 1 | src/main/java/org/jabref/gui/FallbackExceptionHandler.java:23-27 | 📝 | On an uncaught exception it calls JabRefGUI.getMainFrame().getDialogService().showErrorDialogAndWait(...). It does not name the DialogService type directly. |

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| MainApplication->JabRefExecutorService | not_supported | MainApplication never references JabRefExecutorService. It only calls Globals.startBackgroundTasks() and Globals.shutdownThreadPools(), and Globals is what uses the executor service. The dependency is indirect. |
| JabRefGUI->StateManager | not_supported | JabRefGUI.java has no reference to StateManager in any case. A case-insensitive grep for 'stateManager' returned no matches. |
| JabRefGUI->WaitForSaveFinishedDialog | not_supported | JabRefGUI does not use WaitForSaveFinishedDialog. JabRefFrame creates it during quit. |
| JabRefFrame->EntryTypeView | not_supported | JabRefFrame.java has no reference to EntryTypeView. Only NewEntryAction (and ChangeEntryTypeAction, which imports it) uses it. |
| JabRefDialogService->JabRefFrame | not_supported | The dependency runs the other way. JabRefFrame constructs JabRefDialogService, which takes only a Window, a Pane and a ThemeManager. |
| FXDialog->Dialog | not_supported | FXDialog extends javafx Alert and imports javafx.scene.control.Dialog. It does not use the org.jabref.gui.Dialog interface. |
| EntryTypeViewModel->AbstractViewModel | not_supported | EntryTypeViewModel is declared without 'extends AbstractViewModel'. |
| EntryTypeViewModel->JabRefExecutorService | not_supported | It uses an injected TaskExecutor and never references JabRefExecutorService. |
| SendAsEMailAction->JabRefExecutorService | not_supported | It uses Globals.TASK_EXECUTOR, a TaskExecutor, and has no direct reference to JabRefExecutorService. |
