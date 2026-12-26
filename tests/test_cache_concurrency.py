import cache
from concurrency import run_parallel


def test_cache_returns_value_before_expiration(monkeypatch):
    clock = {"now": 100.0}
    monkeypatch.setattr(cache.time, "time", lambda: clock["now"])
    cache._store.clear()

    cache.cache_set("sample", {"value": 42}, ttl=10)
    assert cache.cache_get("sample") == {"value": 42}


def test_cache_returns_none_for_missing_key():
    cache._store.clear()
    assert cache.cache_get("does-not-exist") is None


def test_cache_expires_value_after_ttl(monkeypatch):
    clock = {"now": 100.0}
    monkeypatch.setattr(cache.time, "time", lambda: clock["now"])
    cache._store.clear()
    cache.cache_set("sample", "value", ttl=5)

    clock["now"] += 6
    assert cache.cache_get("sample") is None
    assert "sample" not in cache._store


def test_cache_set_returns_the_cached_value():
    cache._store.clear()
    value = [1, 2, 3]
    assert cache.cache_set("items", value, ttl=10) is value


def test_run_parallel_preserves_input_order():
    items = [5, 1, 4, 2, 3]
    assert run_parallel(items, lambda item: item * 10, max_workers=3) == [50, 10, 40, 20, 30]


def test_run_parallel_handles_empty_input():
    assert run_parallel([], lambda item: item) == []
