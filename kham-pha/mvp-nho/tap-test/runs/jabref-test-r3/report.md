# Sơ đồ có kiểm chứng: `org.jabref.gui`

- 24 class; đề xuất 51 quan hệ; **giữ 39** (39 trực tiếp, 0 gián tiếp), bỏ 12 (không có bằng chứng).
- Quét trước xác nhận 39; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.14; sinh $0.04/22s, kiểm lần 1 $0.10/35s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  JabRefGUI -->|creates and shows main frame| JabRefFrame
  JabRefGUI -->|uses global services| Globals
  MainApplication -->|starts GUI| JabRefGUI
  JabRefFrame -->|manages library tabs| LibraryTab
  JabRefFrame -->|reads and updates state| StateManager
  JabRefFrame -->|shows dialogs| DialogService
  JabRefFrame -->|uses global services| Globals
  JabRefFrame -->|email action| SendAsEMailAction
  JabRefFrame -->|console action| OpenConsoleAction
  JabRefFrame -->|waits for save on close| WaitForSaveFinishedDialog
  LibraryTab -->|updates state| StateManager
  LibraryTab -->|shows dialogs| DialogService
  LibraryTab -->|tracks panel mode| BasePanelMode
  LibraryTab -->|uses global services| Globals
  LibraryTab -->|registers listener| UpdateTimestampListener
  LibraryTab -->|parent frame| JabRefFrame
  JabRefDialogService -->|implements| DialogService
  JabRefDialogService -->|creates dialogs| FXDialog
  WaitForSaveFinishedDialog -->|shows dialog| DialogService
  EntryTypeView -->|binds to view model| EntryTypeViewModel
  EntryTypeView -->|shows dialogs| DialogService
  EntryTypeView -->|gets state| StateManager
  EntryTypeViewModel -->|shows dialogs| DialogService
  EntryTypeViewModel -->|gets state| StateManager
  EntryTypeViewModel -->|adds new entry| LibraryTab
  DefaultInjector -->|injects| DialogService
  DefaultInjector -->|gets instances| Globals
  DefaultInjector -->|injects| StateManager
  DefaultInjector -->|injects| ClipBoardManager
  Globals -->|holds instance| StateManager
  Globals -->|holds instance| ClipBoardManager
  Globals -->|holds executor| JabRefExecutorService
  ClipBoardManager -->|uses entry data format| DragAndDropDataFormats
  ClipBoardManager -->|uses entry types manager| Globals
  DragAndDropHelper -->|reads dragged data| DragAndDropDataFormats
  SendAsEMailAction -->|reports status| DialogService
  SendAsEMailAction -->|gets selected entries| StateManager
  OpenConsoleAction -->|gets active database| StateManager
  OpenConsoleAction -->|reports errors| DialogService
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| JabRefGUI->JabRefFrame | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:40<br>src/main/java/org/jabref/gui/JabRefGUI.java:57<br>src/main/java/org/jabref/gui/JabRefGUI.java:117 | ✅ | tên JabRefFrame xuất hiện trong code của JabRefGUI |
| JabRefGUI->Globals | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:61<br>src/main/java/org/jabref/gui/JabRefGUI.java:63<br>src/main/java/org/jabref/gui/JabRefGUI.java:112 | ✅ | tên Globals xuất hiện trong code của JabRefGUI |
| MainApplication->JabRefGUI | supported | quét trước | src/main/java/org/jabref/gui/MainApplication.java:31 | ✅ | tên JabRefGUI xuất hiện trong code của MainApplication |
| JabRefFrame->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:269<br>src/main/java/org/jabref/gui/JabRefFrame.java:288<br>src/main/java/org/jabref/gui/JabRefFrame.java:473 | ✅ | tên LibraryTab xuất hiện trong code của JabRefFrame |
| JabRefFrame->StateManager | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:172 | ✅ | tên StateManager xuất hiện trong code của JabRefFrame |
| JabRefFrame->DialogService | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:175<br>src/main/java/org/jabref/gui/JabRefFrame.java:1341 | ✅ | tên DialogService xuất hiện trong code của JabRefFrame |
| JabRefFrame->Globals | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:164<br>src/main/java/org/jabref/gui/JabRefFrame.java:189<br>src/main/java/org/jabref/gui/JabRefFrame.java:190 | ✅ | tên Globals xuất hiện trong code của JabRefFrame |
| JabRefFrame->SendAsEMailAction | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:916 | ✅ | tên SendAsEMailAction xuất hiện trong code của JabRefFrame |
| JabRefFrame->OpenConsoleAction | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:947<br>src/main/java/org/jabref/gui/JabRefFrame.java:1131 | ✅ | tên OpenConsoleAction xuất hiện trong code của JabRefFrame |
| JabRefFrame->WaitForSaveFinishedDialog | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:497 | ✅ | tên WaitForSaveFinishedDialog xuất hiện trong code của JabRefFrame |
| LibraryTab->StateManager | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:87<br>src/main/java/org/jabref/gui/LibraryTab.java:124<br>src/main/java/org/jabref/gui/LibraryTab.java:826 | ✅ | tên StateManager xuất hiện trong code của LibraryTab |
| LibraryTab->DialogService | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:85 | ✅ | tên DialogService xuất hiện trong code của LibraryTab |
| LibraryTab->BasePanelMode | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:98<br>src/main/java/org/jabref/gui/LibraryTab.java:395<br>src/main/java/org/jabref/gui/LibraryTab.java:399 | ✅ | tên BasePanelMode xuất hiện trong code của LibraryTab |
| LibraryTab->Globals | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:119<br>src/main/java/org/jabref/gui/LibraryTab.java:293<br>src/main/java/org/jabref/gui/LibraryTab.java:506 | ✅ | tên Globals xuất hiện trong code của LibraryTab |
| LibraryTab->UpdateTimestampListener | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:154<br>src/main/java/org/jabref/gui/LibraryTab.java:274 | ✅ | tên UpdateTimestampListener xuất hiện trong code của LibraryTab |
| LibraryTab->JabRefFrame | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:83<br>src/main/java/org/jabref/gui/LibraryTab.java:122<br>src/main/java/org/jabref/gui/LibraryTab.java:403 | ✅ | tên JabRefFrame xuất hiện trong code của LibraryTab |
| JabRefDialogService->DialogService | supported | quét trước | src/main/java/org/jabref/gui/JabRefDialogService.java:68 | ✅ | tên DialogService xuất hiện trong code của JabRefDialogService |
| JabRefDialogService->FXDialog | supported | quét trước | src/main/java/org/jabref/gui/JabRefDialogService.java:83<br>src/main/java/org/jabref/gui/JabRefDialogService.java:84<br>src/main/java/org/jabref/gui/JabRefDialogService.java:92 | ✅ | tên FXDialog xuất hiện trong code của JabRefDialogService |
| WaitForSaveFinishedDialog->DialogService | supported | quét trước | src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:14<br>src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:16 | ✅ | tên DialogService xuất hiện trong code của WaitForSaveFinishedDialog |
| EntryTypeView->EntryTypeViewModel | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:70<br>src/main/java/org/jabref/gui/EntryTypeView.java:125 | ✅ | tên EntryTypeViewModel xuất hiện trong code của EntryTypeView |
| EntryTypeView->DialogService | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:66<br>src/main/java/org/jabref/gui/EntryTypeView.java:73 | ✅ | tên DialogService xuất hiện trong code của EntryTypeView |
| EntryTypeView->StateManager | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:51 | ✅ | tên StateManager xuất hiện trong code của EntryTypeView |
| EntryTypeViewModel->DialogService | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:53<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:61 | ✅ | tên DialogService xuất hiện trong code của EntryTypeViewModel |
| EntryTypeViewModel->StateManager | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:55<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:62 | ✅ | tên StateManager xuất hiện trong code của EntryTypeViewModel |
| EntryTypeViewModel->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:52<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:60 | ✅ | tên LibraryTab xuất hiện trong code của EntryTypeViewModel |
| DefaultInjector->DialogService | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:32 | ✅ | tên DialogService xuất hiện trong code của DefaultInjector |
| DefaultInjector->Globals | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:35<br>src/main/java/org/jabref/gui/DefaultInjector.java:37<br>src/main/java/org/jabref/gui/DefaultInjector.java:39 | ✅ | tên Globals xuất hiện trong code của DefaultInjector |
| DefaultInjector->StateManager | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:42 | ✅ | tên StateManager xuất hiện trong code của DefaultInjector |
| DefaultInjector->ClipBoardManager | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:50 | ✅ | tên ClipBoardManager xuất hiện trong code của DefaultInjector |
| Globals->StateManager | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:49 | ✅ | tên StateManager xuất hiện trong code của Globals |
| Globals->ClipBoardManager | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:76<br>src/main/java/org/jabref/gui/Globals.java:94<br>src/main/java/org/jabref/gui/Globals.java:96 | ✅ | tên ClipBoardManager xuất hiện trong code của Globals |
| Globals->JabRefExecutorService | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:114<br>src/main/java/org/jabref/gui/Globals.java:159 | ✅ | tên JabRefExecutorService xuất hiện trong code của Globals |
| ClipBoardManager->DragAndDropDataFormats | supported | quét trước | src/main/java/org/jabref/gui/ClipBoardManager.java:91<br>src/main/java/org/jabref/gui/ClipBoardManager.java:153 | ✅ | tên DragAndDropDataFormats xuất hiện trong code của ClipBoardManager |
| ClipBoardManager->Globals | supported | quét trước | src/main/java/org/jabref/gui/ClipBoardManager.java:151 | ✅ | tên Globals xuất hiện trong code của ClipBoardManager |
| DragAndDropHelper->DragAndDropDataFormats | supported | quét trước | src/main/java/org/jabref/gui/DragAndDropHelper.java:32<br>src/main/java/org/jabref/gui/DragAndDropHelper.java:35 | ✅ | tên DragAndDropDataFormats xuất hiện trong code của DragAndDropHelper |
| SendAsEMailAction->DialogService | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:43<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:47 | ✅ | tên DialogService xuất hiện trong code của SendAsEMailAction |
| SendAsEMailAction->StateManager | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:45<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:47 | ✅ | tên StateManager xuất hiện trong code của SendAsEMailAction |
| OpenConsoleAction->StateManager | supported | quét trước | src/main/java/org/jabref/gui/OpenConsoleAction.java:20<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:30<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:42 | ✅ | tên StateManager xuất hiện trong code của OpenConsoleAction |
| OpenConsoleAction->DialogService | supported | quét trước | src/main/java/org/jabref/gui/OpenConsoleAction.java:22<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:30<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:42 | ✅ | tên DialogService xuất hiện trong code của OpenConsoleAction |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| JabRefGUI->StateManager | not_supported | JabRefGUI.java has no reference to StateManager. It only gets a DialogService from the frame, at lines 62 and 68. |
| JabRefGUI->JabRefDialogService | not_supported | JabRefGUI only uses the DialogService interface through mainFrame.getDialogService(). JabRefFrame is what creates the JabRefDialogService. |
| JabRefGUI->FallbackExceptionHandler | not_supported | JabRefGUI.java never references FallbackExceptionHandler. The handler installs itself through its own static method, and I found no call to it in JabRefGUI. |
| JabRefFrame->EntryTypeView | not_supported | JabRefFrame.java has no reference to EntryTypeView. |
| LibraryTab->ClipBoardManager | not_supported | LibraryTab.java has no reference to ClipBoardManager. |
| JabRefDialogService->JabRefExecutorService | not_supported | JabRefDialogService uses DefaultTaskExecutor and BackgroundTask. It does not use JabRefExecutorService. |
| FXDialog->Dialog | not_supported | FXDialog extends javafx Alert, and Alert is a JavaFX Dialog. It does not depend on org.jabref.gui.Dialog. |
| WaitForSaveFinishedDialog->StateManager | not_supported | The class only holds a DialogService and has no StateManager reference. |
| EntryTypeViewModel->AbstractViewModel | not_supported | EntryTypeViewModel does not extend AbstractViewModel. The class declaration has no extends clause. |
| EntryTypeViewModel->JabRefExecutorService | not_supported | It uses an injected TaskExecutor, not JabRefExecutorService. |
| SendAsEMailAction->JabRefExecutorService | not_supported | It uses BackgroundTask.wrap and does not reference JabRefExecutorService. |
| FallbackExceptionHandler->JabRefExecutorService | not_supported | It uses DefaultTaskExecutor.runInJavaFXThread, not JabRefExecutorService. |
