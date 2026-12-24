# Sơ đồ có kiểm chứng: `org.jabref.gui`

- 24 class; đề xuất 51 quan hệ; **giữ 51** (51 trực tiếp, 0 gián tiếp), bỏ 0 (không có bằng chứng).
- Quét trước xác nhận 51; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.09; sinh $0.09/26s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  MainApplication -->|creates the GUI on start| JabRefGUI
  MainApplication -->|starts and stops background tasks and th| Globals
  MainApplication -->|installs the exception handler| FallbackExceptionHandler
  JabRefGUI -->|creates and holds the main frame| JabRefFrame
  JabRefGUI -->|uses build info, task executor, theme ma| Globals
  JabRefGUI -->|accesses open library tabs| LibraryTab
  JabRefGUI -->|shows dialogs| DialogService
  JabRefFrame -->|manages library tabs| LibraryTab
  JabRefFrame -->|owns the dialog service| JabRefDialogService
  JabRefFrame -->|tracks application state| StateManager
  JabRefFrame -->|uses global services| Globals
  JabRefFrame -->|waits for saves on close| WaitForSaveFinishedDialog
  JabRefFrame -->|provides the open console action| OpenConsoleAction
  JabRefFrame -->|provides the send as email action| SendAsEMailAction
  LibraryTab -->|shows dialogs| DialogService
  LibraryTab -->|updates state| StateManager
  LibraryTab -->|uses global services| Globals
  LibraryTab -->|tracks the panel mode| BasePanelMode
  LibraryTab -->|updates entry timestamps| UpdateTimestampListener
  Globals -->|holds the global state manager| StateManager
  Globals -->|lazily creates the clipboard manager| ClipBoardManager
  Globals -->|runs and shuts down background threads| JabRefExecutorService
  DefaultInjector -->|supplies global singletons for injection| Globals
  DefaultInjector -->|gets the main frame's dialog service| JabRefGUI
  DefaultInjector -->|provides the dialog service| DialogService
  DefaultInjector -->|provides the state manager| StateManager
  DefaultInjector -->|provides the clipboard manager| ClipBoardManager
  JabRefDialogService -->|implements| DialogService
  JabRefDialogService -->|creates alert dialogs| FXDialog
  JabRefDialogService -->|shows background task progress| StateManager
  FXDialog -->|reads key bindings| Globals
  FallbackExceptionHandler -->|shows errors through the main frame| JabRefGUI
  ClipBoardManager -->|uses the entries data format| DragAndDropDataFormats
  ClipBoardManager -->|uses the entry types manager| Globals
  DragAndDropHelper -->|reads the group data format| DragAndDropDataFormats
  EntryTypeView -->|creates and binds the view model| EntryTypeViewModel
  EntryTypeView -->|adds entries to the tab| LibraryTab
  EntryTypeView -->|shows dialogs| DialogService
  EntryTypeView -->|injects state| StateManager
  EntryTypeView -->|reads custom entry types| Globals
  EntryTypeViewModel -->|adds the new entry| LibraryTab
  EntryTypeViewModel -->|reports errors| DialogService
  EntryTypeViewModel -->|reads the active database| StateManager
  EntryTypeViewModel -->|uses the file update monitor| Globals
  OpenConsoleAction -->|reads the active database| StateManager
  OpenConsoleAction -->|reports errors| DialogService
  SendAsEMailAction -->|shows status messages| DialogService
  SendAsEMailAction -->|reads the selected entries| StateManager
  SendAsEMailAction -->|uses the task executor and entry types| Globals
  WaitForSaveFinishedDialog -->|shows the progress dialog| DialogService
  WaitForSaveFinishedDialog -->|checks the saving state| LibraryTab
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| MainApplication->JabRefGUI | supported | quét trước | src/main/java/org/jabref/gui/MainApplication.java:31 | ✅ | tên JabRefGUI xuất hiện trong code của MainApplication |
| MainApplication->Globals | supported | quét trước | src/main/java/org/jabref/gui/MainApplication.java:30<br>src/main/java/org/jabref/gui/MainApplication.java:37<br>src/main/java/org/jabref/gui/MainApplication.java:38 | ✅ | tên Globals xuất hiện trong code của MainApplication |
| MainApplication->FallbackExceptionHandler | supported | quét trước | src/main/java/org/jabref/gui/MainApplication.java:29 | ✅ | tên FallbackExceptionHandler xuất hiện trong code của MainApplication |
| JabRefGUI->JabRefFrame | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:40<br>src/main/java/org/jabref/gui/JabRefGUI.java:57<br>src/main/java/org/jabref/gui/JabRefGUI.java:117 | ✅ | tên JabRefFrame xuất hiện trong code của JabRefGUI |
| JabRefGUI->Globals | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:61<br>src/main/java/org/jabref/gui/JabRefGUI.java:63<br>src/main/java/org/jabref/gui/JabRefGUI.java:112 | ✅ | tên Globals xuất hiện trong code của JabRefGUI |
| JabRefGUI->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:230 | ✅ | tên LibraryTab xuất hiện trong code của JabRefGUI |
| JabRefGUI->DialogService | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:68 | ✅ | tên DialogService xuất hiện trong code của JabRefGUI |
| JabRefFrame->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:269<br>src/main/java/org/jabref/gui/JabRefFrame.java:288<br>src/main/java/org/jabref/gui/JabRefFrame.java:473 | ✅ | tên LibraryTab xuất hiện trong code của JabRefFrame |
| JabRefFrame->JabRefDialogService | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:191 | ✅ | tên JabRefDialogService xuất hiện trong code của JabRefFrame |
| JabRefFrame->StateManager | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:172 | ✅ | tên StateManager xuất hiện trong code của JabRefFrame |
| JabRefFrame->Globals | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:164<br>src/main/java/org/jabref/gui/JabRefFrame.java:189<br>src/main/java/org/jabref/gui/JabRefFrame.java:190 | ✅ | tên Globals xuất hiện trong code của JabRefFrame |
| JabRefFrame->WaitForSaveFinishedDialog | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:497 | ✅ | tên WaitForSaveFinishedDialog xuất hiện trong code của JabRefFrame |
| JabRefFrame->OpenConsoleAction | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:947<br>src/main/java/org/jabref/gui/JabRefFrame.java:1131 | ✅ | tên OpenConsoleAction xuất hiện trong code của JabRefFrame |
| JabRefFrame->SendAsEMailAction | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:916 | ✅ | tên SendAsEMailAction xuất hiện trong code của JabRefFrame |
| LibraryTab->DialogService | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:85 | ✅ | tên DialogService xuất hiện trong code của LibraryTab |
| LibraryTab->StateManager | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:87<br>src/main/java/org/jabref/gui/LibraryTab.java:124<br>src/main/java/org/jabref/gui/LibraryTab.java:826 | ✅ | tên StateManager xuất hiện trong code của LibraryTab |
| LibraryTab->Globals | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:119<br>src/main/java/org/jabref/gui/LibraryTab.java:293<br>src/main/java/org/jabref/gui/LibraryTab.java:506 | ✅ | tên Globals xuất hiện trong code của LibraryTab |
| LibraryTab->BasePanelMode | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:98<br>src/main/java/org/jabref/gui/LibraryTab.java:395<br>src/main/java/org/jabref/gui/LibraryTab.java:399 | ✅ | tên BasePanelMode xuất hiện trong code của LibraryTab |
| LibraryTab->UpdateTimestampListener | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:154<br>src/main/java/org/jabref/gui/LibraryTab.java:274 | ✅ | tên UpdateTimestampListener xuất hiện trong code của LibraryTab |
| Globals->StateManager | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:49 | ✅ | tên StateManager xuất hiện trong code của Globals |
| Globals->ClipBoardManager | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:76<br>src/main/java/org/jabref/gui/Globals.java:94<br>src/main/java/org/jabref/gui/Globals.java:96 | ✅ | tên ClipBoardManager xuất hiện trong code của Globals |
| Globals->JabRefExecutorService | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:114<br>src/main/java/org/jabref/gui/Globals.java:159 | ✅ | tên JabRefExecutorService xuất hiện trong code của Globals |
| DefaultInjector->Globals | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:35<br>src/main/java/org/jabref/gui/DefaultInjector.java:37<br>src/main/java/org/jabref/gui/DefaultInjector.java:39 | ✅ | tên Globals xuất hiện trong code của DefaultInjector |
| DefaultInjector->JabRefGUI | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:33 | ✅ | tên JabRefGUI xuất hiện trong code của DefaultInjector |
| DefaultInjector->DialogService | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:32 | ✅ | tên DialogService xuất hiện trong code của DefaultInjector |
| DefaultInjector->StateManager | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:42 | ✅ | tên StateManager xuất hiện trong code của DefaultInjector |
| DefaultInjector->ClipBoardManager | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:50 | ✅ | tên ClipBoardManager xuất hiện trong code của DefaultInjector |
| JabRefDialogService->DialogService | supported | quét trước | src/main/java/org/jabref/gui/JabRefDialogService.java:68 | ✅ | tên DialogService xuất hiện trong code của JabRefDialogService |
| JabRefDialogService->FXDialog | supported | quét trước | src/main/java/org/jabref/gui/JabRefDialogService.java:83<br>src/main/java/org/jabref/gui/JabRefDialogService.java:84<br>src/main/java/org/jabref/gui/JabRefDialogService.java:92 | ✅ | tên FXDialog xuất hiện trong code của JabRefDialogService |
| JabRefDialogService->StateManager | supported | quét trước | src/main/java/org/jabref/gui/JabRefDialogService.java:320 | ✅ | tên StateManager xuất hiện trong code của JabRefDialogService |
| FXDialog->Globals | supported | quét trước | src/main/java/org/jabref/gui/FXDialog.java:61 | ✅ | tên Globals xuất hiện trong code của FXDialog |
| FallbackExceptionHandler->JabRefGUI | supported | quét trước | src/main/java/org/jabref/gui/FallbackExceptionHandler.java:24 | ✅ | tên JabRefGUI xuất hiện trong code của FallbackExceptionHandler |
| ClipBoardManager->DragAndDropDataFormats | supported | quét trước | src/main/java/org/jabref/gui/ClipBoardManager.java:91<br>src/main/java/org/jabref/gui/ClipBoardManager.java:153 | ✅ | tên DragAndDropDataFormats xuất hiện trong code của ClipBoardManager |
| ClipBoardManager->Globals | supported | quét trước | src/main/java/org/jabref/gui/ClipBoardManager.java:151 | ✅ | tên Globals xuất hiện trong code của ClipBoardManager |
| DragAndDropHelper->DragAndDropDataFormats | supported | quét trước | src/main/java/org/jabref/gui/DragAndDropHelper.java:32<br>src/main/java/org/jabref/gui/DragAndDropHelper.java:35 | ✅ | tên DragAndDropDataFormats xuất hiện trong code của DragAndDropHelper |
| EntryTypeView->EntryTypeViewModel | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:70<br>src/main/java/org/jabref/gui/EntryTypeView.java:125 | ✅ | tên EntryTypeViewModel xuất hiện trong code của EntryTypeView |
| EntryTypeView->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:65<br>src/main/java/org/jabref/gui/EntryTypeView.java:73 | ✅ | tên LibraryTab xuất hiện trong code của EntryTypeView |
| EntryTypeView->DialogService | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:66<br>src/main/java/org/jabref/gui/EntryTypeView.java:73 | ✅ | tên DialogService xuất hiện trong code của EntryTypeView |
| EntryTypeView->StateManager | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:51 | ✅ | tên StateManager xuất hiện trong code của EntryTypeView |
| EntryTypeView->Globals | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:177 | ✅ | tên Globals xuất hiện trong code của EntryTypeView |
| EntryTypeViewModel->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:52<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:60 | ✅ | tên LibraryTab xuất hiện trong code của EntryTypeViewModel |
| EntryTypeViewModel->DialogService | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:53<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:61 | ✅ | tên DialogService xuất hiện trong code của EntryTypeViewModel |
| EntryTypeViewModel->StateManager | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:55<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:62 | ✅ | tên StateManager xuất hiện trong code của EntryTypeViewModel |
| EntryTypeViewModel->Globals | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:176 | ✅ | tên Globals xuất hiện trong code của EntryTypeViewModel |
| OpenConsoleAction->StateManager | supported | quét trước | src/main/java/org/jabref/gui/OpenConsoleAction.java:20<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:30<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:42 | ✅ | tên StateManager xuất hiện trong code của OpenConsoleAction |
| OpenConsoleAction->DialogService | supported | quét trước | src/main/java/org/jabref/gui/OpenConsoleAction.java:22<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:30<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:42 | ✅ | tên DialogService xuất hiện trong code của OpenConsoleAction |
| SendAsEMailAction->DialogService | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:43<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:47 | ✅ | tên DialogService xuất hiện trong code của SendAsEMailAction |
| SendAsEMailAction->StateManager | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:45<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:47 | ✅ | tên StateManager xuất hiện trong code của SendAsEMailAction |
| SendAsEMailAction->Globals | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:64<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:82 | ✅ | tên Globals xuất hiện trong code của SendAsEMailAction |
| WaitForSaveFinishedDialog->DialogService | supported | quét trước | src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:14<br>src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:16 | ✅ | tên DialogService xuất hiện trong code của WaitForSaveFinishedDialog |
| WaitForSaveFinishedDialog->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:20<br>src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:21<br>src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:25 | ✅ | tên LibraryTab xuất hiện trong code của WaitForSaveFinishedDialog |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
