# path 传完整相对路径 ，fixture 不绑定资源类型，加 /users/ 不用改 fixture
# BASE_URL 走环境变量，本地用默认地址，CI 可覆盖
# timeout 做成参数，下一步超时用例要传小值

import requests
import pytest
import os

BASE_URL = os.environ.get("BASE_URL", "https://jsonplaceholder.typicode.com")

@pytest.fixture
def http_get():
    def _get(path,timeout=10):
        url = f"{BASE_URL}{path}"
        return requests.get(url,timeout=timeout)
    return _get