from scout_study.facts import find_fact, load_facts


def test_every_fact_has_the_fields_the_pages_need():
    required = {
        "id",
        "exam",
        "topic",
        "question_hu",
        "answer_hu",
        "question_en",
    }
    for fact in load_facts():
        assert required <= fact.keys()


def test_ids_are_unique():
    ids = [fact["id"] for fact in load_facts()]
    assert len(ids) == len(set(ids))


def test_find_fact():
    facts = load_facts()
    assert find_fact(facts, "history-ov-001")["answer_hu"] == "Az Ural-hegység vidékén"
    assert find_fact(facts, "not-a-real-id") is None


def test_fact_pages(client):
    assert client.get("/facts").status_code == 200
    assert client.get("/facts/history-ov-001").status_code == 200
    assert client.get("/facts/not-a-real-id").status_code == 404