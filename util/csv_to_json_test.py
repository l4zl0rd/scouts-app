import pytest
from csv_to_json import sanitize


def test_too_many_args():
    args = ["name", "facts.mp3", "facts.json", "one more"]
    assert sanitize(args) == False


def test_too_little_args():
    args = ["name", "facts.mp3"]
    assert sanitize(args) == False


def test_wrong_source():
    args = ["name", "facts.mp3", "facts.json"]
    assert sanitize(args) == False


def test_wrong_destination():
    args = ["name", "facts.mp3", "facts.json"]
    assert sanitize(args) == False


if __name__ == '__main__':
    pytest.main()