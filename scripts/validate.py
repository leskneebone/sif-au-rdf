"""Retain the full pySHACL result graph, including warnings."""

from collections import Counter
from pathlib import Path

from pyshacl import validate
from rdflib.namespace import SH

for path in sorted(Path("extracted").glob("*.ttl")):
    conforms, report, _ = validate(
        str(path), shacl_graph="sources/vocpub-5.1.ttl", advanced=True
    )
    report.serialize("reports/" + path.stem + ".vocpub.ttl", format="turtle")
    print(
        path,
        conforms,
        Counter(
            (
                str(level).split("#")[-1],
                str(report.value(r, SH.sourceShape)).split("/")[-1]
                if not str(report.value(r, SH.sourceShape)).startswith("n")
                else "anonymous",
            )
            for r, level in report.subject_objects(SH.resultSeverity)
        ),
    )
