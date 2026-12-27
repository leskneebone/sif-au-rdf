"""Validate and materialise the pinned VocPub Definition Skill from Git."""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

from pyshacl import validate
from rdflib.namespace import SH

profile = Path("../SkillPub")
source = Path.home() / "Projects/Kurrawong/semantic-background"
lock = json.loads(Path("config/definition-skill.json").read_text())
pin = lock["revision"]
pkg = "resources/skills/vocpub-definition"
out = Path("editorial/skillpub")


def sha(data):
    return hashlib.sha256(data).hexdigest()


report = {
    "profile": subprocess.check_output(
        ["git", "-C", profile, "rev-parse", "HEAD"], text=True
    ).strip()
}
for f in ("validator.ttl", "specification.html", "tests/check_package.py"):
    report[f] = sha((profile / f).read_bytes())
target = Path("sources/definition/vocpub-definition")
target.mkdir(parents=True, exist_ok=True)
report["revision"] = pin
for name in ("SKILL.md", "metadata.ttl"):
    data = subprocess.check_output(
        ["git", "-C", source, "show", pin + ":" + pkg + "/" + name]
    )
    if sha(data) != lock[name]:
        raise ValueError("Unexpected bytes for " + name)
    (target / name).write_bytes(data)
    report[name] = sha(data)
check = subprocess.run(
    [sys.executable, profile / "tests/check_package.py", target],
    text=True,
    capture_output=True,
    check=True,
)
ok, results, _ = validate(
    str(target / "metadata.ttl"),
    shacl_graph=str(profile / "validator.ttl"),
    advanced=True,
)
results.serialize(out / "pinned.ttl", format="turtle")
report.update(
    discovery=check.stdout.strip(),
    conforms=ok,
    results=len(list(results.objects(None, SH.result))),
)
(out / "checks.json").write_text(json.dumps(report, indent=2) + "\n")
print(report)
if not ok:
    raise ValueError("Skill metadata validation failed")
