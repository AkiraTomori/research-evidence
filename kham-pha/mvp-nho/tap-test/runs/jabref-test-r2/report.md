# Sơ đồ có kiểm chứng: `org.jabref.gui`

- 24 class; đề xuất 41 quan hệ; **giữ 36** (36 trực tiếp, 0 gián tiếp), bỏ 5 (không có bằng chứng).
- Quét trước xác nhận 34; quét kế thừa 0; agent xác nhận 2; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.17; sinh $0.04/20s, kiểm lần 1 $0.13/29s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  MainApplication -->|starts the GUI| JabRefGUI
  MainApplication -->|installs exception handler| FallbackExceptionHandler
  MainApplication -->|initializes global state| Globals
  JabRefGUI -->|creates main window| JabRefFrame
  JabRefGUI -->|uses global services| Globals
  JabRefFrame -->|manages library tabs| LibraryTab
  JabRefFrame -->|reads and updates state| StateManager
  JabRefFrame -->|shows dialogs| DialogService
  JabRefFrame -->|clipboard access| ClipBoardManager
  JabRefFrame -->|uses global services| Globals
  JabRefFrame -->|waits on pending saves| WaitForSaveFinishedDialog
  LibraryTab -->|updates state| StateManager
  LibraryTab -->|shows dialogs| DialogService
  LibraryTab -->|tracks panel mode| BasePanelMode
  LibraryTab -->|registers listener| UpdateTimestampListener
  LibraryTab -->|uses global services| Globals
  LibraryTab -->|copy and paste| ClipBoardManager
  JabRefDialogService -->|implements| DialogService
  JabRefDialogService -->|creates dialogs| FXDialog
  DefaultInjector -->|supplies instance| DialogService
  DefaultInjector -->|supplies instance| StateManager
  DefaultInjector -->|gets global instances| Globals
  EntryTypeView -->|binds view model| EntryTypeViewModel
  EntryTypeView -->|uses dialogs| DialogService
  EntryTypeViewModel -->|reads active database| StateManager
  ClipBoardManager -->|uses entry data format| DragAndDropDataFormats
  ClipBoardManager -->|uses entry types manager| Globals
  DragAndDropHelper -->|uses data formats| DragAndDropDataFormats
  OpenConsoleAction -->|gets active database| StateManager
  OpenConsoleAction -->|reports errors| DialogService
  SendAsEMailAction -->|gets selected entries| StateManager
  SendAsEMailAction -->|reports status| DialogService
  WaitForSaveFinishedDialog -->|shows dialog| DialogService
  Globals -->|provides executor| JabRefExecutorService
  Globals -->|holds state manager| StateManager
  Globals -->|holds clipboard manager| ClipBoardManager
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| MainApplication->JabRefGUI | supported | quét trước | src/main/java/org/jabref/gui/MainApplication.java:31 | ✅ | tên JabRefGUI xuất hiện trong code của MainApplication |
| MainApplication->FallbackExceptionHandler | supported | quét trước | src/main/java/org/jabref/gui/MainApplication.java:29 | ✅ | tên FallbackExceptionHandler xuất hiện trong code của MainApplication |
| MainApplication->Globals | supported | quét trước | src/main/java/org/jabref/gui/MainApplication.java:30<br>src/main/java/org/jabref/gui/MainApplication.java:37<br>src/main/java/org/jabref/gui/MainApplication.java:38 | ✅ | tên Globals xuất hiện trong code của MainApplication |
| JabRefGUI->JabRefFrame | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:40<br>src/main/java/org/jabref/gui/JabRefGUI.java:57<br>src/main/java/org/jabref/gui/JabRefGUI.java:117 | ✅ | tên JabRefFrame xuất hiện trong code của JabRefGUI |
| JabRefGUI->Globals | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:61<br>src/main/java/org/jabref/gui/JabRefGUI.java:63<br>src/main/java/org/jabref/gui/JabRefGUI.java:112 | ✅ | tên Globals xuất hiện trong code của JabRefGUI |
| JabRefFrame->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:269<br>src/main/java/org/jabref/gui/JabRefFrame.java:288<br>src/main/java/org/jabref/gui/JabRefFrame.java:473 | ✅ | tên LibraryTab xuất hiện trong code của JabRefFrame |
| JabRefFrame->StateManager | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:172 | ✅ | tên StateManager xuất hiện trong code của JabRefFrame |
| JabRefFrame->DialogService | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:175<br>src/main/java/org/jabref/gui/JabRefFrame.java:1341 | ✅ | tên DialogService xuất hiện trong code của JabRefFrame |
| JabRefFrame->ClipBoardManager | supported | agent lần 1 | src/main/java/org/jabref/gui/JabRefFrame.java:816<br>src/main/java/org/jabref/gui/Globals.java:94 | ✅ | The Edit menu passes Globals.getClipboardManager() to CopyMoreAction, CopyCitationAction and ExportToClipboardAction. The call is unconditional. |
| JabRefFrame->Globals | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:164<br>src/main/java/org/jabref/gui/JabRefFrame.java:189<br>src/main/java/org/jabref/gui/JabRefFrame.java:190 | ✅ | tên Globals xuất hiện trong code của JabRefFrame |
| JabRefFrame->WaitForSaveFinishedDialog | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:497 | ✅ | tên WaitForSaveFinishedDialog xuất hiện trong code của JabRefFrame |
| LibraryTab->StateManager | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:87<br>src/main/java/org/jabref/gui/LibraryTab.java:124<br>src/main/java/org/jabref/gui/LibraryTab.java:826 | ✅ | tên StateManager xuất hiện trong code của LibraryTab |
| LibraryTab->DialogService | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:85 | ✅ | tên DialogService xuất hiện trong code của LibraryTab |
| LibraryTab->BasePanelMode | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:98<br>src/main/java/org/jabref/gui/LibraryTab.java:395<br>src/main/java/org/jabref/gui/LibraryTab.java:399 | ✅ | tên BasePanelMode xuất hiện trong code của LibraryTab |
| LibraryTab->UpdateTimestampListener | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:154<br>src/main/java/org/jabref/gui/LibraryTab.java:274 | ✅ | tên UpdateTimestampListener xuất hiện trong code của LibraryTab |
| LibraryTab->Globals | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:119<br>src/main/java/org/jabref/gui/LibraryTab.java:293<br>src/main/java/org/jabref/gui/LibraryTab.java:506 | ✅ | tên Globals xuất hiện trong code của LibraryTab |
| LibraryTab->ClipBoardManager | supported | agent lần 1 | src/main/java/org/jabref/gui/LibraryTab.java:507<br>src/main/java/org/jabref/gui/Globals.java:94 | ✅ | LibraryTab calls Globals.getClipboardManager() and passes the result on. |
| JabRefDialogService->DialogService | supported | quét trước | src/main/java/org/jabref/gui/JabRefDialogService.java:68 | ✅ | tên DialogService xuất hiện trong code của JabRefDialogService |
| JabRefDialogService->FXDialog | supported | quét trước | src/main/java/org/jabref/gui/JabRefDialogService.java:83<br>src/main/java/org/jabref/gui/JabRefDialogService.java:84<br>src/main/java/org/jabref/gui/JabRefDialogService.java:92 | ✅ | tên FXDialog xuất hiện trong code của JabRefDialogService |
| DefaultInjector->DialogService | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:32 | ✅ | tên DialogService xuất hiện trong code của DefaultInjector |
| DefaultInjector->StateManager | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:42 | ✅ | tên StateManager xuất hiện trong code của DefaultInjector |
| DefaultInjector->Globals | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:35<br>src/main/java/org/jabref/gui/DefaultInjector.java:37<br>src/main/java/org/jabref/gui/DefaultInjector.java:39 | ✅ | tên Globals xuất hiện trong code của DefaultInjector |
| EntryTypeView->EntryTypeViewModel | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:70<br>src/main/java/org/jabref/gui/EntryTypeView.java:125 | ✅ | tên EntryTypeViewModel xuất hiện trong code của EntryTypeView |
| EntryTypeView->DialogService | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:66<br>src/main/java/org/jabref/gui/EntryTypeView.java:73 | ✅ | tên DialogService xuất hiện trong code của EntryTypeView |
| EntryTypeViewModel->StateManager | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:55<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:62 | ✅ | tên StateManager xuất hiện trong code của EntryTypeViewModel |
| ClipBoardManager->DragAndDropDataFormats | supported | quét trước | src/main/java/org/jabref/gui/ClipBoardManager.java:91<br>src/main/java/org/jabref/gui/ClipBoardManager.java:153 | ✅ | tên DragAndDropDataFormats xuất hiện trong code của ClipBoardManager |
| ClipBoardManager->Globals | supported | quét trước | src/main/java/org/jabref/gui/ClipBoardManager.java:151 | ✅ | tên Globals xuất hiện trong code của ClipBoardManager |
| DragAndDropHelper->DragAndDropDataFormats | supported | quét trước | src/main/java/org/jabref/gui/DragAndDropHelper.java:32<br>src/main/java/org/jabref/gui/DragAndDropHelper.java:35 | ✅ | tên DragAndDropDataFormats xuất hiện trong code của DragAndDropHelper |
| OpenConsoleAction->StateManager | supported | quét trước | src/main/java/org/jabref/gui/OpenConsoleAction.java:20<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:30<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:42 | ✅ | tên StateManager xuất hiện trong code của OpenConsoleAction |
| OpenConsoleAction->DialogService | supported | quét trước | src/main/java/org/jabref/gui/OpenConsoleAction.java:22<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:30<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:42 | ✅ | tên DialogService xuất hiện trong code của OpenConsoleAction |
| SendAsEMailAction->StateManager | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:45<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:47 | ✅ | tên StateManager xuất hiện trong code của SendAsEMailAction |
| SendAsEMailAction->DialogService | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:43<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:47 | ✅ | tên DialogService xuất hiện trong code của SendAsEMailAction |
| WaitForSaveFinishedDialog->DialogService | supported | quét trước | src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:14<br>src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:16 | ✅ | tên DialogService xuất hiện trong code của WaitForSaveFinishedDialog |
| Globals->JabRefExecutorService | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:114<br>src/main/java/org/jabref/gui/Globals.java:159 | ✅ | tên JabRefExecutorService xuất hiện trong code của Globals |
| Globals->StateManager | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:49 | ✅ | tên StateManager xuất hiện trong code của Globals |
| Globals->ClipBoardManager | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:76<br>src/main/java/org/jabref/gui/Globals.java:94<br>src/main/java/org/jabref/gui/Globals.java:96 | ✅ | tên ClipBoardManager xuất hiện trong code của Globals |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| JabRefGUI->StateManager | not_supported | The only matches for StateManager in JabRefGUI.java are Globals.* calls (BUILD_INFO, TASK_EXECUTOR, getThemeManager, getFileUpdateMonitor). It never references StateManager or Globals.stateManager. |
| JabRefGUI->JabRefExecutorService | not_supported | JabRefGUI only uses Globals.TASK_EXECUTOR. JabRefExecutorService is used in Globals.java:114 and 159, not in JabRefGUI. |
| FXDialog->Dialog | not_supported | FXDialog extends javafx Alert and imports javafx.scene.control.Dialog. It does not use the org.jabref.gui.Dialog interface. |
| EntryTypeViewModel->AbstractViewModel | not_supported | EntryTypeViewModel is declared as 'public class EntryTypeViewModel' with no extends clause, so it does not extend AbstractViewModel. |
| SendAsEMailAction->JabRefExecutorService | not_supported | SendAsEMailAction runs its task with Globals.TASK_EXECUTOR and never references JabRefExecutorService. |
