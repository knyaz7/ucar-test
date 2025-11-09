
# UCAR Test API

## How to run
1. Copy env files:
   - `cp .env.example .env`
   - `cp postgres.env.example postgres.env`
2. Start services (API, Postgres, Redis, etc.): `docker compose up --build -d`
3. Apply DB migrations inside the running container: `docker exec -it ucar-test-api uv run alembic upgrade head`
4. API is exposed at `http://localhost:8000`, Swagger UI lives at `http://localhost:8000/api/docs`.

## Sample endpoints
- `GET /api/v1/incidents?limit=20&offset=0&status=pending` - paginated incidents list with optional status filtering.
- `POST /api/v1/incidents` - create an incident. Example body:
  ```json
  {
    "description": "Delimobil car down in Moscow",
    "status": "pending",
    "source": "operator"
  }
  ```
- `PUT /api/v1/incidents/{activity_id}` - update an existing incident by id.
