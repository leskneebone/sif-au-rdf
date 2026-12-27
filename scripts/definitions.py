"""Rebuild review drafts and proposal-level provenance without editing extraction outputs."""

import hashlib
import json
import platform
from collections import Counter
from datetime import UTC, datetime
from importlib.metadata import version as package_version
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Namespace
from rdflib import Literal as L
from rdflib import URIRef as U
from rdflib.namespace import DCTERMS as D
from rdflib.namespace import PROV, RDF, RDFS, SH, SKOS, XSD

out = Path("editorial")
cfg = json.loads(Path("config/pilot.json").read_text())
base = cfg["base"]
sx = Namespace(base + "terms/")
schema = Namespace("https://schema.org/")
rev = cfg["releases"]["3.6.4"][0]
xml = "https://github.com/nsip/specgen_input_au/blob/" + rev + "/"
codes = xml + "80_BackMatter/Custom/DataModel-CodeSets-Custom.xml"
common = xml + "80_BackMatter/Custom/DataModel-CommonTypes-Custom.xml"
contexts = {
    "accompaniment": [codes + "#L17-L25", common + "#L545-L594"],
    "ac-strand": [
        codes + "#L8231-L8303",
        xml + "06_DataModel/Custom/Common/TeachingGroup.xml#L183-L189",
    ],
    "ascl": [
        codes + "#L4442-L4449",
        xml + "02_Introduction/custom/ChangeLog-Datamodel.xml#L57",
        common + "#L7057-L7062",
        common + "#L7431-L7436",
    ],
}
lock = json.loads(Path("config/definition-skill.json").read_text())
skill = lock["revision"]
pkg = Path("sources/definition/vocpub-definition")
for name in ["SKILL.md", "metadata.ttl"]:
    if hashlib.sha256((pkg / name).read_bytes()).hexdigest() != lock[name]:
        raise ValueError("Rebuild the pinned package with scripts/check_skill.py")
skill_graph = Graph().parse(pkg / "metadata.ttl")
plan = U("https://linked.data.gov.au/def/vocpub/skill/definition")
doc = U(
    "https://github.com/Kurrawong/semantic-background/blob/"
    + skill
    + "/resources/skills/vocpub-definition/SKILL.md"
)
spec = "https://linked.data.gov.au/def/vocpub/spec/5.9"
agent = U("http://www.wikidata.org/entity/Q138940795")
package_base = U(str(plan) + "/")
metadata = U(str(doc).replace("SKILL.md", "metadata.ttl"))
start = datetime.now(UTC)
root = Namespace(base + "review/" + start.strftime("%Y%m%dT%H%M%S%fZ") + "/")
run = root.run
p = Graph()
for k, v in [("review", root), ("sifx", sx), ("schema", schema)]:
    p.bind(k, v)


def emit(s, **terms):
    for k, v in terms.items():
        prefix, key = k.split("_", 1)
        pred = {"d": D, "prov": PROV, "rdf": RDF, "x": sx, "s": schema, "r": RDFS}[
            prefix
        ][key]
        for val in v if isinstance(v, list) else [v]:
            if val is not None:
                p.add((s, pred, val if isinstance(val, (U, L)) else L(val)))


def en(t):
    return L(t, lang="en")


def digest(f):
    return hashlib.sha256(Path(f).read_bytes()).hexdigest()


def used(path, url=None):
    n = U(url or base + str(path))
    emit(n, rdf_type=PROV.Entity, x_sha256=digest(path), d_identifier=str(path))
    emit(run, prov_used=n)
    return n


