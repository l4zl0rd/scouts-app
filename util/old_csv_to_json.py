#!/user/bin/env python3.13
"""
Turns the fact spreadsheet (CSV) into scout_study/data/facts.json. AI written. 

Usage:
./csv_to_json.py [source.csv] [dest.json]

TODO:
- add shebang, determine python version compatibility 3.13.2
- if __name__ == "__main__" so it can be sourced
- add a main function for above
- add input sanitization (check if file exist, source is CSV rather then just
  throw an execption)
- some tests: normalize(), input_validation(), make sure its really a csv
"""


import csv
import json
import sys
import unicodedata

REQUIRED = [
    "id",
    "exam",
    "topic",
    "question_hu",
    "answer_hu",
    "question_en",
]

DISTRACTOR_COLUMNS = [
    "distractor_1_hu",
    "distractor_2_hu",
    "distractor_3_hu",
]


def normalize(value):
    """Normalize text for comparison, ignoring accents and capitalization."""
    normalized = unicodedata.normalize("NFD", value)
    without_accents = "".join(
        char for char in normalized
        if unicodedata.category(char) != "Mn"
    )
    return without_accents.casefold()


def main(source, target):

    with open(source, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        missing = [
            c for c in REQUIRED + DISTRACTOR_COLUMNS
            if c not in header
        ]

        if missing:
            cols = ", ".join(missing)
            sys.exit(f"Missing columns: {cols}. Check the header row.")

        facts = []

        for line, row in enumerate(reader, start=2):
            row = {k: (v or "").strip() for k, v in row.items() if k}

            if not any(row.values()):
                continue

            empty = [c for c in REQUIRED if not row[c]]
            if empty:
                name = row["id"] or "no id"
                sys.exit(f"Row {line} ({name}): empty {', '.join(empty)}")

            distractors = [row[c] for c in DISTRACTOR_COLUMNS]

            # Allow all three distractors to be blank while we work.
            # However, reject a partially completed set.
            if any(distractors) and not all(distractors):
                sys.exit(
                    f"Row {line} ({row['id']}): fill in all three "
                    "distractor columns, or leave all three blank."
                )

            if all(distractors):
                answers = [row["answer_hu"]] + distractors
                normalized = [normalize(answer) for answer in answers]

                if len(set(normalized)) != 4:
                    sys.exit(
                        f"Row {line} ({row['id']}): the correct answer "
                        "and distractors must all be different."
                    )

            facts.append(row)

    ids = [fact["id"] for fact in facts]
    repeated = sorted({i for i in ids if ids.count(i) > 1})

    if repeated:
        sys.exit(f"Repeated ids: {', '.join(repeated)}")

    with open(target, "w", encoding="utf-8") as f:
        json.dump(facts, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Wrote {len(facts)} facts to {target}")


if __name__ == '__main__':
    source, target = sys.argv[1], sys.argv[2]
    main(source, target)