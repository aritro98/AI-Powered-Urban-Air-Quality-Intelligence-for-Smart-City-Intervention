# Running the test suite

## Install development dependencies

From this `aqi-backend` directory, run:

```bash
python -m pip install -r requirements-dev.txt
```

## Run all tests

```bash
python -m pytest -q
```

For verbose output:

```bash
python -m pytest -v
```

The initial suite covers deterministic utilities (geospatial calculations, dispersion calculations, time-series helpers, circuit-breaker state, cache behaviour and parallel execution), city registry consistency, and basic FastAPI route validation.

These tests do not call external APIs. Agent-level integration tests, mocked provider responses, advisory/AQI-standard tests and concurrency regression tests will be added as the corresponding implementation issues are fixed.
