import requests

def test_get_post_1(http_get):
    resp = http_get("1")

    assert resp.status_code == 200

    data = resp.json()
    assert isinstance(data,dict)
    assert data["id"] == 1

def test_get_post_not_exist(http_get):
    resp = http_get("999")

    assert resp.status_code == 404

    data =resp.json()
    assert data =={}

def test_get_post_1_is_idempotent(http_get):
    first_resp = http_get("1")
    second_resp = http_get("1")

    assert first_resp.status_code == 200
    assert second_resp.status_code == 200
    assert first_resp.json() == second_resp.json()
