# Dermaverse

**AI-Powered Skin Analysis and Personalized Skincare Recommendation System**

Dermaverse is a modular full-stack application that allows users to upload facial images, analyse visible skin concerns, and receive personalized skincare routines. This repository currently contains the **project architecture, starter configuration, and minimal entry points only**. Application features, AI models, and datasets are intentionally not implemented yet.

---

## 1. Technology Stack

| Layer | Technologies |
| --- | --- |
| Frontend | React.js, Vite, JavaScript (JSX), Tailwind CSS |
| Backend | Python, FastAPI, REST API |
| AI / ML | TensorFlow / Keras, OpenCV, NumPy, Pandas, CNN |
| Database | SQLite, SQLAlchemy |
| Authentication | JWT, Bcrypt password hashing |
| Testing | Pytest, Vitest / React Testing Library |

---

## 2. Prerequisites

- **Python 3.10 - 3.11** recommended (verify TensorFlow support for your OS/Python version)
- **Node.js 18+** and npm
- Git (optional)
- A modern browser

> Note: TensorFlow installation differs across Windows, macOS, and Linux. Refer to the official TensorFlow installation guide if `pip install -r requirements.txt` fails on your machine.

---

## 3. Initial Setup

### 3.1 Clone / open the project

```bash
cd dermaverse_AI_skin_health
```

### 3.2 Environment variables

```bash
cp .env.example .env
```

Update `.env` with a strong `SECRET_KEY` / `JWT_SECRET_KEY` before any real deployment. Never commit `.env`.

### 3.3 Backend setup

```bash
# From the project root
python -m venv .venv

# Windows PowerShell / Git Bash
source .venv/Scripts/activate

# macOS / Linux
# source .venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt
```

Start the FastAPI development server:

```bash
cd backend
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

API docs will be available at:

- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>
- OpenAPI JSON: <http://127.0.0.1:8000/openapi.json>

### 3.4 Frontend setup

```bash
cd frontend
npm install
npm run dev
```

The Vite dev server usually runs at <http://127.0.0.1:5173>. Requests to `/api` are proxied to the FastAPI backend by `vite.config.js`.

---

## 4. Database

SQLite is the default development database. The connection is configured in `.env` through `DATABASE_URL`.

```text
DATABASE_URL=sqlite:///./database/dermaverse.db
```

SQLAlchemy models and Alembic migrations will be added under `database/` and `backend/app/models/` as implementation progresses. The generated SQLite file and all database artifacts are ignored by Git.

---

## 5. AI / ML Workflow (planned)

1. Place raw, licensed facial images in `ai_model/datasets/raw/` (ignored by Git).
2. Add preprocessing logic in `ai_model/preprocessing/`.
3. Add CNN training scripts in `ai_model/training/` using config from `ai_model/config/`.
4. Evaluate with `ai_model/evaluation/`.
5. Export artifacts to `ai_model/saved_models/` (ignored by Git).
6. Expose inference through `ai_model/inference/` and call it from `backend/app/services/`.

No model weights, datasets, or predictions are included in this starter structure.

---

## 6. Testing

```bash
# Python tests
pytest

# Frontend tests
cd frontend
npm test
```

Unit tests live in `tests/unit/`, integration tests in `tests/integration/`, and shared fixtures in `tests/fixtures/`.

---

## 7. Folder Overview

```text
dermaverse_AI_skin_health/
├── frontend/     React + Vite + Tailwind UI
├── backend/      FastAPI application, routes, controllers, services
├── ai_model/     Datasets, preprocessing, training, evaluation, inference
├── database/     SQLite files, migrations, seeds, backups
├── uploads/      Private uploaded images (ignored by Git)
├── docs/         API and architecture documentation
├── tests/        Unit and integration tests
├── scripts/      Development, deployment, and ML helper scripts
└── .env.example  Environment variable template
```

Each directory contains either starter files or `.gitkeep` placeholders so the structure is preserved in version control.

---

## 8. Security Notes

- `.env`, uploaded images, datasets, and model weights are excluded via `.gitignore`.
- Use bcrypt for password hashing and JWT for stateless authentication when implemented.
- Validate image type, size, and dimensions before storage or analysis.
- Keep the upload directory outside the public frontend build.
