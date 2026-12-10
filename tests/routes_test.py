import pytest
import sys
from pathlib import Path

# Get the absolute path of the parent directory
parent_dir = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(parent_dir))

from scouts_quiz.route import show_question, show_fact, app

"""
Missing questions	Invalid exams don't crash the application"""


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"To get english translations, click" in response.data


def test_not_found(client):
    response = client.get("/nope")
    assert response.status_code == 404


def test_fact_fact_id_invalid(client):
    response = client.get("/facts/history-ov-000")
    assert response.status_code == 404


if __name__ == '__main__':
    pytest.main()