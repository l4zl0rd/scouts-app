import pytest
import sys
from pathlib import Path
from flask import Flask

# Get the absolute path of the parent directory
parent_dir = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(parent_dir))

from scouts_quiz.stats import session, get_session, record_failure, record_success


"""Score tracking	Correct answers increase score
Streak tracking	Incorrect answers reset streak
Question buckets	Correct and incorrect answers update buckets
Session initialization	Existing session values aren't overwritten"""


@pytest.fixture
def app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "test-secret"
    return app


@pytest.fixture
def client(app):
    return app.test_client()


def test_get_session(app):
    with app.test_request_context():
        stats = get_session()

        assert stats["score"] == 0
        assert stats["streak"] == 0
        assert stats["correct_answer"] == ""
        assert stats["question_buckets"] == {}


def test_record_success(app):
    with app.test_request_context():
        get_session()

        record_success("fact-001")

        assert session["score"] == 1
        assert session["streak"] == 1
        assert session["question_buckets"]["fact-001"] == 1


def test_record_failure(app):
    with app.test_request_context():
        get_session()

        record_success("fact-001")
        record_success("fact-002")

        record_failure("fact-003")

        assert session["score"] == 2
        assert session["streak"] == 0
        assert session["question_buckets"]["fact-003"] == 0


def test_existing_session_values_not_overwritten(app):
    with app.test_request_context():
        session["score"] = 10
        session["streak"] = 5

        get_session()

        assert session["score"] == 10
        assert session["streak"] == 5
        assert session["correct_answer"] == ""
        assert session["question_buckets"] == {}


if __name__ == '__main__':
    pytest.main()