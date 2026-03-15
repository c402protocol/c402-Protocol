import time
import pytest
from c402.utils.cache import TTLCache
from c402.utils.rate_limiter import RateLimiter
from c402.utils.logger import get_logger
from c402 import __version__


def test_cache_set_and_get():
    c = TTLCache(ttl=60.0)
    c.set("key", "value")
    assert c.get("key") == "value"


def test_cache_miss_returns_none():
    c = TTLCache(ttl=60.0)
    assert c.get("missing") is None


def test_cache_expiry():
    c = TTLCache(ttl=0.01)
    c.set("k", "v")
    time.sleep(0.05)
    assert c.get("k") is None


def test_cache_clear():
    c = TTLCache()
    c.set("a", 1)
    c.clear()
    assert c.get("a") is None


def test_rate_limiter_allows_calls():
    r = RateLimiter(calls=5, period=60.0)
    for _ in range(5):
        assert r.is_allowed()


def test_rate_limiter_blocks_excess():
    r = RateLimiter(calls=3, period=60.0)
    for _ in range(3):
        r.is_allowed()
    assert not r.is_allowed()


def test_logger_returns_logger():
    logger = get_logger("test")
    assert logger.name == "test"


def test_version_string():
    assert __version__ == "0.1.0"
