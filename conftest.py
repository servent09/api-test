import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture
def http_get():
    def _get(path,timeout=10):
        url = f"{BASE_URL}/posts/{path}"
        return requests.get(url,timeout=timeout)
    return _get