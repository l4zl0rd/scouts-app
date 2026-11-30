"""Turn the fact spreadsheet (CSV) into scout_study/data/facts.json."""
import csv
import json
import sys

REQUIRED = ["id", "exam", "topic", "question_hu", "answer_hu", "question_en"]

source, target = sys.argv[1], sys.argv[2]

# utf-8-sig also reads Excel's CSV UTF-8 files, which start with
# an invisible marker
with open(source, encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    header = reader.fieldnames or []
    missing = [c for c in REQUIRED if c not in header]
    if missing:
        cols = ", ".join(missing)
        sys.exit(f"Missing columns: {cols}. Check the header row.")

    facts = []
    for line, row in enumerate(reader, start=2):  # 1 is the header
        row = {k: (v or "").strip() for k, v in row.items() if k}
        if not any(row.values()):
            continue  # skip empty rows at the bottom of the sheet

        empty = [c for c in REQUIRED if not row[c]]
        if empty:
            name = row["id"] or "no id"
            sys.exit(f"Row {line} ({name}): empty {', '.join(empty)}")

        facts.append(row)

ids = [f["id"] for f in facts]
repeated = sorted({i for i in ids if ids.count(i) > 1})
if repeated:
    sys.exit(f"Repeated ids: {', '.join(repeated)}")

with open(target, "w", encoding="utf-8") as f:
    json.dump(facts, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"Wrote {len(facts)} facts to {target}")