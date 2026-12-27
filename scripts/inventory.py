"""Index the release snapshot, cross-checking its named values against both fragments."""

import csv
import json
import subprocess
from pathlib import Path

from lxml import etree as E

rev = json.loads(Path("config/pilot.json").read_text())["releases"]["3.6.4"][0]


def read(path):
    return E.fromstring(
        subprocess.check_output(
            ["git", "-C", "../specgen_input_au", "show", rev + ":" + path]
        )
    )


def write(name, fields, rows):
    with open("reports/" + name + ".csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(fields.split())
        writer.writerows(rows)


def pairs(node):
    return [
        (e.findtext("{*}Code"), e.findtext("{*}Text"))
        for e in node.findall("{*}Values/{*}Value")
    ]


snapshot = read("SIF_DataModel.input.xml")
named = []
for appendix, kind in [("B", "CodeSets"), ("C", "ExternalCodeSets")]:
    group = read(f"80_BackMatter/Custom/DataModel-{kind}-Custom.xml")
    for s in group.findall("CodeSet"):
        title = s.findtext("ID")
        match = [
            m
            for m in snapshot.findall(".//{*}Grouping/{*}CodeSet")
            if m.getparent().get("code") == group.get("code")
            and m.findtext("{*}ID") == title
        ]
        if len(match) != 1 or pairs(match[0]) != pairs(s):
            raise ValueError(title)
        intro = s.find("Intro")
        codes = [c for c, t in pairs(s)]
        named.append(
            [
                appendix,
                group.get("code"),
                title,
                s.sourceline,
                len(codes),
                len(codes) - len(set(codes)),
                sum(t is None for c, t in pairs(s)),
                len(s.findall("Values/Value/Description")),
                " ".join("".join(intro.itertext()).split())
                if intro is not None
                else "",
            ]
        )
write(
    "named",
    "appendix group id fragment_line values repeated_codes missing_text descriptions intro_for_search",
    named,
)

inline = []
refs = []
for owner in snapshot.xpath(
    '//*[local-name()="DataObject" or local-name()="CommonElement"]'
):
    last = ""
    for item in owner.findall(".//{*}Item"):
        last = item.findtext("{*}Element", last)
        context = [
            E.QName(owner).localname,
            owner.get("name"),
            last,
            item.findtext("{*}Attribute"),
        ]
        for t in item.findall(".//{*}Type"):
            if t.get("ref") in ("CodeSets", "ExternalCodeSets"):
                refs.append(context + [t.sourceline, t.get("ref"), t.get("name")])
        for vals in item.findall(".//{*}Values"):
            codes = [v.findtext("{*}Code") for v in vals.findall("{*}Value")]
            inline.append(
                context
                + [
                    vals.sourceline,
                    E.QName(vals.getparent()).localname,
                    len(codes),
                    json.dumps(codes, ensure_ascii=False),
                ]
            )
header = "kind owner preceding_or_current_element attribute snapshot_line "
write("inline", header + "parent count codes_json", inline)
write("references", header + "ref type", refs)
print(len(named), len(inline), len(refs))
