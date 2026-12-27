# Who gets credit for SIF-AU code sets?

**Recommendation for 3.6.4** — Record NSIP as custodian of the Australian model and A4L Community (AU) as its developer. Keep individual source credits with each list. Reserve publisher of the experimental RDF for whoever actually makes that edition available.

The [reviewed register](attribution-3.6.4.csv) covers all 116 named sets at SpecGen commit 0435042. Each row links to the original XML. Join it to [named.csv](named.csv) on appendix and scheme name (id). This is a manual evidence review for one release. No generated triples were changed.

## Evidence by resource

| Resource | Documentary evidence | Proposed interpretation |
|---|---|---|
| Australian model | [NSIP on interoperability](https://www.nsip.edu.au/interoperability-in-education/) credits the A4L Community (AU) with developing and maintaining it. NSIP identifies itself as custodian working with the Data Standards Working Group. [A4L](https://a4l.org/communities/) also credits NSIP with maintenance. | A4L Community (AU) is a defensible model-level creator. Use schema:maintainer for NSIP on the model dataset, with a provenance note about the working group. |
| NSIP and ESA | [NSIP](https://www.nsip.edu.au/) describes itself as an ESA business unit. [ESA](https://www.esa.edu.au/solutions) describes NSIP’s standards development role. | Keep the organisational unit distinct from its parent. ESA’s [ROR record](https://ror.org/02cw2sb07) identifies ESA. Do not use it as an identifier for NSIP itself. |
| Official specification | [A4L’s release catalogue](https://data.a4l.org/sif-specifications-australia/) distributes the [3.6.4 specification](https://files.a4l.org/Implementation/AU/3.6.4/). The title credits copyright to the SIF Association. Section 1.4 identifies A4L as creator and publisher of its human-readable material. | A4L is the best-supported publisher for the official release. This is a release-level inference. Copyright, publication and authorship are separate roles. |
| Named code sets | [Appendix B assembly](https://github.com/nsip/specgen_input_au/blob/0435042/SIF_DataModel.xml#L153-L162) identifies shared lists. [Appendix C](https://github.com/nsip/specgen_input_au/blob/0435042/80_BackMatter/DataModel-ExternalCodeSets.xml#L7-L19) distinguishes authoritative external semantics from the release’s permitted values. | Preserve the introductory credit and any edition-specific citations. Some Appendix B lists also draw on external authorities. |
| Experimental RDF | Independent conversion of selected list versions. | Link to the source list with prov:wasDerivedFrom and to supporting documents with dcterms:source. Credit the conversion separately through its PROV activity. Leave publisher open until the publisher is determined. |

## What the introductions establish

Of 116 sets, **57** identify an origin, provider, proposal or reference, **13** give descriptive text alone and **46** have no introductory text. These are counts of introductions, not named creators. The last group includes ISO 4217, whose enclosing group names ISO. No introduction explicitly designates NSIP or ESA as the publisher of that list.

* **Accompaniment** and Travel Mode credit CEM with introduction in 3.4.8. Keep that wording in a history note. The reviewed identification is Catholic Education Melbourne, now Melbourne Archdiocese Catholic Schools. Keep CEM as the historical credit. [ROR](https://ror.org/005nd2f60) records both names. [Source](https://github.com/nsip/specgen_input_au/blob/0435042/80_BackMatter/Custom/DataModel-CodeSets-Custom.xml#L1-L25)
* **ACStrand** points to Australian Education Vocabularies. ESA’s [2013–14 ScOT report, p. 6](https://scot.curriculum.edu.au/resources/Version_69_Report_Final.pdf#page=6) documents management of the Australian Curriculum Framework vocabulary. Credit ESA as upstream manager. The [SIF introduction](https://github.com/nsip/specgen_input_au/blob/0435042/80_BackMatter/Custom/DataModel-CodeSets-Custom.xml#L8231-L8239) documents two local additions. It gives no edition or author for the adaptation.
* **ASCL** credits the [Australian Bureau of Statistics](https://linked.data.gov.au/org/abs) as classification authority. Record ABS on the source editions. The [introduction](https://github.com/nsip/specgen_input_au/blob/0435042/80_BackMatter/Custom/DataModel-CodeSets-Custom.xml#L4442-L4449) cites ACARA alignment. The [change log](https://github.com/nsip/specgen_input_au/blob/0435042/02_Introduction/custom/ChangeLog-Datamodel.xml#L57) explains the mixed editions. Avoid assigning the mixed permission list to ABS.
* **Other credits** include two lists initially provided by WA and thirteen by WA DET. Staff Activity credits a SIF AU proposal. Four other lists explicitly cite SIF-AU as source. Historical DEEWR, DESE, ACARA, AIHW and other credits appear in the register. Preserve the names used at the time.

## Review of the edited register

The [CSV](attribution-3.6.4.csv) now contains 44 rows with related agent identifiers, including two with a pair separated by a vertical bar. These are editorial associations. The source XML remains the evidence for each role. The ten distinct ROR identifiers resolved to active records when checked. The original introduction counts above do not depend on the editorial associations.

### Travel Mode and Accompaniment

The [first draft containing the credit](https://github.com/nsip/specgen_input_au/commit/7b59cf65f9d6df9cb61b3c6739271c77a7e31f4b) dates to 15 January 2021. Both introductions credit CEM and identify 3.4.8 as the initial release. The [ROR record](https://api.ror.org/v2/organizations/005nd2f60) lists Catholic Education Melbourne and Melbourne Archdiocese Catholic Schools together. The [organisation’s own statement](https://www.macs.vic.edu.au/MelbourneArchdioceseCatholicSchools/media/About-Us/Modern%20Slavery/CEM-Modern-Slavery-Statement-2020.pdf#page=6) corroborates the names. The expansion is a strong editorial identification. The SIF introduction itself uses only the initials.

Suggested review note for both rows in the master spreadsheet

> Introduced by CEM in SIF-AU 3.4.8. CEM identified as Catholic Education Melbourne, now Melbourne Archdiocese Catholic Schools (MACS), ROR 005nd2f60. The introductory credit supports a contribution role. Authorship and publication are unspecified.

[SchoolTravelType](https://github.com/nsip/specgen_input_au/blob/0435042/80_BackMatter/Custom/DataModel-CommonTypes-Custom.xml#L545-L594) separates how a student travels from whether they are accompanied. It permits separate answers for each direction. The [Victorian travel allowance guidance](https://www2.education.vic.gov.au/pal/conveyance-allowance/guidance/types-assistance-available) supplies context only. Use the SIF enumeration for the actual nine modes and three accompaniment statuses.

### Other review points

* The [Government of Western Australia](https://ror.org/00wqdbc63) is the wider jurisdiction. Two introductions say WA and thirteen say WA DET. Retain the more specific historical credit where given. Avoid asserting that the department and government are the same agent.
* Sex Code and Marital Status AIHW each have two identifiers. Split them before RDF conversion and pair each agent with its own source by identity. The order of names and identifiers is reversed for Marital Status AIHW.
* Language Type has an ABS identifier but no introductory attribution. Keep this as a lead until the values can be traced to a particular source. The linked programme pages in review notes can support further investigation.

## Edition conflicts to retain

The [general references](https://github.com/nsip/specgen_input_au/blob/0435042/80_BackMatter/DataModel-References.xml#L224-L270) cite 2016 for ASCCEG, ASCRG and ASCL. Their list-level evidence differs. ASCCEG cites 2019. ASCRG names 2024 but links to 2016. ASCL includes 2025 alongside legacy 2016. These are discrepancies within SIF. They do not prove which external edition each value reproduces.

## Metadata decision

For a scheme representing the official SIF list, an inherited model-level credit should be labelled as an inference and reviewed individually. For an independently curated RDF edition, record its actual responsible creator and publisher. One practical option is to keep the scheme about the SIF list and use a separate dataset or distribution record to describe the RDF conversion and publication. No identifier strategy is required to choose these roles.

The [local VocPub validator](../sources/vocpub-5.1.ttl#L455-L490) accepts schema.org or Dublin Core creator and publisher predicates and checks the agent types. Its message requests one publisher, while its property shape enforces only a minimum of one. Review that cardinality independently. Keep incomplete attributions visible during validation.
