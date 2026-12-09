#!/usr/bin/env python3

import pytest
import sys
from pathlib import Path

# Get the absolute path of the parent directory
parent_dir = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(parent_dir))

from scouts_quiz.facts import get_fact, get_question, get_random_fact_id, get_exam_from_id, seperate_choices


"""Random question selection	Only selects questions from the requested exam
Weighted selection	Previously answered questions receive lower weights
Choice separation	Correctly splits semicolon-separated answers"""


def test_get_fact_hist_ov_079():
    fact_id = "history-ov-079"
    assert get_fact(fact_id) == ("Mely állítások jellemzik a mai Magyarország nemzeti felelősségvállalását?", "Magyarország 2011-ben új Alaptörvényt fogadott el; A magyar állam felelősséget érez a határain kívül élő magyarokért is; A külföldön élő magyar közösségek is a magyar nemzet részét képezik; A nemzetpolitika céljai közé tartozik a magyar közösségek fennmaradásának és fejlődésének támogatása; A magyar kultúra és a nemzeti kapcsolatok ápolása fontos feladat.")


def test_get_question():
    fact_id = "history-ov-004"
    assert get_question(fact_id) == ["MC", "Melyik fejedelem vezette a magyarokat a Kárpát-medencébe?", "Árpád", "Álmos", "Kurszán", "Koppány"]


def test_get_random_fact_id():
    fact_id = get_random_fact_id("ŐV", {})
    print(fact_id)
    assert get_exam_from_id(fact_id) == "ŐV"


def test_seperate_choices():
    before_seperated = ["hello; hello again","hi","szia","hola"]
    seperated = seperate_choices(before_seperated)
    assert [seperated[0], seperated[1]] == ["hello","hello again"]


if __name__ == '__main__':
    pytest.main()