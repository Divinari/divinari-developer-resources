// SPDX-License-Identifier: Apache-2.0
// GENERATED FILE — DO NOT EDIT MANUALLY.
// Run `python codegen/generate_models.py` to regenerate from schemas/*.schema.json.

const String kDivinariSchemaVersion = '1.0.0';

/// Divinari Public Curriculum Unit Metadata
class CurriculumUnit {
  final String schemaVersion;
  final String unitId;
  final String languageCode;
  final String cefrLevel;
  final String actflLevel;
  final String title;
  final List<String> canDoStatements;
  final List<String> conceptKeys;
  final String license;
  final String originType;
  final String sourceCitation;
  final List<String> contributors;

  const CurriculumUnit({
    required this.schemaVersion,
    required this.unitId,
    required this.languageCode,
    required this.cefrLevel,
    required this.actflLevel,
    required this.title,
    required this.canDoStatements,
    required this.conceptKeys,
    required this.license,
    required this.originType,
    required this.sourceCitation,
    required this.contributors,
  });

  factory CurriculumUnit.fromJson(Map<String, dynamic> json) {
    return CurriculumUnit(
      schemaVersion: json['schema_version'] as String,
      unitId: json['unit_id'] as String,
      languageCode: json['language_code'] as String,
      cefrLevel: json['cefr_level'] as String,
      actflLevel: json['actfl_level'] as String,
      title: json['title'] as String,
      canDoStatements: (json['can_do_statements'] as List<dynamic>).cast<String>(),
      conceptKeys: (json['concept_keys'] as List<dynamic>).cast<String>(),
      license: json['license'] as String,
      originType: json['origin_type'] as String,
      sourceCitation: json['source_citation'] as String,
      contributors: (json['contributors'] as List<dynamic>).cast<String>(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'schema_version': schemaVersion,
      'unit_id': unitId,
      'language_code': languageCode,
      'cefr_level': cefrLevel,
      'actfl_level': actflLevel,
      'title': title,
      'can_do_statements': canDoStatements,
      'concept_keys': conceptKeys,
      'license': license,
      'origin_type': originType,
      'source_citation': sourceCitation,
      'contributors': contributors,
    };
  }
}

/// Divinari Public Example Sentence Dataset
class ExampleSentenceSentencesItemTokensItem {
  final String surface;
  final int charStart;
  final int charEnd;
  final String? senseKey;

  const ExampleSentenceSentencesItemTokensItem({
    required this.surface,
    required this.charStart,
    required this.charEnd,
    this.senseKey,
  });

  factory ExampleSentenceSentencesItemTokensItem.fromJson(Map<String, dynamic> json) {
    return ExampleSentenceSentencesItemTokensItem(
      surface: json['surface'] as String,
      charStart: (json['char_start'] as num).toInt(),
      charEnd: (json['char_end'] as num).toInt(),
      senseKey: json['sense_key'] as String?,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'surface': surface,
      'char_start': charStart,
      'char_end': charEnd,
      if (senseKey != null) 'sense_key': senseKey,
    };
  }
}

class ExampleSentenceSentencesItem {
  final String sentenceId;
  final String? conceptKey;
  final String sentenceText;
  final String translationText;
  final String? register;
  final List<ExampleSentenceSentencesItemTokensItem> tokens;
  final String verificationStatus;

  const ExampleSentenceSentencesItem({
    required this.sentenceId,
    this.conceptKey,
    required this.sentenceText,
    required this.translationText,
    this.register,
    required this.tokens,
    required this.verificationStatus,
  });

  factory ExampleSentenceSentencesItem.fromJson(Map<String, dynamic> json) {
    return ExampleSentenceSentencesItem(
      sentenceId: json['sentence_id'] as String,
      conceptKey: json['concept_key'] as String?,
      sentenceText: json['sentence_text'] as String,
      translationText: json['translation_text'] as String,
      register: json['register'] as String?,
      tokens: (json['tokens'] as List<dynamic>).map((e) => ExampleSentenceSentencesItemTokensItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
      verificationStatus: json['verification_status'] as String,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'sentence_id': sentenceId,
      if (conceptKey != null) 'concept_key': conceptKey,
      'sentence_text': sentenceText,
      'translation_text': translationText,
      if (register != null) 'register': register,
      'tokens': tokens.map((e) => e.toJson()).toList(),
      'verification_status': verificationStatus,
    };
  }
}

class ExampleSentence {
  final String schemaVersion;
  final String languageCode;
  final String translationLanguageCode;
  final String license;
  final String originType;
  final String sourceCitation;
  final List<String> contributors;
  final List<ExampleSentenceSentencesItem> sentences;

