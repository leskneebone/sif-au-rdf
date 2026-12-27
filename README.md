# sif-au-rdf

Unofficial experimental derivative of SIF-AU for personal research. No endorsement by NSIP, ESA, A4L or ABS is implied. The pilot publishes no data externally and changes no SIF exchanges.

## Start here

The [generated vocabularies](vocabs/) include proposed English definitions and a direct reference to the [VocPub Definition Skill](https://github.com/Kurrawong/semantic-background/tree/821cfe44234c4c6e7dacaf97c1bdab7434678f82/resources/skills/vocpub-definition) on each concept scheme. The proposals await human review. The [source-only extractions](extracted/) and [editorial additions](editorial/additions/) are available separately.

The [source inventory](reports/inventory.md) explains the selection of XML, revision evidence, model and rights. The [validation report](reports/validation.md) separates source fidelity, syntax and VocPub findings. The [provenance graph](provenance/extraction.ttl) records the activity, evidence, attribution and checksums.

| 3.6.4 Turtle | Concepts | What to inspect |
|---|---:|---|
| [Accompaniment](vocabs/accompaniment.ttl) | 3 | Flat AU list introduced by CEM |
| [ACStrand](vocabs/ac-strand.ttl) | 17 | ESA framework adaptation with two unlabelled additions |
| [ASCL](vocabs/ascl.ttl) | 1,061 | Two ABS edition groups within one SIF permission list |

Use `vocabs/` for new links. The build mirrors these files to [generated/](generated/) for existing GitHub URLs. Load only one directory.

## Identifier proposal for discussion

Keep the provisional base `https://example.org/sif-au-rdf/` until a persistent HTTPS host under project control is chosen. Replace it in [configuration](config/pilot.json) before any publication. Reserve distinct paths for the following resources.

| Relative path | Identity |
|---|---|
| `scheme/ac-strand` | Scheme family across releases |
| `release/3.6.4/scheme/ac-strand` | Versioned SKOS scheme, linked to family by dcterms:isVersionOf |
| `concept/ac-strand/c-A` | SIF code in this scheme, independent of its display text |
| `release/3.6.4/extract` | Pilot generation activity, to be given a distinct run identifier for production |

Use a reviewed registry mapping group and source ID to a permanent slug. Keep old slugs through renames. Encode the exact code as UTF-8 percent-escaped path data, case sensitive. The c- prefix protects dot segments. Check host handling of encoded slashes, escapes and case before deployment. Never mint ABS or ESA identities from these strings.

Each concept links via skos:inScheme to the release scheme. Keep one named graph per scheme per release, with a distinct graph IRI and immutable downloads. Query labels, source positions and membership in that graph. A union can conflate different release labels or positions. A reused code with a changed meaning needs a new curated identity and an explicit history record. Until reviewed, flag possible reuse at import. Keep official classification editions and future mappings in separate graphs.

**Decisions before expansion** 

1. Confirm the namespace and the stable concept policy, especially how consumers querying a union will handle changes.
2. Confirm one mixed SIF ASCL scheme with edition metadata. Separate authoritative schemes would require independent sources and mapping review.
3. Decide whether to promote every member of a reviewed flat list to a top concept. Keep contextual inline lists local by default. Approve any supplied labels and definitions in a separate editorial layer.
4. Confirm rights, publisher, creator and publication dates before preparing a VocPub distribution.

## Rebuild the source-only extractions

Run from this directory. Use the sibling clones at `../specgen_input_au` for XML and `../sifxml2go` for generator inspection. The Git inventory reads both. The ignored `sources/` directory holds the schemas, validators and editorial evidence cache. The converter reads immutable Git objects with git show. It requires neither a checkout change nor submodule initialisation. Use Python 3.12, Kurra 3.2.1, Raptor and optionally Apache Jena.

```sh
uv venv --python 3.12
uv pip install -r requirements.txt
source .venv/bin/activate
sh scripts/git-refs.sh > provenance/git-refs.txt
python scripts/inventory.py
python scripts/extract.py
sh scripts/validate.sh
riot --validate extracted/*.ttl provenance/*.ttl reports/*.ttl
```

Skip environment creation if using the existing .venv. Rebuilding inputs elsewhere requires full clones of [specgen_input_au](https://github.com/nsip/specgen_input_au) and, for inspection, [sifxml2go](https://github.com/nsip/sifxml2go) alongside the sif-au-rdf directory. Create sources/ inside sif-au-rdf and save each schema URL in [source-check.json](reports/source-check.json) as sources/VERSION.xsd. Copy vocexcel/vocpub-5.1.ttl from VocExcel 1.0.4 into sources. The validator checksum is pinned in scripts/validate.sh. Validation writes nonconformance as data. A successful script exit only means the checks ran. Inspect sh:conforms before publication.

## Rebuild the generated vocabularies

[Definition review and provenance](editorial/README.md) covers the three pilot schemes. Follow the [editorial build steps](editorial/README.md#rebuild-locally) to write `vocabs/*.ttl`. Run `python scripts/check_vocabs.py` to verify the committed files offline with RDFLib.