emit(
    run,
    rdf_type=PROV.Activity,
    prov_startedAtTime=L(start),
    prov_qualifiedAssociation=root.association,
    prov_wasAssociatedWith=agent,
    prov_used=[doc, metadata],
    x_runtime=f"{platform.system()} {platform.release()} {platform.machine()}, Python {platform.python_version()}, RDFLib {package_version('rdflib')}, pySHACL {package_version('pyshacl')}",
    x_clientVersion="Unknown",
    x_model="Exact model revision unknown",
    x_configuration="English review, SIF-AU 3.6.4 pilot, VocPub 5.1 and 5.9. Model settings unknown.",
    d_description=en(
        "Codex-assisted English definition proposals for the SIF-AU 3.6.4 pilot. Times record the local build. No editorial acceptance or publication."
    ),
)
emit(
    root.association,
    rdf_type=PROV.Association,
    prov_agent=agent,
    prov_hadPlan=plan,
    prov_hadRole=root.authorRole,
)
emit(
    root.authorRole,
    rdf_type=PROV.Role,
    r_label=en("Definition proposal author and evidence reviewer"),
)
emit(
    agent,
    rdf_type=[PROV.SoftwareAgent, schema.SoftwareApplication],
    s_name="OpenAI Codex",
    r_label=en("OpenAI Codex"),
)
emit(
    plan,
    rdf_type=PROV.Plan,
    s_version=skill_graph.value(plan, schema.version),
    s_name=skill_graph.value(plan, schema.name),
    s_creator=skill_graph.value(plan, schema.creator),
    s_publisher=skill_graph.value(plan, schema.publisher),
    d_source=metadata,
    s_encoding=doc,
    x_skillPackageBase=package_base,
    r_label=en("VocPub Definition Skill (proposed plan IRI)"),
)
skill_agents = [
    skill_graph.value(plan, prop, any=False)
    for prop in (schema.creator, schema.publisher)
]
for entity in skill_agents:
    for triple in skill_graph.triples((entity, None, None)):
        p.add(triple)
emit(
    metadata,
    d_identifier=skill,
    x_sha256=lock["metadata.ttl"],
)
emit(
    doc,
    d_identifier=skill,
    x_sha256=lock["SKILL.md"],
)
for f in [
    "scripts/definitions.py",
    "config/definition-skill.json",
    "scripts/ascl_evidence.py",
    "config/pilot.json",
    "editorial/wording.json",
    "provenance/extraction.ttl",
    "editorial/evidence/ascl.json",
]:
    used(f)
vfiles = {"5.1": "sources/vocpub-5.1.ttl", "5.9": "sources/definition/current.ttl"}
for (v, f), sha in zip(
    vfiles.items(),
    [
        "9abe03b755d66446b751dc5e38884db6e47af83ee415fab17ecb4ba8ab302ec9",
        "98d61d950c43786444fdd5453221ce02fdc4378bd86eedfe5731c2282f226820",
    ],
):
    if digest(f) != sha:
        raise ValueError("Validator changed")
    used(f)
used("sources/definition/vocpub.html", spec)
access = L("2026-12-27", datatype=XSD.date)
emit(U(spec), x_accessed=access)
words = json.loads((out / "wording.json").read_text())
books = json.loads((out / "evidence/ascl.json").read_text())
for book in books:
    book["id"] = U("urn:sha256:" + book["sha256"])
    emit(
        book["id"],
        rdf_type=PROV.Entity,
        d_title=book["title"],
        d_identifier=book["filename"],
        x_sha256=book["sha256"],
        d_rights="© Commonwealth of Australia. Review reuse conditions before publication.",
        x_accessed=access,
        prov_wasAttributedTo=U("https://linked.data.gov.au/org/abs"),
    )
    emit(run, prov_used=book["id"])
for link, reason in [
    (
        "http://vocabulary.esa.edu.au/framework/",
        "ESA framework endpoint unavailable. ACARA 8.4 gives contextual evidence only.",
    ),
    (
        "http://www.abs.gov.au/AUSSTATS/abs@.nsf/DetailsPage/1267.02016?OpenDocument",
        "Archived link unavailable. Used indexed ABS edition guidance and local 2025 structure instead.",
    ),
]:
    emit(U(link), x_attempted=access, r_comment=en(reason))
    emit(run, d_references=U(link))


def clean(t):
    return " ".join(t.split())


def workbook(code, refs, warnings):
    rows = []
    for book in books:
        rr = book["records"].get(code, [])
        rows.append(rr)
        for tab, n, text, grp in rr:
            locator = f"{tab} row {n}"
            ev = U(str(book["id"]) + "#" + tab.replace(" ", "") + "-row" + str(n))
            emit(
                ev,
                rdf_type=PROV.Entity,
                d_isPartOf=book["id"],
                d_identifier=locator,
                x_notation=code,
                x_cellText=text,
                x_groupEvidence=json.dumps(grp, ensure_ascii=False) if grp else None,
            )
            refs.append(ev)
    a, b = rows
    if len(a) != 1:
        raise ValueError(code)
    if len(b) == 1 and a[0][3] and b[0][3] and a[0][3][:2] != b[0][3][:2]:
        warnings.append(
            "Group headings differ between 2025 files. Verify the 1.0 grouping."
        )
    if len(b) != 1 or clean(b[0][2]) != clean(a[0][2]):
        warnings.append(
            "Other 2025 workbook has "
            + str(len(b))
            + " rows: "
            + str([r[2] for r in b])
            + ". Prefer 1.0 for SIF comparison. Verify revision."
        )
    return a[0]


