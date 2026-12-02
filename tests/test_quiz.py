import random

import pytest

from scout_study.quiz import is_correct, make_question


@pytest.fixture
def facts():
    return [
        {
            "id": "fact-1",
            "question_hu": "Question one?",
            "answer_hu": "Answer one",
        },
        {
            "id": "fact-2",
            "question_hu": "Question two?",
            "answer_hu": "Answer two",
        },
        {
            "id": "fact-3",
            "question_hu": "Question three?",
            "answer_hu": "Answer three",
        },
        {
            "id": "fact-4",
            "question_hu": "Question four?",
            "answer_hu": "Answer four",
        },
    ]


def test_make_question_has_four_distinct_choices(facts):
    question = make_question(facts, fact=facts[0], rng=random.Random(1))

    assert len(question["choices"]) == 4
    assert len(set(question["choices"])) == 4


def test_make_question_includes_correct_answer(facts):
    question = make_question(facts, fact=facts[0], rng=random.Random(1))

    assert "Answer one" in question["choices"]


def test_make_question_returns_fact_details(facts):
    question = make_question(facts, fact=facts[0], rng=random.Random(1))

    assert question["fact_id"] == "fact-1"
    assert question["prompt"] == "Question one?"


def test_make_question_rejects_empty_facts():
    with pytest.raises(ValueError, match="No facts available"):
        make_question([])


def test_make_question_rejects_too_few_wrong_answers():
    facts = [
        {"id": "1", "question_hu": "Q1?", "answer_hu": "A"},
        {"id": "2", "question_hu": "Q2?", "answer_hu": "B"},
        {"id": "3", "question_hu": "Q3?", "answer_hu": "C"},
    ]

    with pytest.raises(ValueError, match="Not enough different wrong answers"):
        make_question(facts, fact=facts[0])


def test_is_correct_ignores_hungarian_accents():
    assert is_correct("Ural-hegyseg", "Ural-hegység")


def test_is_correct_ignores_capitalization():
    assert is_correct("HONFOGLALAS", "honfoglalas")


def test_is_correct_rejects_wrong_answers():
    assert not is_correct("Budapest", "Ural-hegység")


def test_quiz_page_has_four_answer_buttons(client):
    page = client.get("/quiz").get_data(as_text=True)

    assert page.count('name="answer"') == 4


def test_answer_redirects_and_shows_the_message(client):
    response = client.post(
        "/answer",
        data={
            "fact_id": "history-ov-001",
            "answer": "Az Ural-hegyseg videken",
        },
    )

    assert response.status_code == 302

    page = client.get(response.headers["Location"]).get_data(as_text=True)
    assert "Correct!" in page


def test_unknown_fact_is_rejected(client):
    response = client.post(
        "/answer",
        data={"fact_id": "unknown-fact", "answer": "anything"},
    )

    assert response.status_code == 400


def test_score_and_streak_are_saved_in_session(client):
    client.post(
        "/answer",
        data={
            "fact_id": "history-ov-001",
            "answer": "Az Ural-hegység vidékén",
        },
    )

    with client.session_transaction() as session:
        assert session["score"] == 1
        assert session["streak"] == 1


def test_wrong_answer_resets_streak_but_keeps_score(client):
    # First, answer correctly.
    client.post(
        "/answer",
        data={
            "fact_id": "history-ov-001",
            "answer": "Az Ural-hegység vidékén",
        },
    )

    # Then, answer incorrectly.
    client.post(
        "/answer",
        data={
            "fact_id": "history-ov-001",
            "answer": "Budapest",
        },
    )

    with client.session_transaction() as session:
        assert session["score"] == 1
        assert session["streak"] == 0
