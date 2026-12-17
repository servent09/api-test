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
    assert "application/json" in resp.headers.get("Content-Type", "")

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

# 依赖真实外网响应慢于 1ms 触发超时；CI 或网络快时可能不抛异常，后续用 mock 固定超时行为
def test_get_post_timeout(http_get):
    with pytest.raises(requests.exceptions.Timeout):
        http_get("/posts/1",timeout=0.001)

# 已知限制：jsonplaceholder 对非法参数 /posts/abc 与不存在资源 /posts/999 都返回 404 + {}
# 真实系统通常对非法参数返回 400；Agent 工具调用时参数构造错误若只返回 404，会被误判为资源不存在
def test_get_post_invalid_id(http_get):
    resp = http_get("/posts/abc")

    assert resp.status_code == 404
    # 加“”默认值，响应头缺失时变成空字符串里找“application/json”，报错信息清晰
    assert "application/json" in resp.headers.get("Content-Type","")
    
    data = resp.json()
    assert isinstance(data,dict)
    assert data =={}
