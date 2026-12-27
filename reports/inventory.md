# Phase 0 source inventory

**Use the two custom XML fragments selected by the Australian build.** Pin the commit and compare against the corresponding published annotated DataModel XSD. The fragments preserve contextual prose and distinguish absent fields. The schema confirms the permitted lexical values. No generated HTML table parsing is needed.

## Release evidence

| Published release | Candidate SpecGen input | Confidence |
|---|---|---|
| [3.6.2](https://files.a4l.org/Implementation/AU/3.6.2/) · 20 June 2024 | [83f5750](https://github.com/nsip/specgen_input_au/tree/83f575073bf7b0ec68d807c4bf47f3993ebf1c14) | AU schemaVersion, title and release date agree with XSD. All three samples agree. No matching tag. The assembled file says “April 40, 2024”. |
| [3.6.4](https://files.a4l.org/Implementation/AU/3.6.4/) · 2 December 2025 | [0435042](https://github.com/nsip/specgen_input_au/tree/0435042dd352a769a10c3a252b02c4af40cec40e) | Release commit and branch tip, matching version, date and sample values. Master 6aafb20 differs by a SchoolInfo example edit. |

These are evidenced matches, without proof of a byte-identical official build. [Git inventory](../provenance/git-refs.txt) lists branch tips, tags, dates and gitlinks. SpecGen has 11 tags ending at v3.6.1 in the 3.6 series. Branches include 3.6.1, 3.6.3 and 3.6.4. The later merge mentioning 3.6.2 is weaker evidence than the June properties. Go master fc21d4b explicitly updates 3.6.4 on 16 December 2025. Its tags v0.0.1, v0.1.0 and v0.2.0 version the Go project. No submodules there.

SpecGen gitlinks pin Access4Learning/specgen_input_common, specgen_input_infra and yaml2json plus nsip/sifxml2pescjson_source. The sibling clone has specgen_input_common, yaml2json and sifxml2pescjson_source checked out at their pinned revisions. Access4Learning/specgen_input_infra returned HTTP 404 and remains uninitialised at the requested pin 003def0a07364d4d8f56ceb8c25be71df53830c7. The pilot reads all required data from the AU repository itself. A full generator build would need a separate dependency audit. The README describes a C# generator in nsip/specgen-sourcecode. GitHub returned repository not found for that URL. Private or moved status is unresolved.

## Where to read

Paths below refer to [the pinned AU tree](https://github.com/nsip/specgen_input_au/tree/0435042dd352a769a10c3a252b02c4af40cec40e).

| Location | Role and handling |
|---|---|
| SIF.Config_DataModel_AU.xml → SIF_DataModel.xml | inputDocument identifies the assembly root. Follow active xi:include, parse modes, namespace context and AU conditions. Exclude test, NZ and archive variants. |
| 90_Properties/ and 90_Properties_DataModel/ | Release date and year, infrastructure and AU-specific title. Check against configuration and published headers. |
| SIF_DataModel.input.xml | Expanded SpecGen snapshot, useful for contextual indexing. All 116 named ordered code/text sequences checked against fragments at 0435042. Other sections have not been independently rebuilt. |
| SIF_DataModel.input.temp.xml | Stale 3.5.0 header with “November 40, 2022”. Exclude. |
| SIF.input.schema.xsd and .rnc | Authoring grammar clues, including Item and Values. The RNC describes a limited code-only form. Neither establishes release membership. |
| 06_DataModel/DataModel.xml → Custom/DataModel-Custom-AU.xml | AU selector and 80 active includes. Inspect the selected Common/ and AU/ object files. |
| 80_BackMatter/Custom/DataModel-CommonTypes-Custom.xml and 80_BackMatter/Generic-CommonTypes.xml | Appendix A. The snapshot has 374 custom and 20 other CommonElement entries. Fragments can rely on inherited namespace declarations. |
| [DataModel-CodeSets-Custom.xml](https://github.com/nsip/specgen_input_au/blob/0435042dd352a769a10c3a252b02c4af40cec40e/80_BackMatter/Custom/DataModel-CodeSets-Custom.xml) | Appendix B, AUCodeSets. Includes external adaptations such as ASCL and ACStrand. |
| 80_BackMatter/DataModel-ExternalCodeSets.xml → Custom/DataModel-ExternalCodeSets-Custom.xml | Appendix C, ISO group. One ISO 4217 currency list. Appendix location alone cannot identify the authority. |
| 07_Conceptual_Model/Conceptual.xml | XML tables relate business entities and relationships to objects by use case. Prose explains alternative combinations and abstractions. Twelve PNGs under 99_Resources/images complement the tables. No formal UML interchange model identified. |
| 02_Introduction/custom/ChangeLog-Datamodel.xml, 80_BackMatter/DataModel-References.xml | Supplement introductions with edition and change evidence. Preserve contradictions. |

## Coverage and dependencies

| Version | B sets | B rows | C sets | C rows |
|---|---:|---:|---:|---:|
| 3.6.2 | 113 | 3,517 | 1 | 181 |
| 3.6.4 | 115 | 4,088 | 1 | 181 |

* [Named inventory](named.csv) gives group, ID, fragment line, counts and searchable introduction for each 3.6.4 list. Grouping/@code → CodeSet → ID, optional Intro, Values/Value → Code, optional Text and occasionally Description. B has 14 Description fields and two absent Text fields. No repeated code inside one list was detected. Review Description semantics before mapping.
* [Direct references](references.csv) indexes 236 CodeSets and one ExternalCodeSets Type reference within Items. TeachingGroup.KeyLearningArea uses AUCodeSetsACStrandType. SchoolTravelType.TravelAccompaniment uses AUCodeSetsAccompanimentType. ASCL occurs in LanguageBaseType, LanguageOfInstructionType and twice in StudentMostRecentContainerType. MonetaryAmountType uses ISO currency on an attribute. Resolve the type names against XSD with a reviewed crosswalk. Traverse CommonTypes recursively with cycle detection for indirect object impact.
* [Inline inventory](inline.csv) covers 69 Item/Values and one Type/Values (Braille in AdjustmentContainerType). SchoolInfo.OtherLEA uses SIF_RefObject restricted to LEAInfo. Preserve owner, full element path, attribute, choice and type branch before treating an inline list as reusable. CSV context records the current or preceding element in document order. Snapshot line numbers locate the precise XML. These are occurrence counts, not distinct vocabularies.
* [ASCL change log](https://github.com/nsip/specgen_input_au/blob/0435042dd352a769a10c3a252b02c4af40cec40e/02_Introduction/custom/ChangeLog-Datamodel.xml#L57) explains the mixed editions. The introduction and XSD type documentation still describe the 2016 extract and ACARA 2017. ASCCEG cites 2019. Record the proposed 2025 comparison as pending independent verification. No ABS download was required.

## Next transformation stages

[Go run.sh](https://github.com/nsip/sifxml2go/blob/fc21d4b973ea902f223843eed733a2ea0544b478/run.sh) uses included_objects.xslt and wraps both fragments with inherited namespaces. scripts/sifobject.xslt derives enum names and suppresses Text. Perl then constructs Go. Reuse the inclusion strategy and example round trips. Avoid its lossy text handling, injected Value fields and regeneration steps that clear directories. The README flags incomplete GraphQL extension handling.

Build a logical intermediate model first. Key Items by owner, slash path and element/attribute kind. Keep Characteristics, Key, Choice, Union, Type/@ref, @name and @complex. SchoolInfo declares @RefId as key with RefIdType. StudentSchoolEnrollment uses IdRefType with relationship and count on StudentPersonalRefId and SchoolInfoRefId. Check references against conceptual tables and XSD before asserting targets. Inspect complex="extension" and list wrappers for added attributes or content before collapsing them. Contextual Code properties illustrate the risk of global domains and ranges.

Generate logical classes and contextual properties first. Review abstractions separately with the conceptual tables. Maintain independent DataModel and exchange SHACL profiles. Both downloads here use XSD/DataModelNoIncludesAnnotated/SIF_Message.xsd despite the filename. The [release index](https://files.a4l.org/Implementation/AU/3.6.4/) explains the exchange relaxation. Compare actual schema families before deriving shapes. Validate legacy literals against exact codes and semantic IRIs against the selected release graph. Keep mappings, editorial overrides, catalogue and DCAT distributions separate.

## Attribution and publication boundary

Access 4 Learning Community / SIF Association and NSIP are the specification and input sources. This project transforms selected XML values to SKOS, adds identifiers, positions and provenance and compares releases. Sections 1.4 of [3.6.2](https://files.a4l.org/Implementation/AU/3.6.2/) and [3.6.4](https://files.a4l.org/Implementation/AU/3.6.4/) specify [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) for human-readable material and [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) for machine-readable specification artefacts. Both XSD headers confirm Apache 2.0. [sifxml2go LICENSE](https://github.com/nsip/sifxml2go/blob/fc21d4b973ea902f223843eed733a2ea0544b478/LICENSE) is Apache 2.0. No Go code was copied.

No standalone licence was located in the AU input tree or in the two fragments. The schema build comment concerns schema files. Confirm coverage of source XML, prose and derivative distributions before release. Credit Education Services Australia for Australian Education Vocabularies and the Australian Bureau of Statistics for ASCL. The cited [ESA framework](http://vocabulary.esa.edu.au/framework/) and [ABS edition](http://www.abs.gov.au/AUSSTATS/abs@.nsf/DetailsPage/1267.02016?OpenDocument) are historical pointers. Edition-specific reuse terms were not verified. Review ISO, ACARA and other contributors separately. Retain applicable licences, notices, attribution and an account of modifications in any distribution. No blanket licence is asserted for this pilot.