def language(code, label, refs, warnings):
    year = "2016" if len(code) == 4 else "2025"
    guide = U(
        "https://www.abs.gov.au/statistics/classifications/australian-standard-classification-languages-ascl/"
        + year
    )
    emit(
        guide,
        x_accessed=access,
        d_description=en(
            "ABS ASCL "
            + year
            + " indexed guidance on classification structure, residual and supplementary codes. Direct site unavailable."
        ),
    )
    refs.append(guide)
    label = clean(label)
    group = None
    if year == "2025":
        _tab, _n, text, grp = workbook(code, refs, warnings)
        if text != labels[code]:
            warnings.append("Workbook 1.0 literal differs: " + repr(text))
        if clean(text).replace("-", " ") != label.replace("-", " "):
            return (
                None,
                "insufficient evidence",
                "Resolve the letter mismatch between SIF and ABS before assigning meaning.",
            )
        if grp:
            if not code.startswith(str(grp[0])):
                warnings.append("Group prefix conflict. Do not infer parentage.")
            else:
                group = clean(grp[1])
    if code in ("0000", "00000000"):
        return (
            "A language response was supplied, but it gives too little information to assign a language category.",
            "synthesis",
            "Distinguishes inadequate detail from no response.",
        )
    if code in ("0002", "00000002"):
        return (
            "No language response was provided.",
            "synthesis",
            "The language was not reported.",
        )
    if label.lower().endswith(", nfd"):
        return (
            f"A response identifiable as “{label[:-5]}” but too general to assign a more specific category in ASCL {year}.",
            "adaptation",
            "Applies the ABS rule for not further defined responses to the named category.",
        )
    if label.lower().endswith(", nec"):
        return (
            f"A language within “{label[:-5]}” that has no separate entry in ASCL {year}.",
            "adaptation",
            "Applies the ABS residual category rule. The language can be identified.",
        )
    if "so described" in label.lower():
        return (
            f"A response reported as “{label.split(',')[0]}” without identification of a specific language.",
            "tentative",
            "Preserves the wording of the response. Check coding boundaries.",
        )
    if label == "Invented Languages":
        return (
            "A response identifying a language deliberately constructed for communication.",
            "tentative",
            "The label suggests constructed languages. Check inclusion criteria.",
        )
    if year == "2016":
        for width in [3, 2, 1]:
            key = code[:width].ljust(4, "0")
            if labels.get(key, "").lower().endswith(", nfd"):
                group = clean(labels[key])[:-5]
                refs.append(lines[key])
                warnings.append(
                    "Grouping inferred from a shared prefix and supplementary label. Confirm in the 2016 structure."
                )
                break
    if (
        not group
        or group == label
        or label.startswith("Other ")
        or label == "American Languages"
    ):
        return (
            None,
            "insufficient evidence",
            "Need the edition-specific inclusion criteria or a distinguishing group beyond the label.",
        )
    method = "tentative" if year == "2016" else "synthesis"
    return (
        f"A response identifying {label} within the “{group}” group of ASCL {year}.",
        method,
        "Defines a statistical response category, without making a linguistic ancestry claim.",
    )


def propose(slug, c, code, label, refs, warnings):
    if code == "@scheme":
        return (
            words[slug][code],
            "synthesis",
            "Additional scheme summary based on its scope and members. Outside concept requirement 2.3.01.",
        )
    if slug == "ascl":
        return language(code, label, refs, warnings)
    if slug == "accompaniment":
        if code == "I":
            warnings.append(
                "Independent is read as without an adult. Check travel with peers or siblings."
            )
        return (
            words[slug][code],
            ("tentative" if code == "I" else "synthesis"),
            "Uses the three alternatives and the direction-specific SchoolTravelType fields.",
        )
    page, definition = words[slug][code]
    if page:
        url = (
            "https://www.acara.edu.au/curriculum/foundation-year-10/learning-areas-subjects/"
            + ("the-arts" if page == "arts" else page)
        )
        ev = used("sources/definition/" + page + ".html", url)
        emit(
            ev,
            x_accessed=access,
            d_description=en(
                "ACARA Australian Curriculum 8.4 subject overview and subject list. Historical ESA edition unspecified."
            ),
        )
        refs.append(ev)
    else:
        warnings.append(
            "No preferred label. Meaning inferred from the SIF introduction and TeachingGroup description."
        )
    method = "tentative" if not page or code in "BCDGHIM" else "synthesis"
    return (
        definition,
        method,
        "Uses the SIF teaching group context. Subject distinctions beyond the overview need curriculum review."
        if page
        else "The SIF introduction names two extensions. No source label supplied.",
    )


