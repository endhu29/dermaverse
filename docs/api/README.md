# API Documentation

- `openapi.yaml` is the source-of-truth API contract skeleton for Dermaverse.
- The live FastAPI-generated documentation is available at `/docs` (Swagger UI), `/redoc`, and `/openapi.json` when the backend server is running.
- Add new endpoints here first, then implement them under `backend/app/routes/` and `backend/app/controllers/`.

Planned tag groups: `auth`, `users`, `uploads`, `analysis`, `recommendations`, `admin`, and `system`.
