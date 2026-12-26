import circuit_breaker
from circuit_breaker import CircuitBreaker


def test_circuit_stays_closed_before_failure_threshold():
    breaker = CircuitBreaker(failure_threshold=2, cooldown_seconds=30)
    breaker.record_failure()
    assert not breaker.is_open()


def test_circuit_opens_at_failure_threshold(monkeypatch):
    clock = {"now": 1_000.0}
    monkeypatch.setattr(circuit_breaker.time, "time", lambda: clock["now"])
    breaker = CircuitBreaker(failure_threshold=2, cooldown_seconds=30)

    breaker.record_failure()
    breaker.record_failure()

    assert breaker.is_open()
    assert breaker.seconds_until_retry() == 30


def test_circuit_closes_after_cooldown(monkeypatch):
    clock = {"now": 1_000.0}
    monkeypatch.setattr(circuit_breaker.time, "time", lambda: clock["now"])
    breaker = CircuitBreaker(failure_threshold=1, cooldown_seconds=10)
    breaker.record_failure()

    clock["now"] += 10
    assert not breaker.is_open()
    assert breaker.seconds_until_retry() == 0


def test_success_resets_failure_state(monkeypatch):
    clock = {"now": 1_000.0}
    monkeypatch.setattr(circuit_breaker.time, "time", lambda: clock["now"])
    breaker = CircuitBreaker(failure_threshold=2, cooldown_seconds=30)
    breaker.record_failure()
    breaker.record_success()
    breaker.record_failure()

    assert not breaker.is_open()
