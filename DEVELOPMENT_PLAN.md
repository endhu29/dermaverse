# Dermaverse Development Plan

Generated after inspecting the existing workspace on 2026-12-01. This plan is the execution order for turning the existing scaffold into a working application. Existing files are preserved and extended rather than replaced unnecessarily.

## 1. Existing project analysis

### Present and usable

- Complete top-level structure: `frontend/`, `backend/`, `ai_model/`, `database/`, `uploads/`, `docs/`, `tests/`, `scripts/`.
- Starter configs: `requirements.txt`, `frontend/package.json`, Vite/Tailwind/PostCSS configs, `.env.example`, `.gitignore`, `pytest.ini`.
- Minimal entry points: `backend/app/main.py` (FastAPI app + `/health`), `frontend/src/App.jsx`, `frontend/src/main.jsx`, `frontend/src/styles/index.css`.
- API contract skeleton: `docs/api/openapi.yaml`.
- Design guidance: `frontend/skill.md` from the `frontend-design` skill.
- Local environment already has Python 3.10, Node 22, FastAPI 0.104.1, Pydantic 2.5, SQLAlchemy 2.0, PyJWT, passlib/bcrypt, OpenCV, NumPy, pandas, TensorFlow 2.20, pytest, and httpx installed.

### Missing / gaps

- No settings module, database engine, SQLAlchemy models, schemas, services, controllers, or feature routes.
- No authentication, upload, analysis, recommendation, history, or admin implementation.
- No AI preprocessing, module interfaces, CNN architecture, or inference pipeline.
- No React pages, routing, layouts, components, API client, auth context, or design system.
- No SQLite database file or initialization/seed logic.
- No backend or frontend tests.
- README describes a scaffold, not a running application.
- `frontend/skill.md` proposes a cool `chalk` + violet palette, while the current brief explicitly requires cream, beige, soft green, and white. The current brief overrides the earlier guidance; the skill file will be amended with an override note before UI work.

### Constraints / honest limitations

- There is no licensed facial dataset and no trained model weights. The AI layer will expose a complete interface, validation, OpenCV preprocessing, CNN architecture, and a pipeline that reports `pending_model` with **no invented scores or predictions**.
- Recommendations will be generated from explicit user-selected concerns and profile skin type, clearly labelled as self-reported general skincare guidance, not diagnosis.
- JWT logout is stateless (client discards token); no refresh-token revocation storage is introduced in this phase.
- Product guidance uses ingredient- and category-level advice, not fabricated branded products.

## 2. Development phases

### Phase 1 — Foundation, configuration, and database

- Add `backend/app/core/config.py`, `database.py`, `security.py`, and error handling.
- Add SQLAlchemy entities: User, UserProfile, SkinConcern, analysis↔concern association, SkinAnalysis, Recommendation, AnalysisHistory.
- Add Pydantic schemas for auth, users, analyses, recommendations, history, and admin.
- Add `database/init_db.py` and concern-catalog seeding (reference data only).
- Verify: import all modules, create a temporary SQLite DB, compile Python files.

### Phase 2 — Authentication and user profile APIs

- Implement password hashing with bcrypt, JWT access tokens, `get_current_user`, and admin dependency.
- Implement register, login, logout, me, and profile update routes/controllers/services.
- Verify: pytest for registration, duplicate email, wrong password, protected route, profile update.

### Phase 3 — AI module (independent, no fake predictions)

- Implement image validation, OpenCV loading/resizing/normalization, and a result dataclass.
- Implement CNN architecture builder with lazy TensorFlow import.
- Implement acne, pigmentation, dark-spot, and skin-type module interfaces that report readiness and return a `pending_model` status when artifacts are absent.
- Implement a single inference pipeline used by the backend.
- Verify: unit tests for validation/preprocessing and pipeline pending behaviour.

### Phase 4 — Uploads, analysis, and history APIs

- Implement secure upload validation, storage under `uploads/raw/`, and ownership checks.
- Create analysis records, run the AI pipeline, persist status and any real results, log every state change to AnalysisHistory.
- Expose analysis list, detail, create, and re-run endpoints.
- Verify: pytest for upload validation, analysis creation, history logging, and access control.

### Phase 5 — Recommendation engine

- Implement deterministic rule-based routines from skin type + self-reported/model-derived concerns.
- Include morning routine, night routine, ingredient suggestions, product category suggestions, and explicit safety disclaimer.
- Persist recommendations and expose generate/get endpoints.
- Verify: pytest for rule coverage and disclaimer presence.

### Phase 6 — Admin APIs

- Implement admin-only user list, analysis list, and recommendation list endpoints with pagination.
- Verify: pytest confirms non-admins receive 403.

### Phase 7 — Frontend design system and shell

- Amend `frontend/skill.md` with the explicit palette override.
- Configure Tailwind tokens, fonts, subtle animations, and global CSS.
- Build reusable Button, Input, Card, Badge, Spinner, Alert, layouts, navbar, and footer.
- Add Axios client with JWT interceptor, auth context, toast context, and services.
- Verify: `npm run build`.

### Phase 8 — Frontend pages and integration

- Implement Landing, Register, Login, Dashboard, Skin Analysis, Results, Recommendations, History, Profile, and Admin pages.
- Wire protected routes, real API calls, loading/error/empty states, and image preview.
- Verify: build plus React Testing Library navigation tests.

### Phase 9 — Testing and fixes

- Run pytest and Vitest, fix failures, then run both builds/compiles again.
- Confirm no secrets, datasets, or generated DB files are tracked.

### Phase 10 — Documentation and handoff

- Rewrite README with overview, features, stack, setup, env config, run commands, API docs, and AI limitations.
- Update `docs/api/openapi.yaml` to reflect implemented endpoints.
- Final summary of completed/pending modules, test results, and run commands.

## 3. Definition of done

- `pytest` passes with backend unit/integration coverage.
- `npm test` and `npm run build` pass.
- Backend starts with `uvicorn app.main:app --reload` from `backend/`.
- Frontend starts with `npm run dev` from `frontend/`.
- A user can register, log in, upload an image, create an analysis with self-reported concerns, view results, generate and view a routine, and see history — all backed by SQLite.
- The AI module clearly reports that trained weights are pending and returns no fabricated predictions.