  const ExampleSentence({
    required this.schemaVersion,
    required this.languageCode,
    required this.translationLanguageCode,
    required this.license,
    required this.originType,
    required this.sourceCitation,
    required this.contributors,
    required this.sentences,
  });

  factory ExampleSentence.fromJson(Map<String, dynamic> json) {
    return ExampleSentence(
      schemaVersion: json['schema_version'] as String,
      languageCode: json['language_code'] as String,
      translationLanguageCode: json['translation_language_code'] as String,
      license: json['license'] as String,
      originType: json['origin_type'] as String,
      sourceCitation: json['source_citation'] as String,
      contributors: (json['contributors'] as List<dynamic>).cast<String>(),
      sentences: (json['sentences'] as List<dynamic>).map((e) => ExampleSentenceSentencesItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'schema_version': schemaVersion,
      'language_code': languageCode,
      'translation_language_code': translationLanguageCode,
      'license': license,
      'origin_type': originType,
      'source_citation': sourceCitation,
      'contributors': contributors,
      'sentences': sentences.map((e) => e.toJson()).toList(),
    };
  }
}

/// Divinari Public Heritage Contribution
class HeritageContributionGlossaryTermsItem {
  final String term;
  final String meaning;

  const HeritageContributionGlossaryTermsItem({
    required this.term,
    required this.meaning,
  });

  factory HeritageContributionGlossaryTermsItem.fromJson(Map<String, dynamic> json) {
    return HeritageContributionGlossaryTermsItem(
      term: json['term'] as String,
      meaning: json['meaning'] as String,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'term': term,
      'meaning': meaning,
    };
  }
}

class HeritageContributionMediaItem {
  final String creator;
  final String license;
  final String sourceUrl;

  const HeritageContributionMediaItem({
    required this.creator,
    required this.license,
    required this.sourceUrl,
  });

  factory HeritageContributionMediaItem.fromJson(Map<String, dynamic> json) {
    return HeritageContributionMediaItem(
      creator: json['creator'] as String,
      license: json['license'] as String,
      sourceUrl: json['source_url'] as String,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'creator': creator,
      'license': license,
      'source_url': sourceUrl,
    };
  }
}

class HeritageContribution {
  final String schemaVersion;
  final String contributionId;
  final String languageCode;
  final String region;
  final String title;
  final String culturalSummary;
  final List<HeritageContributionGlossaryTermsItem> glossaryTerms;
  final List<HeritageContributionMediaItem>? media;
  final bool careEthicsConfirmed;
  final String license;
  final String originType;
  final String sourceCitation;
  final List<String> contributors;

  const HeritageContribution({
    required this.schemaVersion,
    required this.contributionId,
    required this.languageCode,
    required this.region,
    required this.title,
    required this.culturalSummary,
    required this.glossaryTerms,
    this.media,
    required this.careEthicsConfirmed,
    required this.license,
    required this.originType,
    required this.sourceCitation,
    required this.contributors,
  });

