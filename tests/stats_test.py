import pytest
import sys
from pathlib import Path

# Get the absolute path of the parent directory
parent_dir = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(parent_dir))

#from scouts_quiz.stats import 


"""Score tracking	Correct answers increase score
Streak tracking	Incorrect answers reset streak
Question buckets	Correct and incorrect answers update buckets
Session initialization	Existing session values aren't overwritten"""


def test_():
    assert 1 == 1


if __name__ == '__main__':
    pytest.main()