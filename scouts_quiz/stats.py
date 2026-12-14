#!/usr/bin/env python3


from flask import session


def get_session():
    # Update session
    session.setdefault("score", 0)
    session.setdefault("streak", 0)
    session.setdefault("correct_answer", "")
    session.setdefault("question_buckets", {})
    session.setdefault("gamified_scoring", False)

    return session


def record_success(fact_id: str) -> None:
    session["streak"] += 1
    if session.get("gamified_scoring", False):
        bonus = min(session["streak"] * 0.2, 3)
    else:
        bonus = 0
    session["score"] += 1 + bonus -0.2
    session["question_buckets"][fact_id] = (
        session["question_buckets"].get(fact_id, 0) + 1
    )


def record_failure(fact_id: str) -> None:
    session["streak"] = 0
    session["question_buckets"][fact_id] = 0