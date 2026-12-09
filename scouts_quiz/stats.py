#!/usr/bin/env python3


from flask import session


quiz_metadata = {
    "score": 0,
    "streak": 0,
    "correct_answer": "",
    "question_buckets": {}
}


def get_session():
    # Update session
    for k, v in quiz_metadata.items():
        if k not in session:
            session[k] = v

    return session


def record_success(fact_id: str) -> None:
    session["score"] += 1
    session["streak"] += 1
    session["question_buckets"][fact_id] = (
        session["question_buckets"].get(fact_id, 0) + 1
    )


def record_failure(fact_id: str) -> None:
    session["streak"] = 0
    session["question_buckets"][fact_id] = 0