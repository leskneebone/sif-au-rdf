"""Capture both local ASCL structures for reproducible, read-only comparison."""

import hashlib
import json
from collections import defaultdict
from pathlib import Path

from openpyxl import load_workbook


def capture(path):
    book = load_workbook(path, read_only=True, data_only=True)
    title = book["Contents"]["A2"].value
    assert "(2025)" in title
    records = defaultdict(list)
    for tab, offset in [("Table 1.4", 6), ("Table 2", 0)]:
        group = None
        for row in book[tab].rows:
            cell = row[offset]
            if not isinstance(cell.value, int):
                continue
            if offset and row[4].value:
                group = [row[4].value, row[5].value, row[4].row]
            code = str(cell.value)
            if len(code) < 8:
                assert cell.number_format == "00000000"
                code = code.zfill(8)
            records[code].append([tab, cell.row, row[offset + 1].value, group])
    return {
        "title": title,
        "filename": path.name,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "copyright": "Commonwealth of Australia",
        "records": records,
    }


if __name__ == "__main__":
    inputs = [
        capture(Path.home() / "Downloads" / name)
        for name in ("2025 ASCL structure 1.0.xlsx", "ASCL structure.xlsx")
    ]
    assert len(inputs[0]["records"]) == 557
    Path("editorial/evidence/ascl.json").write_text(
        json.dumps(inputs, ensure_ascii=False, indent=1) + "\n"
    )
