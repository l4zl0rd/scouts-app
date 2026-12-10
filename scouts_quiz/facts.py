#!/usr/bin/env python3

import random
import json
from pathlib import Path

MY_FILE = Path(__file__).resolve()
MY_DIR = MY_FILE.parent
FACTS_FILE = MY_DIR / "data" / "facts.jsonl"


def load_cache():
    """ Load facts into cache, avoid rereading file """
    d = {}
    with open(FACTS_FILE, mode='r', encoding='utf-8') as f:
        for line in f:
            j = json.loads(line)
            id = j["id"]
            d[id] = j
    return d


# Load cache on program startup
facts_cache = load_cache()


def get_fact(fact_id: str):
    fact = facts_cache.get(fact_id)

    if fact is None:
        return None

    return fact.get("question_hu"), fact.get("answer_hu")


def get_question(fact_id: str):
    
    fact = facts_cache.get(fact_id)

    if fact is None:
        return None

    question_type = fact.get("question_type")
    question = fact.get("question_hu")
    answer = fact.get("answer_hu")

    result = [question_type, question, answer]

    if question_type in ("MC", "SA"):
        result.extend([
            fact.get("distractor_1_hu"),
            fact.get("distractor_2_hu"),
            fact.get("distractor_3_hu")
        ])

    return result


def get_random_fact_id(exam: str, buckets: dict) -> str:
    candidates = []

    for fact_id, fact in facts_cache.items():
        if fact.get("exam") != exam:
            continue

        bucket = buckets.get(fact_id, 0)
        bucket = min(max(bucket, 0), 4)

        weight = 1 / (2 ** bucket)
        candidates.append((fact_id, weight))

    if not candidates:
        return None

    return random.choices(
        [item[0] for item in candidates],
        weights=[item[1] for item in candidates],
        k=1
    )[0]


def get_exam_from_id(fact_id: str):
    fact = facts_cache.get(fact_id)

    if fact is None:
        return None

    return fact.get("exam")


def seperate_choices(choices):
    seperated_choices = []
    for item in choices:
        seperated_choices.extend(item.split("; "))
    return seperated_choices


if __name__ == "__main__":
    #print(get_random_fact_id("ŐV"))
    pass