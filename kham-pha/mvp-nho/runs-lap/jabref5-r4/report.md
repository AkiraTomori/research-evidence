# Sơ đồ có kiểm chứng: `org.jabref.logic.integrity`

- 40 class; đề xuất 75 quan hệ; **giữ 75** (75 trực tiếp, 0 gián tiếp), bỏ 0 (không có bằng chứng).
- Quét trước xác nhận 75; quét kế thừa 0; agent xác nhận 0; bằng chứng agent dẫn không khớp tên đích: 0.
- Chi phí theo giá API $0.10; sinh $0.10/33s.

Ký hiệu: `-->` trực tiếp, `-.->` có điều kiện, `--o` gián tiếp (qua class cha/interface).

```mermaid
flowchart LR
  IntegrityCheck -->|creates and gets field checkers| FieldCheckers
  IntegrityCheck -->|runs on each entry| FieldChecker
  IntegrityCheck -->|runs entry-level checkers| EntryChecker
  IntegrityCheck -->|collects results| IntegrityMessage
  IntegrityCheck -->|database-level check| DoiDuplicationChecker
  IntegrityCheck -->|instantiates| CitationKeyChecker
  IntegrityCheck -->|instantiates| TypeChecker
  IntegrityCheck -->|instantiates| BibStringChecker
  IntegrityCheck -->|instantiates| HTMLCharacterChecker
  IntegrityCheck -->|instantiates| EntryLinkChecker
  IntegrityCheck -->|instantiates| CitationKeyDeviationChecker
  IntegrityCheck -->|instantiates| CitationKeyDuplicationChecker
  IntegrityCheck -->|instantiates| AmpersandChecker
  IntegrityCheck -->|instantiates| JournalInAbbreviationListChecker
  IntegrityCheck -->|instantiates for biblatex| UTF8Checker
  IntegrityCheck -->|instantiates for BibTeX| ASCIICharacterChecker
  IntegrityCheck -->|instantiates for BibTeX| NoBibtexFieldChecker
  IntegrityCheck -->|instantiates for BibTeX| BibTeXEntryTypeChecker
  FieldCheckers -->|creates per field/value checker pair| FieldChecker
  FieldCheckers -->|registers value checkers per field| ValueChecker
  FieldChecker -->|delegates value validation| ValueChecker
  FieldChecker -->|creates| IntegrityMessage
  FieldChecker -->|implements| EntryChecker
  FieldCheckers -->|instantiates| PersonNamesChecker
  FieldCheckers -->|instantiates| BooktitleChecker
  FieldCheckers -->|instantiates| BracketChecker
  FieldCheckers -->|instantiates| TitleChecker
  FieldCheckers -->|instantiates| DoiValidityChecker
  FieldCheckers -->|instantiates| EditionChecker
  FieldCheckers -->|instantiates| FileChecker
  FieldCheckers -->|instantiates| HowPublishedChecker
  FieldCheckers -->|instantiates| ISBNChecker
  FieldCheckers -->|instantiates| ISSNChecker
  FieldCheckers -->|instantiates| MonthChecker
  FieldCheckers -->|instantiates| NoteChecker
  FieldCheckers -->|instantiates| PagesChecker
  FieldCheckers -->|instantiates| UrlChecker
  FieldCheckers -->|instantiates| YearChecker
  FieldCheckers -->|instantiates| ValidCitationKeyChecker
  FieldCheckers -->|instantiates for biblatex| DateChecker
  DoiDuplicationChecker -->|implements| DatabaseChecker
  DoiDuplicationChecker -->|creates| IntegrityMessage
  ASCIICharacterChecker -->|implements| EntryChecker
  AbbreviationChecker -->|implements| EntryChecker
  AmpersandChecker -->|implements| EntryChecker
  BibStringChecker -->|implements| EntryChecker
  BibTeXEntryTypeChecker -->|implements| EntryChecker
  CitationKeyChecker -->|implements| EntryChecker
  CitationKeyDeviationChecker -->|implements| EntryChecker
  CitationKeyDuplicationChecker -->|implements| EntryChecker
  EntryLinkChecker -->|implements| EntryChecker
  HTMLCharacterChecker -->|implements| EntryChecker
  JournalInAbbreviationListChecker -->|implements| EntryChecker
  NoBibtexFieldChecker -->|implements| EntryChecker
  TypeChecker -->|implements| EntryChecker
  UTF8Checker -->|implements| EntryChecker
  EntryChecker -->|returns| IntegrityMessage
  DatabaseChecker -->|returns| IntegrityMessage
  BooktitleChecker -->|implements| ValueChecker
  BracketChecker -->|implements| ValueChecker
  DateChecker -->|implements| ValueChecker
  DoiValidityChecker -->|implements| ValueChecker
  EditionChecker -->|implements| ValueChecker
  FileChecker -->|implements| ValueChecker
  HowPublishedChecker -->|implements| ValueChecker
  ISBNChecker -->|implements| ValueChecker
  ISSNChecker -->|implements| ValueChecker
  MonthChecker -->|implements| ValueChecker
  NoteChecker -->|implements| ValueChecker
  PagesChecker -->|implements| ValueChecker
  PersonNamesChecker -->|implements| ValueChecker
  TitleChecker -->|implements| ValueChecker
  UrlChecker -->|implements| ValueChecker
  ValidCitationKeyChecker -->|implements| ValueChecker
  YearChecker -->|implements| ValueChecker
```

