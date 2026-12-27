# Validation of the SIF-AU 3.6.4 source extractions

This report covers [extracted/](../extracted/). See the [editorial validation results](../editorial/README.md#results) for the vocabularies in [vocabs/](../vocabs/).

**Syntax and extraction passed. All three files fail VocPub.** This is a preservation experiment. Do not publish as a conforming vocabulary distribution.

| Report | Concepts | Labels | Triples | VocPub violations | Warnings |
|---|---:|---:|---:|---:|---:|
| [Accompaniment](accompaniment.vocpub.ttl) | 3 | 3 | 26 | 9 | 0 |
| [ACStrand](ac-strand.vocpub.ttl) | 17 | 15 | 111 | 25 | 0 |
| [ASCL](ascl.vocpub.ttl) | 1,061 | 1,061 | 7,437 | 1,067 | 0 |

RDFLib 7.6.0 reparsed each graph and compared all triples. A second check rebuilt the ordered code and English label rows from membership, position and notation. Raptor accepted all three and the 30-triple provenance graph. Jena RIOT validated these and all three result files. Kurra 3.2.1 and direct pySHACL 0.40.2 produced the same violation counts with the VocExcel 1.0.4 VocPub 5.1 file. Its internal version IRI ends in 5.0. Use the pinned hash for reproducibility. Each scheme was validated separately.

## Evidence and limits

* [Source checks](source-check.json) compare the complete ordered (code, optional text) sequences for three named types in each of two annotated DataModel schemas with the corresponding XML fragments. All six comparisons passed. This covers those lists only.
* A missing Code, empty or nested field, repeated field, duplicate code, unexpected value child, checksum failure or XSD disagreement stops conversion. Optional Text missing in both representations stays absent. No sampled Value carries Description. Scheme introductions are retained as XML in provenance. They mix source notes and history and were not treated as definitions.
* ACStrand has no Text for `ReligousStudies` or `Other`. Both XSDs lack documentation on those enumerations. The introduction describes these additions in prose. A spelling change would change an exchange code.
* ASCL retains all 504 earlier code/label pairs and adds 557. The release evidence supports edition grouping, with no claim that ABS supplied each SIF label unchanged. Examples include `0004` and `00000000`. Identical labels across codes are allowed here. No merges, hierarchies or mapping assertions were made.

## Why VocPub fails

The 1,101 violations comprise 1,084 missing definitions (1,081 concepts and three schemes), two missing preferred labels, and five missing fields per scheme (creator, publisher, creation date, modification date and skos:hasTopConcept). No warnings or informational results were returned. Source attribution does not establish who publishes the derivative. Assign editorial responsibility, review top concepts and keep any supplied definitions or labels in versioned overrides with evidence and reviewer. Revalidate the assembled publication graph separately.
