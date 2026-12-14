# FastAPI Project Learning 2026

Hands-on exploration of backend API development with FastAPI, Pydantic, SQLAlchemy, and PostgreSQL alongside a React inventory UI.

<p align="center">
  <img src="https://img.shields.io/badge/status-learning-yellow" alt="Status" />
  <img src="https://img.shields.io/badge/Python-3.12-blue" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-0.165-009688" alt="FastAPI" />
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License" />
</p>

| Resource | Link |
|---|---|
| 1. 💻 GitHub Repository | [Link](https://github.com/Sonu0Sharma/FastAPI-project-learning-2026) |
| 2. 📝 Medium Article | [Link](https://medium.com/@sonusharmaofficial01mail/from-a-plain-python-list-to-postgresql-what-i-learned-building-my-first-fastapi-backend-ea6d908c36d7) |

> **Context:** This repository documents my hands-on exploration of FastAPI for Python backend development, chosen because it integrates naturally with Python and machine learning workflows. The focus is on building familiarity through practice — the code here reflects a learning process, not a finished product.

![Telusko Trac React UI, FastAPI Swagger docs, and PostgreSQL product table](./docs/project_headshot.png)

## What This Covers

- **RESTful CRUD Endpoints:** Built `GET`, `POST`, `PUT`, and `DELETE` routes (`/`, `/products`, `/products/{id}`) with interactive OpenAPI/Swagger documentation at `/docs`.
- **Schema Validation with Pydantic:** Defined `BaseModel` schemas in `models.py` with `Field` constraints (`gt=0`, `ge=0`) to enforce request types and value bounds.
- **ORM Persistence with SQLAlchemy & PostgreSQL:** Mapped the `Product` table in `database_models.py`, configured `sessionmaker` in `database.py`, and injected per-request sessions via `Depends(get_db)`.
- **Startup Seeding & CORS:** Added `init_db()` to seed sample inventory records when the table is empty and enabled `CORSMiddleware` for the React client on `http://localhost:3000`.
- **Environment & Tooling Workflow:** Managed Python dependencies with `uv` (`pyproject.toml`, `uv.lock`), preserved VS Code interpreter settings in `.vscode/settings.json`, and documented PostgreSQL commands in `python_project_uv_setup_guide.txt`.

## Repository Structure

```
.
├── .vscode/                          # VS Code Python environment configuration
├── docs/                             # Screenshots and visual documentation
├── practice_project_1/               # FastAPI backend and React inventory client
│   ├── frontend/                     # React UI (node_modules gitignored)
│   ├── src/                          # Package entrypoint metadata
│   ├── .venv/                        # Local Python virtual environment (gitignored)
│   ├── database.py                   # SQLAlchemy engine and session factory
│   ├── database_models.py            # ORM table definitions
│   ├── main.py                       # FastAPI app, CORS, and CRUD routes
│   ├── models.py                     # Pydantic request/response schemas
│   └── pyproject.toml                # Backend dependencies and uv configuration
├── .gitignore
├── LICENSE
├── python_project_uv_setup_guide.txt # Notes for uv, VS Code, and PostgreSQL setup
└── README.md
```

## Technologies

- **Backend:** Python 3.12+, FastAPI (`>=0.165.0`), Uvicorn (`>=0.54.0`), Pydantic
- **Database & ORM:** PostgreSQL, SQLAlchemy (`>=2.1.10`), Psycopg (`>=3.3.9`), Postico 2
- **Frontend:** React (`^18.2.0`), Axios (`^1.7.3`)
- **Tooling:** `uv`, npm, VS Code

## Getting Started

Ensure **Python 3.12+**, **`uv`**, **Node.js / npm**, and **PostgreSQL** are installed locally. Update `db_url` in `practice_project_1/database.py` if your local PostgreSQL username or password differs.

```bash
# 1. Create the PostgreSQL database (with PostgreSQL service running)
createdb learn_fastapi

# 2. Install backend dependencies and start FastAPI
cd practice_project_1
uv sync
uv run uvicorn main:app --reload
```

In a second terminal, install `node_modules` and launch the React frontend:

```bash
# 3. Install frontend dependencies and start the UI
cd practice_project_1/frontend
npm install
npm start
```

Open `http://localhost:8000/docs` for the Swagger API explorer and `http://localhost:3000` for the web interface.

## Reflections

Moving from an in-memory Python list to PostgreSQL with SQLAlchemy clarified how dependency-injected database sessions (`Depends(get_db)`) manage transactions cleanly across requests. Working with Pydantic's `BaseModel` and `Field` validators showed how explicit schema boundaries catch invalid inputs before reaching the database, while Swagger UI sped up endpoint testing. Practicing this backend structure gave me a solid base for serving Python and machine learning workflows over HTTP APIs in future work.

## License

This project is licensed under the [MIT License](./LICENSE).
