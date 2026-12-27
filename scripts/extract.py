"""Run from the project root. No network or checkout changes."""

import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path
from urllib.parse import quote

from lxml import etree as ET
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS as D
from rdflib.namespace import PROV, RDF, SKOS

cfg = json.loads(Path("config/pilot.json").read_text())
repo = Path("../specgen_input_au")
fragment = "80_BackMatter/Custom/DataModel-CodeSets-Custom.xml"
base = cfg["base"]
version = "3.6.4"
ns = Namespace(base + "terms/")
root = base + "release/" + version + "/"
spec = "https://files.a4l.org/Implementation/AU/"
Path("extracted").mkdir(exist_ok=True)
audit = {}
lines = {}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(rev, path):
    return subprocess.check_output(["git", "-C", repo, "show", rev + ":" + path])


def digest(data):
    return hashlib.sha256(data).hexdigest()


def field(node, key, optional=False):
    hits = node.findall(key)
    if optional and not hits:
        return None
    require(
        len(hits) == 1 and not len(hits[0]) and hits[0].text,
        f"Missing, empty, repeated or nested {key} near line {node.sourceline}",
    )
    return hits[0].text


def inventory(v, rev, checksum):
    raw = read(rev, fragment)
    group = ET.fromstring(raw)
    external = ET.fromstring(
        read(rev, fragment.replace("-CodeSets-", "-ExternalCodeSets-"))
    )
    xsd = Path(f"sources/{v}.xsd").read_bytes()
    require(digest(xsd) == checksum, "Published schema hash changed")
    schema = ET.fromstring(xsd)
    report = audit[v] = {
        "commit": rev,
        "xml_sha256": digest(raw),
        "xsd_sha256": checksum,
        "schema": spec + v + "/XSD/DataModelNoIncludesAnnotated/SIF_Message.xsd",
        "samples": {},
    }
    for key, tree in [("B", group), ("C", external)]:
        values = tree.findall("CodeSet/Values/Value")
        report[key] = {
            "group": tree.get("code"),
            "sets": len(tree.findall("CodeSet")),
            "values": len(values),
            "absent_text": sum(e.find("Text") is None for e in values),
            "descriptions": sum(e.find("Description") is not None for e in values),
        }
    result = {}
    for slug, (title, name) in cfg["schemes"].items():
        sets = [s for s in group.findall("CodeSet") if s.findtext("ID") == title]
        require(len(sets) == 1 and group.get("code") == "AUCodeSets", title)
        s = sets[0]
        rows = []
        for e in s.findall("Values/Value"):
            require(
                all(c.tag in ("Code", "Text") for c in e), "Unreviewed value structure"
            )
            rows.append((field(e, "Code"), field(e, "Text", True)))
        require(
            rows and len({c for c, t in rows}) == len(rows), "Empty or duplicate codes"
        )
        enums = schema.findall(
            f'{{*}}simpleType[@name="{name}"]/{{*}}restriction/{{*}}enumeration'
        )
        published = [
            (e.get("value"), e.findtext("{*}annotation/{*}documentation"))
            for e in enums
        ]
        require(
            rows == published,
            f"{v} {slug} source/XSD disagreement: {len(rows)}, {len(published)}, {list(zip(rows, published))[:1]}",
        )
        report["samples"][slug] = {
            "rows": len(rows),
            "missing_text": [c for c, t in rows if t is None],
            "lengths": dict(Counter(len(c) for c, t in rows)),
            "ordered_xsd_match": True,
            "intro_xml": ET.tostring(
                s.find("Intro"), encoding="unicode", with_tail=False
            ),
        }
        lines[v, slug] = [e.sourceline for e in s.findall("Values/Value")]
        result[slug] = rows
    return result


data = {v: inventory(v, *args) for v, args in cfg["releases"].items()}
for slug, rows in data[version].items():
    old = dict(data["3.6.2"][slug])
    now = dict(rows)
    audit[version]["samples"][slug]["delta"] = {
        "added": len(now.keys() - old.keys()),
        "removed": len(old.keys() - now.keys()),
        "changed_text": sum(now[c] != old[c] for c in old.keys() & now.keys()),
    }
Path("reports/source-check.json").write_text(
    json.dumps(audit, ensure_ascii=False, indent=2) + "\n"
)


def graph():
    g = Graph()
    g.bind("sifx", ns)
    return g


def en(text):
    return Literal(text, lang="en")


rev = audit[version]["commit"]
blob = "https://github.com/nsip/specgen_input_au/blob/" + rev + "/"
source = URIRef(blob + fragment)
release = URIRef(spec + version + "/")
xsd = URIRef(audit[version]["schema"])
log = URIRef(blob + "02_Introduction/custom/ChangeLog-Datamodel.xml#L57")
activity = URIRef(root + "extract")
p = graph()
p.add((activity, RDF.type, PROV.Activity))
p.add(
    (
        activity,
        D.title,
        en(
            "Unofficial experimental SpecGen XML to SKOS extraction and DataModel comparison"
        ),
    )
)
for path in ["scripts/extract.py", "config/pilot.json"]:
    resource = URIRef(base + path)
    p.add((activity, PROV.used, resource))
    p.add((resource, ns.sha256, Literal(digest(Path(path).read_bytes()))))
