#!/usr/bin/env python3

import random
import json


def get_fact(fact_id: str):
    with open("data/facts.jsonl", mode='r', encoding='utf-8') as f:
        for line in f.readlines():
            j = json.loads(line)
            if j.get("id") == fact_id:
                return j.get("question_hu"), j.get("answer_hu")


def get_question(fact_id: str):
    with open("data/facts.jsonl", mode='r', encoding='utf-8') as f:
            for line in f.readlines():
                j = json.loads(line)
                if j.get("id") == fact_id:
                    question = [j.get("question_hu")]
                    answer = [j.get("answer_hu")]
                    question_type = [j.get("question_type")]
                    if question_type == ["MC"] or question_type == ["SA"]:
                        distractors = [j.get("distractor_1_hu"),j.get("distractor_2_hu"),j.get("distractor_3_hu")]
                    else:
                        distractors = []
                    return question_type + question + answer + distractors
    return None


def get_random_fact_id(exam: str, buckets: dict):
    selected = None
    total_weight = 0

    with open("data/facts.jsonl", mode='r', encoding='utf-8') as f:
        for line in f:
            j = json.loads(line)

            if j.get("exam") != exam:
                continue
            
            fact_id = j.get("id")
            bucket = buckets.get(fact_id, 0)
            weight = 1 / (2 ** bucket)

            total_weight += weight

            if random.random() < weight / total_weight:
                selected = fact_id
    # if selected == None:  # need this or else App complains with 'NoneType' object has no attribute 'get'
    #     return None
    return selected


def get_exam_from_id(fact_id: str):
    with open("data/facts.jsonl", mode='r', encoding='utf-8') as f:
        for line in f.readlines():
            j = json.loads(line)
            if j.get("id") == fact_id:
                return j.get("exam")


def seperate_choices(choices):
    seperated_choices = []
    for item in choices:
        seperated_choices.extend(item.split("; "))
    return seperated_choices


if __name__ == "__main__":
    #print(get_random_fact_id("ŐV"))
    pass