# Architecture (lab 5)

```text
curl -> gateway:8000 -> HTTP/REST -> storage:8001 -> PostgreSQL db:5432
           api -> domain -> storage/client
                            api -> domain -> storage/postgres
```

- `gateway` owns the public API, input validation, orchestration, HTTP timeout and 503 response.
- `storage_service` owns item rules and database writes/reads. Only this service knows SQL.
- The services share a JSON contract: `POST /items` with `{"name":"note"}` returns `201` and `{"id":1,"name":"note"}`; `GET /items/1` returns the same item or `404`.
- Each service has `api`, `domain`, `storage` layers. Domain code depends on protocols, so tests use fakes without HTTP or PostgreSQL.
- `DATABASE_URL`, `STORAGE_URL`, ports, timeout and log level come from the environment through `pydantic-settings`.
- PostgreSQL data stays in the named `pgdata` volume across `docker compose down` / `up`.
