# Sơ đồ có kiểm chứng: `org.jabref.logic.integrity`

- 40 class; đề xuất 50 quan hệ; **giữ 50** (50 trực tiếp, 0 gián tiếp), bỏ 0 (không có bằng chứng).
- Quét trước xác nhận 50; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.07; sinh $0.07/31s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp (qua class cha/interface).

```mermaid
flowchart LR
  IntegrityCheck -->|builds field checkers| FieldCheckers
  IntegrityCheck -->|runs field checks| FieldChecker
  IntegrityCheck -->|runs entry checkers| EntryChecker
  IntegrityCheck -->|runs database check| DoiDuplicationChecker
  IntegrityCheck -->|collects messages| IntegrityMessage
  IntegrityCheck -->|creates| CitationKeyChecker
  IntegrityCheck -->|creates| TypeChecker
  IntegrityCheck -->|creates| BibStringChecker
  IntegrityCheck -->|creates| HTMLCharacterChecker
  IntegrityCheck -->|creates| EntryLinkChecker
  IntegrityCheck -->|creates| CitationKeyDeviationChecker
  IntegrityCheck -->|creates| CitationKeyDuplicationChecker
  IntegrityCheck -->|creates| AmpersandChecker
  IntegrityCheck -->|creates| JournalInAbbreviationListChecker
  IntegrityCheck -->|creates| UTF8Checker
  IntegrityCheck -->|creates| ASCIICharacterChecker
  IntegrityCheck -->|creates| NoBibtexFieldChecker
  IntegrityCheck -->|creates| BibTeXEntryTypeChecker
  FieldCheckers -->|wraps value checkers| FieldChecker
  FieldCheckers -->|registers per field| ValueChecker
  FieldCheckers -->|creates| PersonNamesChecker
  FieldCheckers -->|creates| BooktitleChecker
  FieldCheckers -->|creates| BracketChecker
  FieldCheckers -->|creates| TitleChecker
  FieldCheckers -->|creates| DoiValidityChecker
  FieldCheckers -->|creates| EditionChecker
  FieldCheckers -->|creates| FileChecker
  FieldCheckers -->|creates| HowPublishedChecker
  FieldCheckers -->|creates| ISBNChecker
  FieldCheckers -->|creates| ISSNChecker
  FieldCheckers -->|creates| MonthChecker
  FieldCheckers -->|creates| NoteChecker
  FieldCheckers -->|creates| PagesChecker
  FieldCheckers -->|creates| UrlChecker
  FieldCheckers -->|creates| YearChecker
  FieldCheckers -->|creates| ValidCitationKeyChecker
  FieldCheckers -->|creates| DateChecker
  FieldChecker -->|delegates to| ValueChecker
  FieldChecker -->|implements| EntryChecker
  FieldChecker -->|produces| IntegrityMessage
  EntryChecker -->|returns| IntegrityMessage
  DatabaseChecker -->|returns| IntegrityMessage
  DoiDuplicationChecker -->|implements| DatabaseChecker
  BibStringChecker -->|implements| EntryChecker
  ASCIICharacterChecker -->|implements| EntryChecker
  UTF8Checker -->|implements| EntryChecker
  CitationKeyChecker -->|implements| EntryChecker
  TypeChecker -->|implements| EntryChecker
  JournalInAbbreviationListChecker -->|implements| EntryChecker
  AbbreviationChecker -->|implements| EntryChecker
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| IntegrityCheck->FieldCheckers | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:18<br>src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:28 | ✅ | tên FieldCheckers xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->FieldChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:77 | ✅ | tên FieldChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:19<br>src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:81 | ✅ | tên EntryChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->DoiDuplicationChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:89 | ✅ | tên DoiDuplicationChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:58<br>src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:59<br>src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:71 | ✅ | tên IntegrityMessage xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->CitationKeyChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:34 | ✅ | tên CitationKeyChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->TypeChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:35 | ✅ | tên TypeChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->BibStringChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:36 | ✅ | tên BibStringChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->HTMLCharacterChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:37 | ✅ | tên HTMLCharacterChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->EntryLinkChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:38 | ✅ | tên EntryLinkChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->CitationKeyDeviationChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:39 | ✅ | tên CitationKeyDeviationChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->CitationKeyDuplicationChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:40 | ✅ | tên CitationKeyDuplicationChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->AmpersandChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:41 | ✅ | tên AmpersandChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->JournalInAbbreviationListChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:45<br>src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:50 | ✅ | tên JournalInAbbreviationListChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->UTF8Checker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:46 | ✅ | tên UTF8Checker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->ASCIICharacterChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:51 | ✅ | tên ASCIICharacterChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->NoBibtexFieldChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:52 | ✅ | tên NoBibtexFieldChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->BibTeXEntryTypeChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:53 | ✅ | tên BibTeXEntryTypeChecker xuất hiện trong code của IntegrityCheck |
| FieldCheckers->FieldChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:61<br>src/main/java/org/jabref/logic/integrity/FieldCheckers.java:65 | ✅ | tên FieldChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:20<br>src/main/java/org/jabref/logic/integrity/FieldCheckers.java:27<br>src/main/java/org/jabref/logic/integrity/FieldCheckers.java:28 | ✅ | tên ValueChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->PersonNamesChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:31 | ✅ | tên PersonNamesChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->BooktitleChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:33 | ✅ | tên BooktitleChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->BracketChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:34 | ✅ | tên BracketChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->TitleChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:35 | ✅ | tên TitleChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->DoiValidityChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:36 | ✅ | tên DoiValidityChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->EditionChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:37 | ✅ | tên EditionChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->FileChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:38 | ✅ | tên FileChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->HowPublishedChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:39 | ✅ | tên HowPublishedChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->ISBNChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:40 | ✅ | tên ISBNChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->ISSNChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:41 | ✅ | tên ISSNChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->MonthChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:42<br>src/main/java/org/jabref/logic/integrity/FieldCheckers.java:43 | ✅ | tên MonthChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->NoteChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:44 | ✅ | tên NoteChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->PagesChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:45 | ✅ | tên PagesChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->UrlChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:46 | ✅ | tên UrlChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->YearChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:47 | ✅ | tên YearChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->ValidCitationKeyChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:48<br>src/main/java/org/jabref/logic/integrity/FieldCheckers.java:49 | ✅ | tên ValidCitationKeyChecker xuất hiện trong code của FieldCheckers |
| FieldCheckers->DateChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldCheckers.java:52<br>src/main/java/org/jabref/logic/integrity/FieldCheckers.java:53<br>src/main/java/org/jabref/logic/integrity/FieldCheckers.java:54 | ✅ | tên DateChecker xuất hiện trong code của FieldCheckers |
| FieldChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldChecker.java:14<br>src/main/java/org/jabref/logic/integrity/FieldChecker.java:16 | ✅ | tên ValueChecker xuất hiện trong code của FieldChecker |
| FieldChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldChecker.java:12 | ✅ | tên EntryChecker xuất hiện trong code của FieldChecker |
| FieldChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldChecker.java:22<br>src/main/java/org/jabref/logic/integrity/FieldChecker.java:28 | ✅ | tên IntegrityMessage xuất hiện trong code của FieldChecker |
| EntryChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/EntryChecker.java:9 | ✅ | tên IntegrityMessage xuất hiện trong code của EntryChecker |
| DatabaseChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/DatabaseChecker.java:9 | ✅ | tên IntegrityMessage xuất hiện trong code của DatabaseChecker |
| DoiDuplicationChecker->DatabaseChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/DoiDuplicationChecker.java:18 | ✅ | tên DatabaseChecker xuất hiện trong code của DoiDuplicationChecker |
| BibStringChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/BibStringChecker.java:18 | ✅ | tên EntryChecker xuất hiện trong code của BibStringChecker |
| ASCIICharacterChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/ASCIICharacterChecker.java:13 | ✅ | tên EntryChecker xuất hiện trong code của ASCIICharacterChecker |
| UTF8Checker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/UTF8Checker.java:16 | ✅ | tên EntryChecker xuất hiện trong code của UTF8Checker |
| CitationKeyChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/CitationKeyChecker.java:16 | ✅ | tên EntryChecker xuất hiện trong code của CitationKeyChecker |
| TypeChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/TypeChecker.java:12 | ✅ | tên EntryChecker xuất hiện trong code của TypeChecker |
| JournalInAbbreviationListChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/JournalInAbbreviationListChecker.java:13 | ✅ | tên EntryChecker xuất hiện trong code của JournalInAbbreviationListChecker |
| AbbreviationChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/AbbreviationChecker.java:14 | ✅ | tên EntryChecker xuất hiện trong code của AbbreviationChecker |

## Quan hệ gián tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
