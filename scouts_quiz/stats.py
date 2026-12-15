#!/usr/bin/env python3


from flask import session


def get_session():
    # Update session
    session.setdefault("score", 0)
    session.setdefault("streak", 0)
    session.setdefault("score_game", 0)
    session.setdefault("streak_game", 0)
    session.setdefault("correct_answer", "")
    session.setdefault("question_buckets", {})
    session.setdefault("gamified_scoring", False)

    return session


def record_success(fact_id: str) -> None:
    if session.get("gamified_scoring", False):
        session["streak_game"] += 1
        bonus = round(min(session["streak_game"] * 0.2, 3) -0.2, 2)
        session["score_game"] += 1 + bonus 
    else:
        session["streak"] += 1
        session["score"] += 1
    session["question_buckets"][fact_id] = (
        session["question_buckets"].get(fact_id, 0) + 1)


def record_failure(fact_id: str) -> None:
    if session.get("gamified_scoring", False):
        session['streak_game'] = 0
    else:
        session["streak"] = 0
    session["question_buckets"][fact_id] = 0


def get_score_streak():
    if session.get("gamified_scoring", False):
        score = session['score_game']
        streak = session['streak_game']
    else:
        score = session['score']
        streak = session['streak']
    return score, streak