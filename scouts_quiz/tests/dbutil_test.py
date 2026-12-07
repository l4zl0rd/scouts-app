#!/usr/bin/env python3

import pytest
import sys
from pathlib import Path

# Get the absolute path of the parent directory
parent_dir = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(parent_dir))

from dbutil import get_fact, get_fact_distractors_question_type, get_random_fact_id, get_exam_from_id, randomize_order_of_answers


def test_get_fact_hist_ov_079():
    fact_id = "history-ov-079"
    assert get_fact(fact_id) == ("Mely állítások jellemzik a mai Magyarország nemzeti felelősségvállalását?", "Új magyar alaptörvény; a kormány felelősséget érez az elszakadt területeken és a nyugati diaszpórában élő magyarokért; a külföldön élő magyarság is része az összmagyarságnak, és feladatunk a nemzet jó hírének erősítése és felvirágozásának segítése")


def test_get_fact_with_wrong_answers():
    fact_id = "history-ov-004"
    assert get_fact_distractors_question_type(fact_id) == ["Melyik fejedelem vezette a magyarokat a Kárpát-medencébe?", "Árpád", "Álmos", "Kurszán", "Koppány", "MC"]


def test_get_random_fact_id():
    fact_id = get_random_fact_id("ŐV")
    print(fact_id)
    assert get_exam_from_id(fact_id) == "ŐV"


def test_randomize_order_of_answers():
    before_shuffle = [1,2,3,4,5,6]
    randomized = randomize_order_of_answers(before_shuffle)
    assert [randomized[0], randomized[5]] == [1,6]


if __name__ == '__main__':
    pytest.main()