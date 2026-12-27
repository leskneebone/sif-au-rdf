# SkillPub review · VocPub Definition Skill

The published [SkillPub specification](https://leskneebone.github.io/SkillPub/specification.html#validation) and [validator](https://leskneebone.github.io/SkillPub/validator.ttl) matched the local files at [a8efc43](https://github.com/leskneebone/SkillPub/tree/a8efc437ae04ab4c40293d1e3b441b80a511342c) byte for byte on 27 December 2026. The draft separates the Skill, its instruction document, development provenance and later use. Its contributor rule applies to Skill metadata. The SIF-AU experiment adopts the same attribution pattern voluntarily.

## Current package

The [pushed VocPub Definition Skill](https://github.com/Kurrawong/semantic-background/tree/821cfe44234c4c6e7dacaf97c1bdab7434678f82/resources/skills/vocpub-definition) passes SkillPub package discovery and [SHACL validation](pinned.ttl) with zero results. The package credits Les Kneebone as creator and the Australian Government Linked Data Working Group as publisher. These roles apply to the Skill. Each draft identifies the executing Codex agent separately. Full agent descriptions appear in the [execution provenance](../provenance.ttl).

Run `python scripts/check_skill.py` from sif-au-rdf to verify the Git objects against the [revision and SHA-256 digests](../../config/definition-skill.json), refresh the local package and produce [check results](checks.json). This uses the sibling SkillPub checkout, the local semantic-background checkout, pySHACL and SkillPub’s package checker. These checks cover the RDF constraints and metadata discovery only.

## Discover the Skill from a scheme

The [package README](https://github.com/Kurrawong/semantic-background/blob/821cfe44234c4c6e7dacaf97c1bdab7434678f82/resources/skills/README.md) identifies the Skill without a trailing slash. The slash form is the Turtle base for package files. Both returned HTTP 404 when checked. Each scheme points to immutable GitHub metadata as a working fallback. The project-specific sifx:skillPackageBase records the base explicitly. Neither registration nor publisher endorsement is assumed.

The following query runs on any one draft without the companion evidence file. It tests that the direct reference and the plan followed in the activity agree.

```sparql
PREFIX dcterms: <http://purl.org/dc/terms/>
PREFIX prov: <http://www.w3.org/ns/prov#>
PREFIX schema: <https://schema.org/>
PREFIX sifx: <https://example.org/sif-au-rdf/terms/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
SELECT ?scheme ?agent ?skill ?instructions ?packageBase WHERE {
  ?scheme a skos:ConceptScheme ;
          schema:contributor ?agent ;
          dcterms:references ?skill ;
          sifx:skillPackageBase ?packageBase ;
          sifx:definitionReview/prov:qualifiedAssociation ?association .
  ?association prov:agent ?agent ; prov:hadPlan ?skill .
  ?agent a prov:SoftwareAgent, schema:SoftwareApplication .
  ?skill a prov:Plan ; schema:encoding ?instructions .
}
```
