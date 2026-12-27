"""Offline regression checks for the public vocabulary files and their mirrors."""

import hashlib
import json
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, PROV, RDF, SKOS

cfg = json.loads(Path("config/pilot.json").read_text())
pin = json.loads(Path("config/definition-skill.json").read_text())
sx = Namespace(cfg["base"] + "terms/")
schema = Namespace("https://schema.org/")
skill = URIRef("https://linked.data.gov.au/def/vocpub/skill/definition")
agent = URIRef("http://www.wikidata.org/entity/Q138940795")
prefix = (
    "https://github.com/Kurrawong/semantic-background/blob/"
    + pin["revision"]
    + "/resources/skills/vocpub-definition/"
)
evidence = Graph().parse("editorial/provenance.ttl")
run = evidence.value(None, RDF.type, PROV.Activity, any=False)

for slug in cfg["schemes"]:
    name = slug + ".ttl"
    path = Path("vocabs", name)
    raw = path.read_bytes()
    if raw != Path("generated", name).read_bytes():
        raise ValueError(f"Stale mirror for {name}")
    g = Graph().parse(path)
    source = Graph().parse(Path("extracted", name))
    additions = Graph().parse(Path("editorial/additions", name))
    if set(g) != set(source) | set(additions):
        raise ValueError(f"Unexpected changes to {name}")
    scheme = g.value(None, RDF.type, SKOS.ConceptScheme, any=False)
    if not scheme or not run or (scheme, sx.definitionReview, run) not in g:
        raise ValueError(f"Missing scheme or review activity for {name}")
    assoc = g.value(run, PROV.qualifiedAssociation, any=False)
    needed = [
        (scheme, DCTERMS.references, skill),
        (scheme, schema.contributor, agent),
        (assoc, PROV.agent, agent),
        (assoc, PROV.hadPlan, skill),
        (skill, schema.encoding, URIRef(prefix + "SKILL.md")),
        (skill, DCTERMS.source, URIRef(prefix + "metadata.ttl")),
    ]
    if not assoc or any(t not in g for t in needed):
        raise ValueError(f"Missing skill attribution for {name}")
    entry = evidence.value(None, DCTERMS.identifier, Literal(str(path)), any=False)
    if (
        not entry
        or (entry, sx.sha256, Literal(hashlib.sha256(raw).hexdigest())) not in evidence
    ):
        raise ValueError(f"Provenance digest mismatch for {name}")
    print(
        f"{path} verified with {len(set(g.subjects(SKOS.inScheme, scheme)))} concepts"
    )
