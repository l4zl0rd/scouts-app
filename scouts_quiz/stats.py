#!/usr/bin/env python3


from flask import session


def get_session():
    quiz_metadata = {
        "score": 0,
        "streak": 0,
        "correct_answer": "",
        "question_buckets": {}
    }

    # Update session
    for k, v in quiz_metadata.items():
        if not session.get(k):
            session[k] = v

    return session
