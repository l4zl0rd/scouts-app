#!/usr/bin/env python3

import random
import json


def get_fact(fact_id: str):
    with open("data/facts.jsonl", mode='r', encoding='utf-8') as f:
        for line in f.readlines():
            j = json.loads(line)
            if j.get("id") == fact_id:
                return j.get("question_hu"), j.get("answer_hu")


def get_fact_distractors_question_type(fact_id: str):
    with open("data/facts.jsonl", mode='r', encoding='utf-8') as f:
            for line in f.readlines():
                j = json.loads(line)
                if j.get("id") == fact_id:
                    fact = [j.get("question_hu"), j.get("answer_hu")]
                    distractors = [j.get("distractor_1_hu"),j.get("distractor_2_hu"),j.get("distractor_3_hu")]
                    question_type = [j.get("question_type")]
                    return fact + distractors + question_type
    return None


def get_random_fact_id(exam: str):
    selected = None
    count = 0

    with open("data/facts.jsonl", mode='r', encoding='utf-8') as f:
        for line in f:
            j = json.loads(line)

            if j.get("exam") == exam:
                count += 1
                if random.randrange(count) == 0:
                    selected = j
    if selected == None:  # need this or else App complains with 'NoneType' object has no attribute 'get'
        return None
    return selected.get("id")


def get_exam_from_id(fact_id: str):
    with open("data/facts.jsonl", mode='r', encoding='utf-8') as f:
        for line in f.readlines():
            j = json.loads(line)
            if j.get("id") == fact_id:
                return j.get("exam")


def randomize_order_of_answers(facts_with_distractors):
    result = [facts_with_distractors[0]] #This is the question_hu, the rest are going to have their order randomized for quiz purposes.
    answers = [facts_with_distractors[1],facts_with_distractors[2],facts_with_distractors[3],facts_with_distractors[4]]
    question_type = [facts_with_distractors[5]]
    random.shuffle(answers)
    return result + answers + question_type


if __name__ == "__main__":
    #print(get_random_fact_id("ŐV"))
    pass