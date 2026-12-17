import requests
import pytest

def test_get_post_1(http_get):
    resp = http_get("/posts/1")

    assert resp.status_code == 200

    data = resp.json()
    assert isinstance(data,dict)
    assert data["id"] == 1

# 注意：只断404无法区分"资源不存在"与"BASE_URL 配错"，两者都返回 404；后续应补错误响应结构断言
def test_get_post_not_exist(http_get):
    resp = http_get("/posts/999")

    assert resp.status_code == 404

    data =resp.json()
    assert data =={}

# GET 重复调用只验证读稳定（repeatable），不验证写幂等（idempotent 指写操作重复无副作用）
def test_get_post_1_is_repeatable(http_get):
    first_resp = http_get("/posts/1")
    second_resp = http_get("/posts/1")

    assert first_resp.status_code == 200
    assert second_resp.status_code == 200
    assert first_resp.json() == second_resp.json()

def test_get_user_1(http_get):
    resp = http_get("/users/1")

    assert resp.status_code == 200 
    data = resp.json()
    assert isinstance(data,dict)
    assert data["id"] == 1

def test_get_post_timeout(http_get):
    with pytest.raises(requests.exceptions.Timeout):
        http_get("/posts/1",timeout=0.001)
