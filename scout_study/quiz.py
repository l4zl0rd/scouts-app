import random

import unicodedata


def make_question(facts, fact=None, rng=random):
    """Build a multiple-choice question from the scout facts."""
    if not facts:
        raise ValueError("No facts available to make a question.")

    fact = fact or rng.choice(facts)
    correct_answer = fact["answer_hu"]

    wrong_answers = sorted({
        item["answer_hu"]
        for item in facts
        if item["answer_hu"] != correct_answer
    })

    if len(wrong_answers) < 3:
        raise ValueError("Not enough different wrong answers.")

    choices = rng.sample(wrong_answers, k=3) + [correct_answer]
    rng.shuffle(choices)

    return {
        "fact_id": fact["id"],
        "prompt": fact["question_hu"],
        "choices": choices,
    }


def normalize_answer(answer):
    """Normalize an answer for accent- and case-insensitive comparison."""
    normalized = unicodedata.normalize("NFD", answer)
    without_accents = "".join(
        char for char in normalized
        if unicodedata.category(char) != "Mn"
    )
    return without_accents.casefold()


def is_correct(user_answer, correct_answer):
    """Check an answer without requiring exact accents or capitalization."""
    return normalize_answer(user_answer) == normalize_answer(correct_answer)