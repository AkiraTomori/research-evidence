# Sơ đồ có kiểm chứng: `org.jabref.logic.integrity`

- 40 class; đề xuất 55 quan hệ; **giữ 55** (55 trực tiếp, 0 gián tiếp), bỏ 0 (không có bằng chứng).
- Quét trước xác nhận 55; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.07; sinh $0.07/29s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp (qua class cha/interface).

```mermaid
flowchart LR
  IntegrityCheck -->|creates and uses field checkers| FieldCheckers
  IntegrityCheck -->|runs entry checkers| EntryChecker
  IntegrityCheck -->|runs database-level DOI check| DoiDuplicationChecker
  IntegrityCheck -->|collects messages| IntegrityMessage
  IntegrityCheck -->|instantiates| CitationKeyChecker
  IntegrityCheck -->|instantiates| TypeChecker
  IntegrityCheck -->|instantiates| BibStringChecker
  IntegrityCheck -->|instantiates| HTMLCharacterChecker
  IntegrityCheck -->|instantiates| EntryLinkChecker
  IntegrityCheck -->|instantiates| CitationKeyDeviationChecker
  IntegrityCheck -->|instantiates| CitationKeyDuplicationChecker
  IntegrityCheck -->|instantiates| AmpersandChecker
  IntegrityCheck -->|instantiates| JournalInAbbreviationListChecker
  IntegrityCheck -->|instantiates| UTF8Checker
  IntegrityCheck -->|instantiates| ASCIICharacterChecker
  IntegrityCheck -->|instantiates| NoBibtexFieldChecker
  IntegrityCheck -->|instantiates| BibTeXEntryTypeChecker
  FieldCheckers -->|creates per-field checkers| FieldChecker
  FieldCheckers -->|maps fields to value checkers| ValueChecker
  FieldChecker -->|delegates value check| ValueChecker
  FieldChecker -->|creates messages| IntegrityMessage
  FieldChecker -->|implements| EntryChecker
  FieldCheckers -->|registers| PersonNamesChecker
  FieldCheckers -->|registers| BooktitleChecker
  FieldCheckers -->|registers| BracketChecker
  FieldCheckers -->|registers| TitleChecker
  FieldCheckers -->|registers| DoiValidityChecker
  FieldCheckers -->|registers| EditionChecker
  FieldCheckers -->|registers| FileChecker
  FieldCheckers -->|registers| HowPublishedChecker
  FieldCheckers -->|registers| ISBNChecker
  FieldCheckers -->|registers| ISSNChecker
  FieldCheckers -->|registers| MonthChecker
  FieldCheckers -->|registers| NoteChecker
  FieldCheckers -->|registers| PagesChecker
  FieldCheckers -->|registers| UrlChecker
  FieldCheckers -->|registers| YearChecker
  FieldCheckers -->|registers| ValidCitationKeyChecker
  FieldCheckers -->|registers| DateChecker
  DoiDuplicationChecker -->|implements| DatabaseChecker
  DoiDuplicationChecker -->|creates messages| IntegrityMessage
  CitationKeyChecker -->|creates messages| IntegrityMessage
  TypeChecker -->|creates messages| IntegrityMessage
  BibStringChecker -->|creates messages| IntegrityMessage
  HTMLCharacterChecker -->|creates messages| IntegrityMessage
  EntryLinkChecker -->|creates messages| IntegrityMessage
  UTF8Checker -->|creates messages| IntegrityMessage
  ASCIICharacterChecker -->|creates messages| IntegrityMessage
  AmpersandChecker -->|creates messages| IntegrityMessage
  JournalInAbbreviationListChecker -->|creates messages| IntegrityMessage
  CitationKeyDuplicationChecker -->|creates messages| IntegrityMessage
  CitationKeyDeviationChecker -->|creates messages| IntegrityMessage
  NoBibtexFieldChecker -->|creates messages| IntegrityMessage
  BibTeXEntryTypeChecker -->|creates messages| IntegrityMessage
  AbbreviationChecker -->|creates messages| IntegrityMessage
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| IntegrityCheck->FieldCheckers | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:18<br>src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:28 | ✅ | tên FieldCheckers xuất hiện trong code của IntegrityCheck |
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
| FieldChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldChecker.java:14<br>src/main/java/org/jabref/logic/integrity/FieldChecker.java:16 | ✅ | tên ValueChecker xuất hiện trong code của FieldChecker |
| FieldChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldChecker.java:22<br>src/main/java/org/jabref/logic/integrity/FieldChecker.java:28 | ✅ | tên IntegrityMessage xuất hiện trong code của FieldChecker |
| FieldChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FieldChecker.java:12 | ✅ | tên EntryChecker xuất hiện trong code của FieldChecker |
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
| DoiDuplicationChecker->DatabaseChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/DoiDuplicationChecker.java:18 | ✅ | tên DatabaseChecker xuất hiện trong code của DoiDuplicationChecker |
| DoiDuplicationChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/DoiDuplicationChecker.java:21<br>src/main/java/org/jabref/logic/integrity/DoiDuplicationChecker.java:32 | ✅ | tên IntegrityMessage xuất hiện trong code của DoiDuplicationChecker |
| CitationKeyChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/CitationKeyChecker.java:19<br>src/main/java/org/jabref/logic/integrity/CitationKeyChecker.java:29 | ✅ | tên IntegrityMessage xuất hiện trong code của CitationKeyChecker |
| TypeChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/TypeChecker.java:15<br>src/main/java/org/jabref/logic/integrity/TypeChecker.java:22 | ✅ | tên IntegrityMessage xuất hiện trong code của TypeChecker |
| BibStringChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/BibStringChecker.java:24<br>src/main/java/org/jabref/logic/integrity/BibStringChecker.java:25<br>src/main/java/org/jabref/logic/integrity/BibStringChecker.java:38 | ✅ | tên IntegrityMessage xuất hiện trong code của BibStringChecker |
| HTMLCharacterChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/HTMLCharacterChecker.java:22<br>src/main/java/org/jabref/logic/integrity/HTMLCharacterChecker.java:23<br>src/main/java/org/jabref/logic/integrity/HTMLCharacterChecker.java:33 | ✅ | tên IntegrityMessage xuất hiện trong code của HTMLCharacterChecker |
| EntryLinkChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/EntryLinkChecker.java:25<br>src/main/java/org/jabref/logic/integrity/EntryLinkChecker.java:26<br>src/main/java/org/jabref/logic/integrity/EntryLinkChecker.java:31 | ✅ | tên IntegrityMessage xuất hiện trong code của EntryLinkChecker |
| UTF8Checker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/UTF8Checker.java:39<br>src/main/java/org/jabref/logic/integrity/UTF8Checker.java:40<br>src/main/java/org/jabref/logic/integrity/UTF8Checker.java:44 | ✅ | tên IntegrityMessage xuất hiện trong code của UTF8Checker |
| ASCIICharacterChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/ASCIICharacterChecker.java:19<br>src/main/java/org/jabref/logic/integrity/ASCIICharacterChecker.java:20<br>src/main/java/org/jabref/logic/integrity/ASCIICharacterChecker.java:24 | ✅ | tên IntegrityMessage xuất hiện trong code của ASCIICharacterChecker |
| AmpersandChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/AmpersandChecker.java:23<br>src/main/java/org/jabref/logic/integrity/AmpersandChecker.java:24<br>src/main/java/org/jabref/logic/integrity/AmpersandChecker.java:35 | ✅ | tên IntegrityMessage xuất hiện trong code của AmpersandChecker |
| JournalInAbbreviationListChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/JournalInAbbreviationListChecker.java:24<br>src/main/java/org/jabref/logic/integrity/JournalInAbbreviationListChecker.java:32 | ✅ | tên IntegrityMessage xuất hiện trong code của JournalInAbbreviationListChecker |
| CitationKeyDuplicationChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/CitationKeyDuplicationChecker.java:22<br>src/main/java/org/jabref/logic/integrity/CitationKeyDuplicationChecker.java:31 | ✅ | tên IntegrityMessage xuất hiện trong code của CitationKeyDuplicationChecker |
| CitationKeyDeviationChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/CitationKeyDeviationChecker.java:26<br>src/main/java/org/jabref/logic/integrity/CitationKeyDeviationChecker.java:38 | ✅ | tên IntegrityMessage xuất hiện trong code của CitationKeyDeviationChecker |
| NoBibtexFieldChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/NoBibtexFieldChecker.java:35<br>src/main/java/org/jabref/logic/integrity/NoBibtexFieldChecker.java:39 | ✅ | tên IntegrityMessage xuất hiện trong code của NoBibtexFieldChecker |
| BibTeXEntryTypeChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/BibTeXEntryTypeChecker.java:20<br>src/main/java/org/jabref/logic/integrity/BibTeXEntryTypeChecker.java:23 | ✅ | tên IntegrityMessage xuất hiện trong code của BibTeXEntryTypeChecker |
| AbbreviationChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/AbbreviationChecker.java:24<br>src/main/java/org/jabref/logic/integrity/AbbreviationChecker.java:25<br>src/main/java/org/jabref/logic/integrity/AbbreviationChecker.java:29 | ✅ | tên IntegrityMessage xuất hiện trong code của AbbreviationChecker |

## Quan hệ gián tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
