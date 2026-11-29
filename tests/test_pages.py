def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Jó munkát!" in response.get_data(as_text=True)


def test_stylesheet_is_served(client):
    response = client.get("/static/style.css")
    assert response.status_code == 200
    assert "font-family" in response.get_data(as_text=True)