for entity in [source, xsd, log]:
    p.add((activity, PROV.used, entity))
    p.add((entity, RDF.type, PROV.Entity))
p.add((source, ns.sha256, Literal(audit[version]["xml_sha256"])))
p.add((source, D.identifier, Literal(rev)))
p.add(
    (
        source,
        D.rights,
        en(
            "NSIP SpecGen input. No standalone repository licence located. See SIF-AU section 1.4 and third-party terms."
        ),
    )
)
p.add((xsd, ns.sha256, Literal(audit[version]["xsd_sha256"])))
p.add((xsd, D.license, URIRef("https://www.apache.org/licenses/LICENSE-2.0")))
p.add(
    (
        release,
        D.rights,
        en(
            "Access 4 Learning Community / SIF Association. Human-readable specification CC BY-SA 4.0. Machine-readable specification artefacts Apache 2.0."
        ),
    )
)
p.add((release, D.license, URIRef("https://creativecommons.org/licenses/by-sa/4.0/")))
for slug, rows in data[version].items():
    scheme = URIRef(root + "scheme/" + slug)
    g = graph()
    g.add((scheme, RDF.type, SKOS.ConceptScheme))
    g.add((scheme, SKOS.prefLabel, en(cfg["schemes"][slug][0])))
    g.add((scheme, D.isVersionOf, URIRef(base + "scheme/" + slug)))
    g.add((scheme, D.source, release))
    g.add((scheme, D.source, source))
    g.add(
        (
            scheme,
            D.rights,
            en(
                "Unofficial experimental derivative of SIF-AU 3.6.4, Access 4 Learning Community / SIF Association and NSIP. See accompanying provenance for rights and sources."
            ),
        )
    )
    g.add((scheme, PROV.wasGeneratedBy, activity))
    g.add((scheme, PROV.wasDerivedFrom, source))
    p.add((scheme, PROV.wasDerivedFrom, source))
    p.add((scheme, ns.xsdType, Literal(cfg["schemes"][slug][1])))
    p.add((scheme, ns.introXML, Literal(audit[version]["samples"][slug]["intro_xml"])))
    if slug == "ac-strand":
        g.add((scheme, D.source, URIRef("http://vocabulary.esa.edu.au/framework/")))
        p.add(
            (
                scheme,
                D.provenance,
                en(
                    "Education Services Australia, Australian Education Vocabularies framework, extended in SIF. Source edition unspecified."
                ),
            )
        )
    if slug == "ascl":
        g.add(
            (
                scheme,
                D.source,
                URIRef(
                    "http://www.abs.gov.au/AUSSTATS/abs@.nsf/DetailsPage/1267.02016?OpenDocument"
                ),
            )
        )
        g.add((scheme, D.source, log))
        p.add(
            (
                scheme,
                D.provenance,
                en(
                    "Australian Bureau of Statistics, ASCL 2016 and 2025 as reported by SIF-AU. Edition groups follow the change log and release comparison. No direct ABS equivalence verified."
                ),
            )
        )
    previous = dict(data["3.6.2"][slug])
    for pos, (code, label) in enumerate(rows, 1):
        concept = URIRef(base + "concept/" + slug + "/c-" + quote(code, safe=""))
        g.add((concept, RDF.type, SKOS.Concept))
        g.add(
            (
                concept,
                PROV.wasDerivedFrom,
                URIRef(f"{source}#L{lines[version, slug][pos - 1]}"),
            )
        )
        g.add((concept, SKOS.inScheme, scheme))
        g.add((concept, SKOS.notation, Literal(code)))
        g.add((concept, ns.sourcePosition, Literal(pos)))
        if label is not None:
            g.add((concept, SKOS.prefLabel, en(label)))
        if slug == "ascl":
            g.add(
                (
                    concept,
                    ns.sourceEdition,
                    Literal("2016" if code in previous else "2025"),
                )
            )
        if slug == "ac-strand" and code in ("ReligousStudies", "Other"):
            g.add((concept, ns.sifAddition, Literal(True)))
    out = Path("extracted", slug + ".ttl")
    g.serialize(out, format="turtle")
    check = Graph().parse(out)
    require(set(check) == set(g), "Turtle round-trip mismatch")
    recovered = sorted(
        (
            check.value(c, ns.sourcePosition, any=False).toPython(),
            str(check.value(c, SKOS.notation, any=False)),
            check.value(c, SKOS.prefLabel, any=False),
        )
        for c in check.subjects(SKOS.inScheme, scheme)
    )
    require(
        recovered
        == [
            (i, c, en(t) if t is not None else None) for i, (c, t) in enumerate(rows, 1)
        ],
        "Concept fidelity failure",
    )
p.serialize("provenance/extraction.ttl", format="turtle")
require(
    set(Graph().parse("provenance/extraction.ttl")) == set(p),
    "Provenance round-trip mismatch",
)
