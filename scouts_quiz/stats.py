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
