# Labs 5 and 6: two services, Docker and CI

One small project covers both labs. Lab 5 is the two FastAPI services and their HTTP contract; lab 6 adds Docker Compose, PostgreSQL and GitHub Actions. See [architecture](docs/architecture.md).

## Run

```bash
cp .env.example .env
docker compose up --build -d --wait
docker compose ps
curl -sS http://localhost:8000/health
curl -sS -X POST http://localhost:8000/items -H 'Content-Type: application/json' -d '{"name":"note"}'
curl -sS http://localhost:8000/items/1
```

The host port is `GATEWAY_PORT` in `.env` (8000 in the example). To show failover:

```bash
docker compose stop storage
curl -i http://localhost:8000/items/1
docker compose logs gateway --tail=20
docker compose start storage
```

Expected response while storage is stopped: `503` and `{"detail":"storage unavailable"}`. `docker compose ps` shows `healthy` after startup. Stop services with `docker compose down`; add `-v` only when intentionally deleting database data.

## Clean local checks

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r gateway/requirements.txt -r storage_service/requirements.txt -r requirements-dev.txt
.venv/bin/ruff check .
.venv/bin/mypy .
.venv/bin/pytest
```

For standalone services, install each service's own `requirements.txt` in separate virtual environments. Set the required environment variables from `.env.example`, start PostgreSQL, then run `python -m storage_service.main` and `python -m gateway.main` in separate terminals.

CI lives in `.github/workflows/ci.yml`. Every push and pull request runs Ruff, mypy, pytest and both `docker build` commands. It is CI (checks and builds), not automatic production deployment.
