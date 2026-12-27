"""Create an offline, read-only view of the current proposal records."""

import json
from html import escape
from pathlib import Path

root = Path("editorial")
rows = json.loads((root / "review.json").read_text())
books = json.loads((root / "evidence/ascl.json").read_text())
page = [
    """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>SIF-AU · Definition review</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#17363c;background:#f3f5f3;font:16px/1.55 system-ui}header{background:#123b44;color:white;padding:30px 5vw}main,header>div{max-width:1040px;margin:auto}h1{font:normal 38px Georgia;margin:.3em 0}header b{font-size:12px;letter-spacing:.13em;color:#a2ded1}
main{padding:0 16px}nav{display:flex;gap:9px;align-items:center;flex-wrap:wrap;padding:17px 0;position:sticky;top:0;background:#f3f5f3;z-index:1}
input,select{padding:10px;font:inherit;max-width:100%;border:1px solid #a9bbb9;background:white;border-radius:6px}input{flex:1;min-width:140px}
article{background:white;border:1px solid #d4dfdc;padding:17px 22px;margin-bottom:12px;border-radius:9px}h2{font-size:19px;margin:7px 0}p{margin:6px 0}small,summary{font-size:14px;color:#49646a}summary{cursor:pointer;color:#006558}code{background:#edf1f2;padding:2px 6px;border-radius:4px;overflow-wrap:anywhere}
a{color:#02685e}em{color:#92431a;font-style:normal}details{margin-top:10px;overflow-wrap:anywhere;font-size:14px}details div{margin-top:7px}details a{display:inline-block;margin-right:15px}output{font-weight:bold}footer{padding:20px}
</style>
<header><div><b>SIF-AU &nbsp; / &nbsp; 3.6.4 &nbsp; · &nbsp; ENGLISH</b><h1>Definition review</h1>
OpenAI Codex · Unofficial proposals awaiting human review</div></header>
<main><nav><input type="search" id="q" aria-label="Search" placeholder="Search labels, codes or wording">
<select id="scheme" aria-label="Scheme"><option value="">All schemes</option><option value="accompaniment">Accompaniment</option><option value="ac-strand">ACStrand</option><option value="ascl">ASCL</option></select>
<select id="state" aria-label="Review filter"><option value="">All decisions</option><option>withheld</option><option>tentative</option><option>synthesis</option><option>adaptation</option><option>scheme summaries</option><option>workbook differences</option></select><output id="total"></output></nav>"""
]
for r in rows:
    code = r["code"]
    scheme = r["scheme"]
    header = {
        "accompaniment": "Accompaniment",
        "ac-strand": "ACStrand",
        "ascl": "ASCL",
    }[scheme]
    flags = [r["status"], r["method"]]
    if code == "@scheme":
        flags.append("scheme summaries")
    if any(
        "workbook" in s.lower() or "group headings" in s.lower() for s in r["issues"]
    ):
        flags.append("workbook differences")
    page.append(f"""<article data-s="{scheme}" data-f="{escape("|".join(flags))}"><small>{header} {r["edition"]} &nbsp; · &nbsp; {r["method"]} &nbsp; · &nbsp; {r["status"]}</small>
<h2><code>{escape(code)}</code> {escape(r["label"] or "No source label")}</h2><p>{escape(r["definition"] or "Definition withheld")}</p>
<details><summary>Evidence and rationale</summary><div>{escape(r["reason"])}</div>""")
    for s in r["issues"]:
        page.append("<p><em>" + escape(s) + "</em></p>")
    if r["edition"] == "2025":
        for b in books:
            for tab, n, label, group in b["records"].get(code, []):
                context = f" · {group[1]} (row {group[2]})" if group else ""
                page.append(
                    "<p>"
                    + escape(f"{b['filename']} · {tab} row {n} · {label}{context}")
                    + "</p>"
                )
    for url in dict.fromkeys([r["source"]] + r["evidence"]):
        if url.startswith(("urn:", "https://example.org/")):
            continue
        title = "Source XML" if url == r["source"] else url.split("/")[-1]
        page.append(f'<a href="{escape(url)}">{escape(title)}</a>')
    page.append(
        f"""<div>{escape(r["concept"])}</div><div>VocPub {r["requirement"]} · {r["validation"]} · {escape(r["proposal"])}</div></details></article>"""
    )
page.append("""<footer><a href="provenance.ttl">PROV-O evidence</a> · <a href="summary.json">Validation totals</a></footer></main>
<script>
const entries=Array.from(document.querySelectorAll("article"),e=>[e,e.textContent.toLowerCase()]);
const [search,scheme,state,total]=["q","scheme","state","total"].map(id=>document.getElementById(id));
function update(){let n=0;for(const [el,t] of entries){
el.hidden=!!((scheme.value&&scheme.value!==el.dataset.s)||(state.value&&!el.dataset.f.split("|").includes(state.value))||!t.includes(search.value.trim().toLowerCase()));
if(!el.hidden)n++}total.textContent=n+" / "+entries.length}
for(const el of [search,scheme,state])el.oninput=()=>{update();window.scrollTo(0,0)};update()
</script></html>""")
(root / "index.html").write_text("\n".join(page))