  factory HeritageContribution.fromJson(Map<String, dynamic> json) {
    return HeritageContribution(
      schemaVersion: json['schema_version'] as String,
      contributionId: json['contribution_id'] as String,
      languageCode: json['language_code'] as String,
      region: json['region'] as String,
      title: json['title'] as String,
      culturalSummary: json['cultural_summary'] as String,
      glossaryTerms: (json['glossary_terms'] as List<dynamic>).map((e) => HeritageContributionGlossaryTermsItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
      media: json['media'] == null ? null : (json['media'] as List<dynamic>).map((e) => HeritageContributionMediaItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
      careEthicsConfirmed: json['care_ethics_confirmed'] as bool,
      license: json['license'] as String,
      originType: json['origin_type'] as String,
      sourceCitation: json['source_citation'] as String,
      contributors: (json['contributors'] as List<dynamic>).cast<String>(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'schema_version': schemaVersion,
      'contribution_id': contributionId,
      'language_code': languageCode,
      'region': region,
      'title': title,
      'cultural_summary': culturalSummary,
      'glossary_terms': glossaryTerms.map((e) => e.toJson()).toList(),
      if (media != null) 'media': media?.map((e) => e.toJson()).toList(),
      'care_ethics_confirmed': careEthicsConfirmed,
      'license': license,
      'origin_type': originType,
      'source_citation': sourceCitation,
      'contributors': contributors,
    };
  }
}

/// Divinari Public Language Metadata
class LanguageMetadataAttributionItem {
  final String name;
  final String? handle;
  final String role;

  const LanguageMetadataAttributionItem({
    required this.name,
    this.handle,
    required this.role,
  });

  factory LanguageMetadataAttributionItem.fromJson(Map<String, dynamic> json) {
    return LanguageMetadataAttributionItem(
      name: json['name'] as String,
      handle: json['handle'] as String?,
      role: json['role'] as String,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'name': name,
      if (handle != null) 'handle': handle,
      'role': role,
    };
  }
}

class LanguageMetadata {
  final String schemaVersion;
  final String languageCode;
  final String iso6393;
  final String? iso6391;
  final String englishName;
  final String autonym;
  final String? regionNotes;
  final List<String> scriptNames;
  final String writingDirection;
  final String status;
  final int verifiedEntryCount;
  final String license;
  final String originType;
  final String sourceCitation;
  final List<LanguageMetadataAttributionItem> attribution;

  const LanguageMetadata({
    required this.schemaVersion,
    required this.languageCode,
    required this.iso6393,
    this.iso6391,
    required this.englishName,
    required this.autonym,
    this.regionNotes,
    required this.scriptNames,
    required this.writingDirection,
    required this.status,
    required this.verifiedEntryCount,
    required this.license,
    required this.originType,
    required this.sourceCitation,
    required this.attribution,
  });

  factory LanguageMetadata.fromJson(Map<String, dynamic> json) {
    return LanguageMetadata(
      schemaVersion: json['schema_version'] as String,
      languageCode: json['language_code'] as String,
      iso6393: json['iso_639_3'] as String,
      iso6391: json['iso_639_1'] as String?,
      englishName: json['english_name'] as String,
      autonym: json['autonym'] as String,
      regionNotes: json['region_notes'] as String?,
      scriptNames: (json['script_names'] as List<dynamic>).cast<String>(),
      writingDirection: json['writing_direction'] as String,
      status: json['status'] as String,
      verifiedEntryCount: (json['verified_entry_count'] as num).toInt(),
      license: json['license'] as String,
      originType: json['origin_type'] as String,
      sourceCitation: json['source_citation'] as String,
      attribution: (json['attribution'] as List<dynamic>).map((e) => LanguageMetadataAttributionItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'schema_version': schemaVersion,
      'language_code': languageCode,
      'iso_639_3': iso6393,
      if (iso6391 != null) 'iso_639_1': iso6391,
      'english_name': englishName,
      'autonym': autonym,
      if (regionNotes != null) 'region_notes': regionNotes,
      'script_names': scriptNames,
      'writing_direction': writingDirection,
      'status': status,
      'verified_entry_count': verifiedEntryCount,
      'license': license,
      'origin_type': originType,
      'source_citation': sourceCitation,
      'attribution': attribution.map((e) => e.toJson()).toList(),
    };
  }
}

/// Divinari Public Lexicon Dataset
class LexiconEntryEntriesItemPronunciation {
  final String syllabic;
  final String ipa;

  const LexiconEntryEntriesItemPronunciation({
    required this.syllabic,
    required this.ipa,
  });

  factory LexiconEntryEntriesItemPronunciation.fromJson(Map<String, dynamic> json) {
    return LexiconEntryEntriesItemPronunciation(
      syllabic: json['syllabic'] as String,
      ipa: json['ipa'] as String,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'syllabic': syllabic,
      'ipa': ipa,
    };
  }
}

class LexiconEntryEntriesItemFormsItem {
  final String surface;
  final String grammaticalRole;

  const LexiconEntryEntriesItemFormsItem({
    required this.surface,
    required this.grammaticalRole,
  });

  factory LexiconEntryEntriesItemFormsItem.fromJson(Map<String, dynamic> json) {
    return LexiconEntryEntriesItemFormsItem(
      surface: json['surface'] as String,
      grammaticalRole: json['grammatical_role'] as String,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'surface': surface,
      'grammatical_role': grammaticalRole,
    };
  }
}

class LexiconEntryEntriesItemExamplesItemTokensItem {
  final String surface;
  final int charStart;
  final int charEnd;
  final String? lemma;

  const LexiconEntryEntriesItemExamplesItemTokensItem({
    required this.surface,
    required this.charStart,
    required this.charEnd,
    this.lemma,
  });

  factory LexiconEntryEntriesItemExamplesItemTokensItem.fromJson(Map<String, dynamic> json) {
    return LexiconEntryEntriesItemExamplesItemTokensItem(
      surface: json['surface'] as String,
      charStart: (json['char_start'] as num).toInt(),
      charEnd: (json['char_end'] as num).toInt(),
      lemma: json['lemma'] as String?,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'surface': surface,
      'char_start': charStart,
      'char_end': charEnd,
      if (lemma != null) 'lemma': lemma,
    };
  }
}

class LexiconEntryEntriesItemExamplesItem {
  final String sentenceText;
  final String translation;
  final List<LexiconEntryEntriesItemExamplesItemTokensItem>? tokens;

  const LexiconEntryEntriesItemExamplesItem({
    required this.sentenceText,
    required this.translation,
    this.tokens,
  });

  factory LexiconEntryEntriesItemExamplesItem.fromJson(Map<String, dynamic> json) {
    return LexiconEntryEntriesItemExamplesItem(
      sentenceText: json['sentence_text'] as String,
      translation: json['translation'] as String,
      tokens: json['tokens'] == null ? null : (json['tokens'] as List<dynamic>).map((e) => LexiconEntryEntriesItemExamplesItemTokensItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'sentence_text': sentenceText,
      'translation': translation,
      if (tokens != null) 'tokens': tokens?.map((e) => e.toJson()).toList(),
    };
  }
}

class LexiconEntryEntriesItem {
  final String conceptKey;
  final String senseKey;
  final String term;
  final String normalizedTerm;
  final String partOfSpeech;
  final String gloss;
  final String definition;
  final String register;
  final LexiconEntryEntriesItemPronunciation? pronunciation;
  final List<LexiconEntryEntriesItemFormsItem>? forms;
  final List<LexiconEntryEntriesItemExamplesItem>? examples;
  final String? usageNote;
  final List<String>? tags;
  final String verificationStatus;

  const LexiconEntryEntriesItem({
    required this.conceptKey,
    required this.senseKey,
    required this.term,
    required this.normalizedTerm,
    required this.partOfSpeech,
    required this.gloss,
    required this.definition,
    required this.register,
    this.pronunciation,
    this.forms,
    this.examples,
    this.usageNote,
    this.tags,
    required this.verificationStatus,
  });

  factory LexiconEntryEntriesItem.fromJson(Map<String, dynamic> json) {
    return LexiconEntryEntriesItem(
      conceptKey: json['concept_key'] as String,
      senseKey: json['sense_key'] as String,
      term: json['term'] as String,
      normalizedTerm: json['normalized_term'] as String,
      partOfSpeech: json['part_of_speech'] as String,
      gloss: json['gloss'] as String,
      definition: json['definition'] as String,
      register: json['register'] as String,
      pronunciation: json['pronunciation'] == null ? null : LexiconEntryEntriesItemPronunciation.fromJson(Map<String, dynamic>.from(json['pronunciation'] as Map)),
      forms: json['forms'] == null ? null : (json['forms'] as List<dynamic>).map((e) => LexiconEntryEntriesItemFormsItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
      examples: json['examples'] == null ? null : (json['examples'] as List<dynamic>).map((e) => LexiconEntryEntriesItemExamplesItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
      usageNote: json['usage_note'] as String?,
      tags: json['tags'] == null ? null : (json['tags'] as List<dynamic>).cast<String>(),
      verificationStatus: json['verification_status'] as String,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'concept_key': conceptKey,
      'sense_key': senseKey,
      'term': term,
      'normalized_term': normalizedTerm,
      'part_of_speech': partOfSpeech,
      'gloss': gloss,
      'definition': definition,
      'register': register,
      if (pronunciation != null) 'pronunciation': pronunciation?.toJson(),
      if (forms != null) 'forms': forms?.map((e) => e.toJson()).toList(),
      if (examples != null) 'examples': examples?.map((e) => e.toJson()).toList(),
      if (usageNote != null) 'usage_note': usageNote,
      if (tags != null) 'tags': tags,
      'verification_status': verificationStatus,
    };
  }
}

class LexiconEntry {
  final String schemaVersion;
  final String languageCode;
  final String translationLanguageCode;
  final String license;
  final String originType;
  final String sourceCitation;
  final List<String> contributors;
  final List<LexiconEntryEntriesItem> entries;

  const LexiconEntry({
    required this.schemaVersion,
    required this.languageCode,
    required this.translationLanguageCode,
    required this.license,
    required this.originType,
    required this.sourceCitation,
    required this.contributors,
    required this.entries,
  });

  factory LexiconEntry.fromJson(Map<String, dynamic> json) {
    return LexiconEntry(
      schemaVersion: json['schema_version'] as String,
      languageCode: json['language_code'] as String,
      translationLanguageCode: json['translation_language_code'] as String,
      license: json['license'] as String,
      originType: json['origin_type'] as String,
      sourceCitation: json['source_citation'] as String,
      contributors: (json['contributors'] as List<dynamic>).cast<String>(),
      entries: (json['entries'] as List<dynamic>).map((e) => LexiconEntryEntriesItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'schema_version': schemaVersion,
      'language_code': languageCode,
      'translation_language_code': translationLanguageCode,
      'license': license,
      'origin_type': originType,
      'source_citation': sourceCitation,
      'contributors': contributors,
      'entries': entries.map((e) => e.toJson()).toList(),
    };
  }
}

/// Divinari Public-Domain Scripture Bundle
class ScriptureBundleLicenseInfo {
  final String license;
  final String verifiedEdition;
  final String publisher;
  final String digitalSource;
  final String? jurisdictionNotes;

  const ScriptureBundleLicenseInfo({
    required this.license,
    required this.verifiedEdition,
    required this.publisher,
    required this.digitalSource,
    this.jurisdictionNotes,
  });

  factory ScriptureBundleLicenseInfo.fromJson(Map<String, dynamic> json) {
    return ScriptureBundleLicenseInfo(
      license: json['license'] as String,
      verifiedEdition: json['verified_edition'] as String,
      publisher: json['publisher'] as String,
      digitalSource: json['digital_source'] as String,
      jurisdictionNotes: json['jurisdiction_notes'] as String?,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'license': license,
      'verified_edition': verifiedEdition,
      'publisher': publisher,
      'digital_source': digitalSource,
      if (jurisdictionNotes != null) 'jurisdiction_notes': jurisdictionNotes,
    };
  }
}

class ScriptureBundleBooksItemChaptersItemVersesItem {
  final int verseNumber;
  final String text;

  const ScriptureBundleBooksItemChaptersItemVersesItem({
    required this.verseNumber,
    required this.text,
  });

  factory ScriptureBundleBooksItemChaptersItemVersesItem.fromJson(Map<String, dynamic> json) {
    return ScriptureBundleBooksItemChaptersItemVersesItem(
      verseNumber: (json['verse_number'] as num).toInt(),
      text: json['text'] as String,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'verse_number': verseNumber,
      'text': text,
    };
  }
}

class ScriptureBundleBooksItemChaptersItem {
  final int chapterNumber;
  final List<ScriptureBundleBooksItemChaptersItemVersesItem> verses;

  const ScriptureBundleBooksItemChaptersItem({
    required this.chapterNumber,
    required this.verses,
  });

  factory ScriptureBundleBooksItemChaptersItem.fromJson(Map<String, dynamic> json) {
    return ScriptureBundleBooksItemChaptersItem(
      chapterNumber: (json['chapter_number'] as num).toInt(),
      verses: (json['verses'] as List<dynamic>).map((e) => ScriptureBundleBooksItemChaptersItemVersesItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'chapter_number': chapterNumber,
      'verses': verses.map((e) => e.toJson()).toList(),
    };
  }
}

class ScriptureBundleBooksItem {
  final String bookCode;
  final String bookName;
  final List<ScriptureBundleBooksItemChaptersItem> chapters;

  const ScriptureBundleBooksItem({
    required this.bookCode,
    required this.bookName,
    required this.chapters,
  });

  factory ScriptureBundleBooksItem.fromJson(Map<String, dynamic> json) {
    return ScriptureBundleBooksItem(
      bookCode: json['book_code'] as String,
      bookName: json['book_name'] as String,
      chapters: (json['chapters'] as List<dynamic>).map((e) => ScriptureBundleBooksItemChaptersItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'book_code': bookCode,
      'book_name': bookName,
      'chapters': chapters.map((e) => e.toJson()).toList(),
    };
  }
}

class ScriptureBundle {
  final String schemaVersion;
  final String translationId;
  final String title;
  final String languageCode;
  final int publicationYear;
  final String publicDomainStatus;
  final ScriptureBundleLicenseInfo licenseInfo;
  final List<ScriptureBundleBooksItem> books;

  const ScriptureBundle({
    required this.schemaVersion,
    required this.translationId,
    required this.title,
    required this.languageCode,
    required this.publicationYear,
    required this.publicDomainStatus,
    required this.licenseInfo,
    required this.books,
  });

  factory ScriptureBundle.fromJson(Map<String, dynamic> json) {
    return ScriptureBundle(
      schemaVersion: json['schema_version'] as String,
      translationId: json['translation_id'] as String,
      title: json['title'] as String,
      languageCode: json['language_code'] as String,
      publicationYear: (json['publication_year'] as num).toInt(),
      publicDomainStatus: json['public_domain_status'] as String,
      licenseInfo: ScriptureBundleLicenseInfo.fromJson(Map<String, dynamic>.from(json['licenseInfo'] as Map)),
      books: (json['books'] as List<dynamic>).map((e) => ScriptureBundleBooksItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'schema_version': schemaVersion,
      'translation_id': translationId,
      'title': title,
      'language_code': languageCode,
      'publication_year': publicationYear,
      'public_domain_status': publicDomainStatus,
      'licenseInfo': licenseInfo.toJson(),
      'books': books.map((e) => e.toJson()).toList(),
    };
  }
}

/// Divinari Public Writing System Stroke Specification
class WritingSystemUnicodeBlock {
  final String start;
  final String end;

  const WritingSystemUnicodeBlock({
    required this.start,
    required this.end,
  });

  factory WritingSystemUnicodeBlock.fromJson(Map<String, dynamic> json) {
    return WritingSystemUnicodeBlock(
      start: json['start'] as String,
      end: json['end'] as String,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'start': start,
      'end': end,
    };
  }
}

class WritingSystemCharactersItemStrokesItemPointsItem {
  final double x;
  final double y;

  const WritingSystemCharactersItemStrokesItemPointsItem({
    required this.x,
    required this.y,
  });

  factory WritingSystemCharactersItemStrokesItemPointsItem.fromJson(Map<String, dynamic> json) {
    return WritingSystemCharactersItemStrokesItemPointsItem(
      x: (json['x'] as num).toDouble(),
      y: (json['y'] as num).toDouble(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'x': x,
      'y': y,
    };
  }
}

class WritingSystemCharactersItemStrokesItem {
  final int strokeIndex;
  final List<WritingSystemCharactersItemStrokesItemPointsItem> points;

  const WritingSystemCharactersItemStrokesItem({
    required this.strokeIndex,
    required this.points,
  });

  factory WritingSystemCharactersItemStrokesItem.fromJson(Map<String, dynamic> json) {
    return WritingSystemCharactersItemStrokesItem(
      strokeIndex: (json['stroke_index'] as num).toInt(),
      points: (json['points'] as List<dynamic>).map((e) => WritingSystemCharactersItemStrokesItemPointsItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'stroke_index': strokeIndex,
      'points': points.map((e) => e.toJson()).toList(),
    };
  }
}

class WritingSystemCharactersItem {
  final String characterId;
  final String glyph;
  final String romanization;
  final String? ipa;
  final String category;
  final List<String> codepoints;
  final int strokeCount;
  final String? mnemonic;
  final List<WritingSystemCharactersItemStrokesItem> strokes;

  const WritingSystemCharactersItem({
    required this.characterId,
    required this.glyph,
    required this.romanization,
    this.ipa,
    required this.category,
    required this.codepoints,
    required this.strokeCount,
    this.mnemonic,
    required this.strokes,
  });

  factory WritingSystemCharactersItem.fromJson(Map<String, dynamic> json) {
    return WritingSystemCharactersItem(
      characterId: json['character_id'] as String,
      glyph: json['glyph'] as String,
      romanization: json['romanization'] as String,
      ipa: json['ipa'] as String?,
      category: json['category'] as String,
      codepoints: (json['codepoints'] as List<dynamic>).cast<String>(),
      strokeCount: (json['stroke_count'] as num).toInt(),
      mnemonic: json['mnemonic'] as String?,
      strokes: (json['strokes'] as List<dynamic>).map((e) => WritingSystemCharactersItemStrokesItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'character_id': characterId,
      'glyph': glyph,
      'romanization': romanization,
      if (ipa != null) 'ipa': ipa,
      'category': category,
      'codepoints': codepoints,
      'stroke_count': strokeCount,
      if (mnemonic != null) 'mnemonic': mnemonic,
      'strokes': strokes.map((e) => e.toJson()).toList(),
    };
  }
}

class WritingSystem {
  final String schemaVersion;
  final String scriptId;
  final String scriptName;
  final List<String> languageCodes;
  final WritingSystemUnicodeBlock? unicodeBlock;
  final String license;
  final String originType;
  final String sourceCitation;
  final List<String> contributors;
  final List<WritingSystemCharactersItem> characters;

  const WritingSystem({
    required this.schemaVersion,
    required this.scriptId,
    required this.scriptName,
    required this.languageCodes,
    this.unicodeBlock,
    required this.license,
    required this.originType,
    required this.sourceCitation,
    required this.contributors,
    required this.characters,
  });

  factory WritingSystem.fromJson(Map<String, dynamic> json) {
    return WritingSystem(
      schemaVersion: json['schema_version'] as String,
      scriptId: json['script_id'] as String,
      scriptName: json['script_name'] as String,
      languageCodes: (json['language_codes'] as List<dynamic>).cast<String>(),
      unicodeBlock: json['unicode_block'] == null ? null : WritingSystemUnicodeBlock.fromJson(Map<String, dynamic>.from(json['unicode_block'] as Map)),
      license: json['license'] as String,
      originType: json['origin_type'] as String,
      sourceCitation: json['source_citation'] as String,
      contributors: (json['contributors'] as List<dynamic>).cast<String>(),
      characters: (json['characters'] as List<dynamic>).map((e) => WritingSystemCharactersItem.fromJson(Map<String, dynamic>.from(e as Map))).toList(),
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'schema_version': schemaVersion,
      'script_id': scriptId,
      'script_name': scriptName,
      'language_codes': languageCodes,
      if (unicodeBlock != null) 'unicode_block': unicodeBlock?.toJson(),
      'license': license,
      'origin_type': originType,
      'source_citation': sourceCitation,
      'contributors': contributors,
      'characters': characters.map((e) => e.toJson()).toList(),
    };
  }
}
