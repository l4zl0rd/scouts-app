import json
from pathlib import Path


FACTS_PATH = Path(__file__).parent / "data" / "facts.json"


def load_facts(path=FACTS_PATH):
    return json.loads(path.read_text(encoding="utf-8"))


def find_fact(facts, fact_id):
    """Return the fact with this id, or None if it doesn't exist."""
    return next((item for item in facts if item["id"] == fact_id), None)