## Quan hệ trực tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|
| IntegrityCheck->FieldCheckers | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:18<br>src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:28 | ✅ | tên FieldCheckers xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->FieldChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:77 | ✅ | tên FieldChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:19<br>src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:81 | ✅ | tên EntryChecker xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:58<br>src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:59<br>src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:71 | ✅ | tên IntegrityMessage xuất hiện trong code của IntegrityCheck |
| IntegrityCheck->DoiDuplicationChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/IntegrityCheck.java:89 | ✅ | tên DoiDuplicationChecker xuất hiện trong code của IntegrityCheck |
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
| ASCIICharacterChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/ASCIICharacterChecker.java:13 | ✅ | tên EntryChecker xuất hiện trong code của ASCIICharacterChecker |
| AbbreviationChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/AbbreviationChecker.java:14 | ✅ | tên EntryChecker xuất hiện trong code của AbbreviationChecker |
| AmpersandChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/AmpersandChecker.java:18 | ✅ | tên EntryChecker xuất hiện trong code của AmpersandChecker |
| BibStringChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/BibStringChecker.java:18 | ✅ | tên EntryChecker xuất hiện trong code của BibStringChecker |
| BibTeXEntryTypeChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/BibTeXEntryTypeChecker.java:14 | ✅ | tên EntryChecker xuất hiện trong code của BibTeXEntryTypeChecker |
| CitationKeyChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/CitationKeyChecker.java:16 | ✅ | tên EntryChecker xuất hiện trong code của CitationKeyChecker |
| CitationKeyDeviationChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/CitationKeyDeviationChecker.java:15 | ✅ | tên EntryChecker xuất hiện trong code của CitationKeyDeviationChecker |
| CitationKeyDuplicationChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/CitationKeyDuplicationChecker.java:13 | ✅ | tên EntryChecker xuất hiện trong code của CitationKeyDuplicationChecker |
| EntryLinkChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/EntryLinkChecker.java:16 | ✅ | tên EntryChecker xuất hiện trong code của EntryLinkChecker |
| HTMLCharacterChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/HTMLCharacterChecker.java:17 | ✅ | tên EntryChecker xuất hiện trong code của HTMLCharacterChecker |
| JournalInAbbreviationListChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/JournalInAbbreviationListChecker.java:13 | ✅ | tên EntryChecker xuất hiện trong code của JournalInAbbreviationListChecker |
| NoBibtexFieldChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/NoBibtexFieldChecker.java:18 | ✅ | tên EntryChecker xuất hiện trong code của NoBibtexFieldChecker |
| TypeChecker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/TypeChecker.java:12 | ✅ | tên EntryChecker xuất hiện trong code của TypeChecker |
| UTF8Checker->EntryChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/UTF8Checker.java:16 | ✅ | tên EntryChecker xuất hiện trong code của UTF8Checker |
| EntryChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/EntryChecker.java:9 | ✅ | tên IntegrityMessage xuất hiện trong code của EntryChecker |
| DatabaseChecker->IntegrityMessage | supported | quét trước | src/main/java/org/jabref/logic/integrity/DatabaseChecker.java:9 | ✅ | tên IntegrityMessage xuất hiện trong code của DatabaseChecker |
| BooktitleChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/BooktitleChecker.java:9 | ✅ | tên ValueChecker xuất hiện trong code của BooktitleChecker |
| BracketChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/BracketChecker.java:8 | ✅ | tên ValueChecker xuất hiện trong code của BracketChecker |
| DateChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/DateChecker.java:9 | ✅ | tên ValueChecker xuất hiện trong code của DateChecker |
| DoiValidityChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/DoiValidityChecker.java:9 | ✅ | tên ValueChecker xuất hiện trong code của DoiValidityChecker |
| EditionChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/EditionChecker.java:12 | ✅ | tên ValueChecker xuất hiện trong code của EditionChecker |
| FileChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/FileChecker.java:16 | ✅ | tên ValueChecker xuất hiện trong code của FileChecker |
| HowPublishedChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/HowPublishedChecker.java:12 | ✅ | tên ValueChecker xuất hiện trong code của HowPublishedChecker |
| ISBNChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/ISBNChecker.java:9 | ✅ | tên ValueChecker xuất hiện trong code của ISBNChecker |
| ISSNChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/ISSNChecker.java:9 | ✅ | tên ValueChecker xuất hiện trong code của ISSNChecker |
| MonthChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/MonthChecker.java:12 | ✅ | tên ValueChecker xuất hiện trong code của MonthChecker |
| NoteChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/NoteChecker.java:12 | ✅ | tên ValueChecker xuất hiện trong code của NoteChecker |
| PagesChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/PagesChecker.java:12 | ✅ | tên ValueChecker xuất hiện trong code của PagesChecker |
| PersonNamesChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/PersonNamesChecker.java:13 | ✅ | tên ValueChecker xuất hiện trong code của PersonNamesChecker |
| TitleChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/TitleChecker.java:12 | ✅ | tên ValueChecker xuất hiện trong code của TitleChecker |
| UrlChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/UrlChecker.java:8 | ✅ | tên ValueChecker xuất hiện trong code của UrlChecker |
| ValidCitationKeyChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/ValidCitationKeyChecker.java:12 | ✅ | tên ValueChecker xuất hiện trong code của ValidCitationKeyChecker |
| YearChecker->ValueChecker | supported | quét trước | src/main/java/org/jabref/logic/integrity/YearChecker.java:10 | ✅ | tên ValueChecker xuất hiện trong code của YearChecker |

## Quan hệ gián tiếp

| Quan hệ | Kết luận | Bởi | Bằng chứng | Khớp | Lý do |
|---|---|---|---|---|---|

## Quan hệ bị bỏ

| Quan hệ | Kết luận | Lý do |
|---|---|---|
