// SPDX-License-Identifier: Apache-2.0
// GENERATED FILE — DO NOT EDIT MANUALLY.
// Run `python codegen/generate_models.py` to regenerate from schemas/*.schema.json.

export const DIVINARI_SCHEMA_VERSION = "1.0.0" as const;

/** Divinari Public Curriculum Unit Metadata */
export interface CurriculumUnit {
  schema_version: string;
  unit_id: string;
  language_code: string;
  cefr_level: "A1" | "A2" | "B1" | "B2" | "C1" | "C2";
  actfl_level: string;
  title: string;
  can_do_statements: string[];
  concept_keys: string[];
  license: "CC-BY-4.0" | "CC0-1.0";
  origin_type: "native_speaker" | "public_domain" | "cc_by_4_0";
  source_citation: string;
  contributors: string[];
}

/** Divinari Public Example Sentence Dataset */
export interface ExampleSentenceSentencesItemTokensItem {
  surface: string;
  char_start: number;
  char_end: number;
  sense_key?: string;
}

export interface ExampleSentenceSentencesItem {
  sentence_id: string;
  concept_key?: string;
  sentence_text: string;
  translation_text: string;
  register?: "standard" | "formal" | "casual" | "regional";
  tokens: ExampleSentenceSentencesItemTokensItem[];
  verification_status: "native-reviewed" | "linguist-reviewed";
}

export interface ExampleSentence {
  schema_version: string;
  language_code: string;
  translation_language_code: string;
  license: "CC-BY-4.0" | "CC0-1.0";
  origin_type: "native_speaker" | "public_domain" | "cc_by_4_0";
  source_citation: string;
  contributors: string[];
  sentences: ExampleSentenceSentencesItem[];
}

/** Divinari Public Heritage Contribution */
export interface HeritageContributionGlossaryTermsItem {
  term: string;
  meaning: string;
}

export interface HeritageContributionMediaItem {
  creator: string;
  license: "CC0-1.0" | "CC-BY-4.0" | "synthetic-placeholder";
  source_url: string;
}

export interface HeritageContribution {
  schema_version: string;
  contribution_id: string;
  language_code: string;
  region: string;
  title: string;
  cultural_summary: string;
  glossary_terms: HeritageContributionGlossaryTermsItem[];
  media?: HeritageContributionMediaItem[];
  care_ethics_confirmed: boolean;
  license: "CC-BY-4.0" | "CC0-1.0";
  origin_type: "native_speaker" | "public_domain" | "cc_by_4_0";
  source_citation: string;
  contributors: string[];
}

/** Divinari Public Language Metadata */
export interface LanguageMetadataAttributionItem {
  name: string;
  handle?: string;
  role: string;
}

export interface LanguageMetadata {
  schema_version: string;
  language_code: string;
  iso_639_3: string;
  iso_639_1?: string | null;
  english_name: string;
  autonym: string;
  region_notes?: string;
  script_names: string[];
  writing_direction: "ltr" | "rtl";
  status: "scaffold" | "pilot" | "active";
  verified_entry_count: number;
  license: "CC-BY-4.0" | "CC0-1.0";
  origin_type: "maintainer_scaffold" | "native_speaker" | "public_domain" | "cc_by_4_0";
  source_citation: string;
  attribution: LanguageMetadataAttributionItem[];
}

/** Divinari Public Lexicon Dataset */
export interface LexiconEntryEntriesItemPronunciation {
  syllabic: string;
  ipa: string;
}

export interface LexiconEntryEntriesItemFormsItem {
  surface: string;
  grammatical_role: string;
}

export interface LexiconEntryEntriesItemExamplesItemTokensItem {
  surface: string;
  char_start: number;
  char_end: number;
  lemma?: string;
}

export interface LexiconEntryEntriesItemExamplesItem {
  sentence_text: string;
  translation: string;
  tokens?: LexiconEntryEntriesItemExamplesItemTokensItem[];
}

export interface LexiconEntryEntriesItem {
  concept_key: string;
  sense_key: string;
  term: string;
  normalized_term: string;
  part_of_speech: "noun" | "verb" | "adjective" | "adverb" | "pronoun" | "particle" | "conjunction" | "preposition" | "interjection" | "phrase";
  gloss: string;
  definition: string;
  register: "standard" | "formal" | "casual" | "regional" | "liturgical" | "archaic";
  pronunciation?: LexiconEntryEntriesItemPronunciation;
  forms?: LexiconEntryEntriesItemFormsItem[];
  examples?: LexiconEntryEntriesItemExamplesItem[];
  usage_note?: string;
  tags?: string[];
  verification_status: "native-reviewed" | "linguist-reviewed";
}

export interface LexiconEntry {
  schema_version: string;
  language_code: string;
  translation_language_code: string;
  license: "CC-BY-4.0" | "CC0-1.0";
  origin_type: "native_speaker" | "public_domain" | "cc_by_4_0";
  source_citation: string;
  contributors: string[];
  entries: LexiconEntryEntriesItem[];
}

/** Divinari Public-Domain Scripture Bundle */
export interface ScriptureBundleLicenseInfo {
  license: "Public Domain" | "CC-BY-4.0" | "CC0-1.0";
  verified_edition: string;
  publisher: string;
  digital_source: string;
  jurisdiction_notes?: string;
}

export interface ScriptureBundleBooksItemChaptersItemVersesItem {
  verse_number: number;
  text: string;
}

export interface ScriptureBundleBooksItemChaptersItem {
  chapter_number: number;
  verses: ScriptureBundleBooksItemChaptersItemVersesItem[];
}

export interface ScriptureBundleBooksItem {
  book_code: string;
  book_name: string;
  chapters: ScriptureBundleBooksItemChaptersItem[];
}

export interface ScriptureBundle {
  schema_version: string;
  translation_id: string;
  title: string;
  language_code: string;
  publication_year: number;
  public_domain_status: "public_domain" | "cc_by_4_0";
  licenseInfo: ScriptureBundleLicenseInfo;
  books: ScriptureBundleBooksItem[];
}

/** Divinari Public Writing System Stroke Specification */
export interface WritingSystemUnicodeBlock {
  start: string;
  end: string;
}

export interface WritingSystemCharactersItemStrokesItemPointsItem {
  x: number;
  y: number;
}

export interface WritingSystemCharactersItemStrokesItem {
  stroke_index: number;
  points: WritingSystemCharactersItemStrokesItemPointsItem[];
}

export interface WritingSystemCharactersItem {
  character_id: string;
  glyph: string;
  romanization: string;
  ipa?: string;
  category: "vowel" | "consonant" | "syllable" | "diacritic";
  codepoints: string[];
  stroke_count: number;
  mnemonic?: string;
  strokes: WritingSystemCharactersItemStrokesItem[];
}

export interface WritingSystem {
  schema_version: string;
  script_id: string;
  script_name: string;
  language_codes: string[];
  unicode_block?: WritingSystemUnicodeBlock;
  license: "CC-BY-4.0" | "CC0-1.0";
  origin_type: "native_speaker" | "public_domain" | "cc_by_4_0";
  source_citation: string;
  contributors: string[];
  characters: WritingSystemCharactersItem[];
}