def missing(report):
    return {
        report.value(r, SH.focusNode)
        for r in report.subjects(SH.resultPath, SKOS.definition)
        if (r, SH.sourceConstraintComponent, SH.MinCountConstraintComponent) in report
        and (
            r,
            SH.sourceShape,
            U("https://linked.data.gov.au/def/vocpub/validator/definition"),
        )
        in report
    }


summary = {}
review = []
for slug in cfg["schemes"]:
    raw = Path("extracted", slug + ".ttl")
    src = used(raw)
    report = Path("reports", slug + ".vocpub.ttl")
    old = used(report)
    g = Graph().parse(raw)
    scheme = g.value(None, RDF.type, SKOS.ConceptScheme, any=False)
    nodes = sorted(
        g.subjects(SKOS.inScheme, scheme),
        key=lambda n: int(g.value(n, sx.sourcePosition)),
    )
    focus = missing(Graph().parse(report))
    if focus != set(nodes + [scheme]) or any(g.triples((None, SKOS.definition, None))):
        raise ValueError("Reassess baseline")
    for node in nodes:
        if any(
            g.value(node, prop)
            for prop in (
                SKOS.note,
                SKOS.scopeNote,
                SKOS.exactMatch,
                SKOS.closeMatch,
                SKOS.broader,
                SKOS.narrower,
                SKOS.altLabel,
                D.source,
                RDFS.isDefinedBy,
                schema.citation,
                SKOS.historyNote,
            )
        ):
            raise ValueError(
                f"New local evidence for {node}. Review before regenerating."
            )
    labels = {
        str(g.value(n, SKOS.notation)): str(g.value(n, SKOS.prefLabel) or "")
        for n in nodes
    }
    lines = {
        str(g.value(n, SKOS.notation)): g.value(n, PROV.wasDerivedFrom) for n in nodes
    }
    add = Graph()
    add.bind("sifx", sx)
    add.bind("schema", schema)
    add.add((scheme, D.contributor, agent))
    add.add((scheme, schema.contributor, agent))
    add.add((scheme, D.references, plan))
    add.add((scheme, sx.skillPackageBase, package_base))
    add.add((scheme, RDFS.seeAlso, metadata))
    # Embed the review path so each standalone Turtle file identifies the plan.
    # The scheme's original generation activity remains intact.
    for subject in (
        agent,
        run,
        root.association,
        root.authorRole,
        plan,
        doc,
        metadata,
    ):
        for triple in p.triples((subject, None, None)):
            if subject != run or triple[1] != PROV.used or triple[2] in (doc, metadata):
                add.add(triple)
    add.add(
        (
            scheme,
            SKOS.historyNote,
            en(
                "OpenAI Codex proposed English definitions for this experimental RDF edition. Pending human review. Original SIF-AU authorship and publication are unchanged."
            ),
        )
    )
    add.add((scheme, sx.definitionReview, run))
    draft = root[slug]
    emit(
        draft,
        rdf_type=PROV.Entity,
        prov_wasGeneratedBy=run,
        prov_wasDerivedFrom=src,
        prov_wasAttributedTo=agent,
        s_about=scheme,
    )
    decisions = {}
    counts = Counter()
    for node in [scheme] + nodes:
        code = str(g.value(node, SKOS.notation) or "@scheme")
        label = str(g.value(node, SKOS.prefLabel) or "")
        refs = [src] + list(map(U, contexts[slug]))
        if code in lines:
            refs.append(lines[code])
        warnings = []
        text, method, reason = propose(slug, node, code, label, refs, warnings)
        req = "2.1.04" if node == scheme else "2.3.01"
        if node != scheme:
            counts[method] += 1
        proposal = root[slug + "/" + code.replace("@", "_")]
        decisions[node] = proposal
        for ref in refs:
            emit(run, prov_used=ref)
        emit(
            proposal,
            rdf_type=PROV.Entity,
            prov_wasGeneratedBy=run,
            prov_wasDerivedFrom=refs,
            prov_wasAttributedTo=agent,
            s_about=node,
            x_sourceLabel=g.value(node, SKOS.prefLabel),
            x_notation=code if node != scheme else None,
            x_targetLanguage="en",
            x_requirement=U(spec + "#" + req),
            x_sourceShape=U(
                "https://linked.data.gov.au/def/vocpub/validator/definition"
            ),
            x_sourceConstraint=SH.MinCountConstraintComponent,
            x_sourceEdition=g.value(node, sx.sourceEdition),
            x_sourceLine=lines.get(code),
            x_triggerReport=old,
            x_method=method,
            x_reviewStatus="pending" if text else "withheld",
            x_rationale=en(reason),
            x_issue=[en(z) for z in warnings],
            x_reuse=en(
                "Original draft wording. Preserve SIF-AU credit and review third-party terms before redistribution."
            ),
            x_targetProperty=SKOS.definition,
            x_proposedValue=en(text) if text else None,
        )
        if text:
            add.add((node, SKOS.definition, en(text)))
            emit(draft, d_hasPart=proposal)
        review.append(
            {
                "scheme": slug,
                "code": code,
                "label": label,
                "concept": str(node),
                "language": "en",
                "requirement": req,
                "definition": text,
                "method": method,
                "reason": reason,
                "issues": warnings,
                "evidence": [str(i) for i in refs],
                "source": str(lines[code]) if code in lines else contexts[slug][0],
                "edition": str(g.value(node, sx.sourceEdition) or ""),
                "validation": "definition supplied" if text else "still missing",
                "proposal": str(proposal),
                "status": "pending" if text else "withheld",
            }
        )
    result = g + add
    for folder, graph in [(out / "additions", add), (Path("vocabs"), result)]:
        folder.mkdir(exist_ok=True, parents=True)
        dest = folder / (slug + ".ttl")
        graph.serialize(dest, format="turtle")
        if set(Graph().parse(dest)) != set(graph):
            raise ValueError(dest)
        if graph is result:
            emit(draft, x_sha256=digest(dest), d_identifier=str(dest))
            # GitHub raw file links need real Turtle at the former public paths.
            mirror = Path("generated") / dest.name
            mirror.parent.mkdir(exist_ok=True)
            mirror.write_bytes(dest.read_bytes())
    stats = summary[slug] = {
        "concepts": len(nodes),
        "decisions": counts,
        "validation": {},
    }
    for version, file in vfiles.items():
        for stage, graph in [("baseline", g), ("draft", result)]:
            ok, rep, _ = validate(graph, shacl_graph=file, advanced=True)
            path = out / "validation" / f"{slug}-{stage}-{version}.ttl"
            rep.serialize(path, format="turtle")
            stats["validation"][version + " " + stage] = {
                "conforms": bool(ok),
                "severity": Counter(
                    str(l).split("#")[-1] for l in rep.objects(None, SH.resultSeverity)
                ),
                "definition_failures": len(missing(rep)),
            }
            expected = (
                focus
                if stage == "baseline"
                else {n for n in focus if not result.value(n, SKOS.definition)}
            )
            if missing(rep) != expected:
                raise ValueError((path, len(missing(rep)), len(expected)))
            rid = root[path.stem]
            emit(
                rid,
                rdf_type=SH.ValidationReport,
                d_identifier=str(path),
                x_sha256=digest(path),
                x_validator=U(base + file),
                s_about=src if stage == "baseline" else draft,
            )
            if stage == "draft":
                for n, pr in decisions.items():
                    emit(
                        pr,
                        x_validationReport=rid,
                        x_definitionCheck="missing" if n in expected else "passed",
                    )
    print(slug, stats, flush=True)
emit(run, prov_endedAtTime=L(datetime.now(UTC)))
p.serialize(out / "provenance.ttl", format="turtle")
if set(Graph().parse(out / "provenance.ttl")) != set(p):
    raise ValueError("provenance")
for name, data in [("review", review), ("summary", summary)]:
    (out / (name + ".json")).write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    )
