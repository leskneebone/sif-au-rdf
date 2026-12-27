# English definition review · SIF-AU 3.6.4

[Open the searchable review](index.html) and select **withheld**, **workbook differences** or **tentative**. Each decision expands to show evidence and review notes. This is an offline, read-only view. The [JSON register](review.json) includes the target and proposal IRIs. No decisions have been approved.

## Results

| Review draft | Concepts | Synthesis | Adaptation | Tentative | Withheld | VocPub 5.9 violations before → after |
|---|---:|---:|---:|---:|---:|---:|
| [Accompaniment](../vocabs/accompaniment.ttl) | 3 | 2 | 0 | 1 | 0 | 15 → 11 |
| [ACStrand](../vocabs/ac-strand.ttl) | 17 | 8 | 0 | 9 | 0 | 59 → 41 |
| [ASCL](../vocabs/ascl.ttl) | 1,061 | 387 | 267 | 401 | 6 | 3,189 → 2,133 |

There are 1,075 English concept proposals, including 411 tentative formulations. Three additional scheme summaries address 2.1.04 separately from the skill’s concept scope. The drafts include tentative wording for review. The original [extraction](../extracted/) remains unchanged. [Addition graphs](additions/) can be inspected independently. No source notation, label, membership or hierarchy changed.

### Decisions needing attention

* **Accompaniment** interprets Independent as travelling without an adult. The list does not settle whether travelling with peers qualifies. See [SchoolTravelType](https://github.com/nsip/specgen_input_au/blob/0435042/80_BackMatter/Custom/DataModel-CommonTypes-Custom.xml#L545-L594).
* **ACStrand** uses SIF TeachingGroup and [ACARA learning areas](https://www.acara.edu.au/curriculum/foundation-year-10/learning-areas-subjects) for context. The linked ESA framework was unavailable. ACARA 8.4 is corroboration only. The two SIF additions have tentative definitions based on the introduction. They still lack preferred labels. The spelling ReligousStudies is unchanged.
* **ASCL** definitions describe response categories for exchanging data. They make no independent claims about linguistic ancestry. For example, a response at a known group level with insufficient detail (nfd) differs from an identifiable language with no separate category (nec). See ABS coding guidance for [2016](https://www.abs.gov.au/statistics/classifications/australian-standard-classification-languages-ascl/2016) and [2025](https://www.abs.gov.au/statistics/classifications/australian-standard-classification-languages-ascl/2025). Indexed passages were accessible while direct requests failed. Grouping inferred from legacy code prefixes and SIF supplementary labels is tentative. No 2016 structure workbook was available.
* **Withheld** — 5999 and 6999 lack clear boundaries for their residual categories. Djinba 8262 needs a distinction from the similarly named group. American Languages 9101 and 91111111 need inclusion criteria. SIF 27111211 reads Ilocano while the workbook looks like IIocano (two capital I characters). Verify the source before changing anything.
* **Workbook comparison** — Both local ABS workbooks give 28 March 2025. The file marked 1.0 has one row per SIF eight-digit code across Tables 1.4 and 2. Its 557 rows include eight literal differences from SIF. The other workbook repeats 17121112 and 17121199, and lacks 17121211, 17121212 and 17121299. SIF agrees with 1.0 for the disputed Mande assignments. That is a reason to prefer 1.0 for this comparison, without establishing publication chronology. The [evidence extract](evidence/ascl.json) retains both row sets. Each group tuple gives the six-digit code, heading and originating row. Code 26119999 uses the residual label without inferring a group from the preceding row.

## Provenance and validation

Each scheme credits [OpenAI Codex](https://www.wikidata.org/wiki/Q138940795) via schema:contributor and dcterms:contributor. It links directly to the Skill via dcterms:references and includes the qualified association, plan and pinned encoding. See the [SkillPub checks and SPARQL query](skillpub/README.md). [PROV-O](provenance.ttl) records the software agent, qualified association, role, draft plan, [pinned skill](https://github.com/Kurrawong/semantic-background/tree/821cfe44234c4c6e7dacaf97c1bdab7434678f82/resources/skills/vocpub-definition), activity times, source hashes, citations, evidence locators, methods, status and results. The plan IRI is provisional. Each decision is a separate entity. A withheld decision has no proposed value. The dated run covers local generation and validation. The evidence access date is 27 December 2026. The companion [source provenance](../provenance/extraction.ttl) supplies original attribution. Credit for drafting does not confer authority over SIF, ESA or ABS material. Retain Commonwealth of Australia attribution for workbook evidence and resolve the [reuse questions](../reports/inventory.md) before distribution.

The original SHACL reports were checked for focus node, path, definition shape and minimum-count component. [VocPub 5.9 §2.3.01](https://linked.data.gov.au/def/vocpub/spec.html#2.3.01) and the older validator agree on missing definitions. The older file is labelled 5.1 but carries a 5.0 version IRI and uses 2.3.1. Both runs found 1,084 missing definitions before and six after. All three drafts remain nonconformant. [Totals](summary.json) and [full reports](validation/) distinguish baseline and draft for both validators.

The older validator has 23 remaining violations across the drafts. The 5.9 run has 2,185 violations and three repository warnings. Of the violations, 1,081 concern hierarchy participation and 1,081 concern rdfs:isDefinedBy. Requirement 2.3.02 describes the latter as SHOULD, but pySHACL reports the property constraint as a violation. The other 23 concern missing dates, creator, publisher, top concepts, preferred labels and definitions. No relationships or publishing agents were invented to clear those results.

## Rebuild locally

From sif-au-rdf with the project environment activated, install requirements.txt and run the following commands. Each build replaces the review files and assigns a new activity identifier.

```sh
python scripts/check_skill.py
python scripts/definitions.py
python scripts/review.py
python scripts/check_vocabs.py
riot --validate editorial/provenance.ttl vocabs/*.ttl editorial/additions/*.ttl editorial/validation/*.ttl
```

The [build script](../scripts/definitions.py) uses the original extraction, reports, [review wording](wording.json), captured workbook evidence and the local sources/definition cache. The cache contains the ACARA subject pages, specification and [validator](https://linked.data.gov.au/def/vocpub/validator) recorded with URLs and hashes in provenance. It is ignored by Git. Recreate it from those records for another installation. The optional [workbook reader](../scripts/ascl_evidence.py) refreshes the evidence extract from the two original files in Downloads. Review any hash changes before regeneration.
