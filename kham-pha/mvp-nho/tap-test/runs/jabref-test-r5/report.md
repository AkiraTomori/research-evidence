# Sơ đồ có kiểm chứng: `org.jabref.gui`

- 24 class; đề xuất 57 quan hệ; **giữ 45** (42 trực tiếp, 3 gián tiếp), bỏ 12 (không có bằng chứng).
- Quét trước xác nhận 42; quét kế thừa 0; agent xác nhận 3; bằng chứng agent dẫn không khớp tên đích: 3.
- Chi phí theo giá API $0.22; sinh $0.06/25s, kiểm lần 1 $0.14/43s, kiểm lần 2 $0.03/12s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp hoặc cần xem (qua class cha/interface, hoặc bằng chứng không nhắc tên đích).

```mermaid
flowchart LR
  DefaultInjector -->|gets shared services from| Globals
  DefaultInjector -->|provides| DialogService
  DefaultInjector -->|gets dialog service from| JabRefGUI
  DefaultInjector -->|provides| StateManager
  DefaultInjector -->|provides| ClipBoardManager
  ClipBoardManager -->|uses clipboard data formats| DragAndDropDataFormats
  ClipBoardManager -->|reads preferences| Globals
  DragAndDropHelper -->|uses data formats| DragAndDropDataFormats
  JabRefDialogService -->|implements| DialogService
  JabRefDialogService -->|creates dialogs| FXDialog
  WaitForSaveFinishedDialog -->|shows dialogs| DialogService
  EntryTypeView -->|binds to| EntryTypeViewModel
  EntryTypeView -->|uses| DialogService
  EntryTypeView -->|uses| StateManager
  EntryTypeViewModel -->|uses| StateManager
  EntryTypeViewModel -->|adds entry to| LibraryTab
  JabRefFrame -->|manages tabs| LibraryTab
  JabRefFrame -->|tracks state| StateManager
  JabRefFrame -->|shows dialogs| DialogService
  JabRefFrame -->|uses| Globals
  JabRefFrame -->|waits for saves| WaitForSaveFinishedDialog
  JabRefFrame -->|offers action| SendAsEMailAction
  JabRefFrame -->|offers action| OpenConsoleAction
  LibraryTab -->|belongs to| JabRefFrame
  LibraryTab -->|updates| StateManager
  LibraryTab -->|shows dialogs| DialogService
  LibraryTab -->|tracks mode| BasePanelMode
  LibraryTab -->|uses| Globals
  LibraryTab -->|registers| UpdateTimestampListener
  JabRefGUI -->|creates main window| JabRefFrame
  JabRefGUI -->|uses| Globals
  JabRefGUI -->|opens libraries| LibraryTab
  MainApplication -->|starts| JabRefGUI
  MainApplication -->|initializes| Globals
  Globals -->|holds| StateManager
  Globals -->|holds| ClipBoardManager
  Globals -->|holds| JabRefExecutorService
  OpenConsoleAction -->|gets active database| StateManager
  OpenConsoleAction -->|reports errors| DialogService
  SendAsEMailAction -->|gets selection| StateManager
  SendAsEMailAction -->|reports status| DialogService
  SendAsEMailAction -->|uses| Globals
  FXDialog --o|gián tiếp| Dialog
  JabRefFrame --o|gián tiếp| ClipBoardManager
  LibraryTab --o|gián tiếp| ClipBoardManager
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| DefaultInjector->Globals | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:35<br>src/main/java/org/jabref/gui/DefaultInjector.java:37<br>src/main/java/org/jabref/gui/DefaultInjector.java:39 | ✅ | tên Globals xuất hiện trong code của DefaultInjector |
| DefaultInjector->DialogService | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:32 | ✅ | tên DialogService xuất hiện trong code của DefaultInjector |
| DefaultInjector->JabRefGUI | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:33 | ✅ | tên JabRefGUI xuất hiện trong code của DefaultInjector |
| DefaultInjector->StateManager | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:42 | ✅ | tên StateManager xuất hiện trong code của DefaultInjector |
| DefaultInjector->ClipBoardManager | supported | quét trước | src/main/java/org/jabref/gui/DefaultInjector.java:50 | ✅ | tên ClipBoardManager xuất hiện trong code của DefaultInjector |
| ClipBoardManager->DragAndDropDataFormats | supported | quét trước | src/main/java/org/jabref/gui/ClipBoardManager.java:91<br>src/main/java/org/jabref/gui/ClipBoardManager.java:153 | ✅ | tên DragAndDropDataFormats xuất hiện trong code của ClipBoardManager |
| ClipBoardManager->Globals | supported | quét trước | src/main/java/org/jabref/gui/ClipBoardManager.java:151 | ✅ | tên Globals xuất hiện trong code của ClipBoardManager |
| DragAndDropHelper->DragAndDropDataFormats | supported | quét trước | src/main/java/org/jabref/gui/DragAndDropHelper.java:32<br>src/main/java/org/jabref/gui/DragAndDropHelper.java:35 | ✅ | tên DragAndDropDataFormats xuất hiện trong code của DragAndDropHelper |
| JabRefDialogService->DialogService | supported | quét trước | src/main/java/org/jabref/gui/JabRefDialogService.java:68 | ✅ | tên DialogService xuất hiện trong code của JabRefDialogService |
| JabRefDialogService->FXDialog | supported | quét trước | src/main/java/org/jabref/gui/JabRefDialogService.java:83<br>src/main/java/org/jabref/gui/JabRefDialogService.java:84<br>src/main/java/org/jabref/gui/JabRefDialogService.java:92 | ✅ | tên FXDialog xuất hiện trong code của JabRefDialogService |
| WaitForSaveFinishedDialog->DialogService | supported | quét trước | src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:14<br>src/main/java/org/jabref/gui/WaitForSaveFinishedDialog.java:16 | ✅ | tên DialogService xuất hiện trong code của WaitForSaveFinishedDialog |
| EntryTypeView->EntryTypeViewModel | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:70<br>src/main/java/org/jabref/gui/EntryTypeView.java:125 | ✅ | tên EntryTypeViewModel xuất hiện trong code của EntryTypeView |
| EntryTypeView->DialogService | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:66<br>src/main/java/org/jabref/gui/EntryTypeView.java:73 | ✅ | tên DialogService xuất hiện trong code của EntryTypeView |
| EntryTypeView->StateManager | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeView.java:51 | ✅ | tên StateManager xuất hiện trong code của EntryTypeView |
| EntryTypeViewModel->StateManager | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:55<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:62 | ✅ | tên StateManager xuất hiện trong code của EntryTypeViewModel |
| EntryTypeViewModel->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/EntryTypeViewModel.java:52<br>src/main/java/org/jabref/gui/EntryTypeViewModel.java:60 | ✅ | tên LibraryTab xuất hiện trong code của EntryTypeViewModel |
| JabRefFrame->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:269<br>src/main/java/org/jabref/gui/JabRefFrame.java:288<br>src/main/java/org/jabref/gui/JabRefFrame.java:473 | ✅ | tên LibraryTab xuất hiện trong code của JabRefFrame |
| JabRefFrame->StateManager | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:172 | ✅ | tên StateManager xuất hiện trong code của JabRefFrame |
| JabRefFrame->DialogService | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:175<br>src/main/java/org/jabref/gui/JabRefFrame.java:1341 | ✅ | tên DialogService xuất hiện trong code của JabRefFrame |
| JabRefFrame->Globals | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:164<br>src/main/java/org/jabref/gui/JabRefFrame.java:189<br>src/main/java/org/jabref/gui/JabRefFrame.java:190 | ✅ | tên Globals xuất hiện trong code của JabRefFrame |
| JabRefFrame->WaitForSaveFinishedDialog | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:497 | ✅ | tên WaitForSaveFinishedDialog xuất hiện trong code của JabRefFrame |
| JabRefFrame->SendAsEMailAction | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:916 | ✅ | tên SendAsEMailAction xuất hiện trong code của JabRefFrame |
| JabRefFrame->OpenConsoleAction | supported | quét trước | src/main/java/org/jabref/gui/JabRefFrame.java:947<br>src/main/java/org/jabref/gui/JabRefFrame.java:1131 | ✅ | tên OpenConsoleAction xuất hiện trong code của JabRefFrame |
| LibraryTab->JabRefFrame | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:83<br>src/main/java/org/jabref/gui/LibraryTab.java:122<br>src/main/java/org/jabref/gui/LibraryTab.java:403 | ✅ | tên JabRefFrame xuất hiện trong code của LibraryTab |
| LibraryTab->StateManager | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:87<br>src/main/java/org/jabref/gui/LibraryTab.java:124<br>src/main/java/org/jabref/gui/LibraryTab.java:826 | ✅ | tên StateManager xuất hiện trong code của LibraryTab |
| LibraryTab->DialogService | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:85 | ✅ | tên DialogService xuất hiện trong code của LibraryTab |
| LibraryTab->BasePanelMode | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:98<br>src/main/java/org/jabref/gui/LibraryTab.java:395<br>src/main/java/org/jabref/gui/LibraryTab.java:399 | ✅ | tên BasePanelMode xuất hiện trong code của LibraryTab |
| LibraryTab->Globals | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:119<br>src/main/java/org/jabref/gui/LibraryTab.java:293<br>src/main/java/org/jabref/gui/LibraryTab.java:506 | ✅ | tên Globals xuất hiện trong code của LibraryTab |
| LibraryTab->UpdateTimestampListener | supported | quét trước | src/main/java/org/jabref/gui/LibraryTab.java:154<br>src/main/java/org/jabref/gui/LibraryTab.java:274 | ✅ | tên UpdateTimestampListener xuất hiện trong code của LibraryTab |
| JabRefGUI->JabRefFrame | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:40<br>src/main/java/org/jabref/gui/JabRefGUI.java:57<br>src/main/java/org/jabref/gui/JabRefGUI.java:117 | ✅ | tên JabRefFrame xuất hiện trong code của JabRefGUI |
| JabRefGUI->Globals | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:61<br>src/main/java/org/jabref/gui/JabRefGUI.java:63<br>src/main/java/org/jabref/gui/JabRefGUI.java:112 | ✅ | tên Globals xuất hiện trong code của JabRefGUI |
| JabRefGUI->LibraryTab | supported | quét trước | src/main/java/org/jabref/gui/JabRefGUI.java:230 | ✅ | tên LibraryTab xuất hiện trong code của JabRefGUI |
| MainApplication->JabRefGUI | supported | quét trước | src/main/java/org/jabref/gui/MainApplication.java:31 | ✅ | tên JabRefGUI xuất hiện trong code của MainApplication |
| MainApplication->Globals | supported | quét trước | src/main/java/org/jabref/gui/MainApplication.java:30<br>src/main/java/org/jabref/gui/MainApplication.java:37<br>src/main/java/org/jabref/gui/MainApplication.java:38 | ✅ | tên Globals xuất hiện trong code của MainApplication |
| Globals->StateManager | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:49 | ✅ | tên StateManager xuất hiện trong code của Globals |
| Globals->ClipBoardManager | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:76<br>src/main/java/org/jabref/gui/Globals.java:94<br>src/main/java/org/jabref/gui/Globals.java:96 | ✅ | tên ClipBoardManager xuất hiện trong code của Globals |
| Globals->JabRefExecutorService | supported | quét trước | src/main/java/org/jabref/gui/Globals.java:114<br>src/main/java/org/jabref/gui/Globals.java:159 | ✅ | tên JabRefExecutorService xuất hiện trong code của Globals |
| OpenConsoleAction->StateManager | supported | quét trước | src/main/java/org/jabref/gui/OpenConsoleAction.java:20<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:30<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:42 | ✅ | tên StateManager xuất hiện trong code của OpenConsoleAction |
| OpenConsoleAction->DialogService | supported | quét trước | src/main/java/org/jabref/gui/OpenConsoleAction.java:22<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:30<br>src/main/java/org/jabref/gui/OpenConsoleAction.java:42 | ✅ | tên DialogService xuất hiện trong code của OpenConsoleAction |
| SendAsEMailAction->StateManager | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:45<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:47 | ✅ | tên StateManager xuất hiện trong code của SendAsEMailAction |
| SendAsEMailAction->DialogService | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:43<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:47 | ✅ | tên DialogService xuất hiện trong code của SendAsEMailAction |
| SendAsEMailAction->Globals | supported | quét trước | src/main/java/org/jabref/gui/SendAsEMailAction.java:64<br>src/main/java/org/jabref/gui/SendAsEMailAction.java:82 | ✅ | tên Globals xuất hiện trong code của SendAsEMailAction |

## Quan hệ gián tiếp / cần xem

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| FXDialog->Dialog | supported | agent lần 1 | src/main/java/org/jabref/gui/FXDialog.java:25 | 📝 | FXDialog extends Alert, which is a javafx.scene.control.Dialog. It does not use the org.jabref.gui.Dialog file, only the JavaFX class. FXDialog.java:5 imports javafx.scene.control.Dialog. |
| JabRefFrame->ClipBoardManager | supported | agent lần 1 | src/main/java/org/jabref/gui/JabRefFrame.java:816 | 📝 | The copy menu actions receive Globals.getClipboardManager(). The dependency is indirect, through Globals. |
| LibraryTab->ClipBoardManager | supported | agent lần 1 | src/main/java/org/jabref/gui/LibraryTab.java:507 | 📝 | LibraryTab passes Globals.getClipboardManager() to a component it builds. The dependency is indirect, through Globals. |

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
| JabRefDialogService->Globals | not_supported | No reference to Globals in JabRefDialogService; it takes its window, pane and ThemeManager through the constructor. |
| EntryTypeViewModel->AbstractViewModel | not_supported | EntryTypeViewModel declares no superclass, so it does not extend AbstractViewModel. |
| EntryTypeViewModel->JabRefExecutorService | not_supported | No JabRefExecutorService reference in the file. |
| JabRefFrame->BasePanelMode | not_supported | Grep of JabRefFrame.java found no BasePanelMode reference. Only LibraryTab uses it. |
| LibraryTab->JabRefExecutorService | not_supported | LibraryTab uses Globals.TASK_EXECUTOR, not JabRefExecutorService. |
| UpdateTimestampListener->Globals | not_supported | It uses an injected PreferencesService and never references Globals. |
| JabRefGUI->JabRefDialogService | not_supported | JabRefGUI does not instantiate JabRefDialogService. It uses mainFrame.getDialogService(), and JabRefFrame creates the JabRefDialogService. That makes the dependency indirect. |
| JabRefGUI->FallbackExceptionHandler | not_supported | MainApplication installs the handler. JabRefGUI does not reference it. |
| MainApplication->DefaultInjector | not_supported | A repo-wide search for 'DefaultInjector' only matches DefaultInjector.java itself. MainApplication.java has no reference to DefaultInjector, Injector or PresenterFactory. I found no other code that registers DefaultInjector. |
| FallbackExceptionHandler->Globals | not_supported | No Globals reference in the file. |
| OpenConsoleAction->Globals | not_supported | It uses injected StateManager, PreferencesService and DialogService, and calls JabRefDesktop. It never references Globals. |
| SendAsEMailAction->JabRefExecutorService | not_supported | It uses Globals.TASK_EXECUTOR, not JabRefExecutorService. |
