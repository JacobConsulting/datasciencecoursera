# FastAPI Service

A simple FastAPI web service using a standard `src/` layout.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e ".[dev]"
```

## Run the app

```bash
uvicorn fastapi_service.app:app --reload
```

## Run tests

```bash
pytest
```

## Project layout

```
.
├─ pyproject.toml
├─ README.md
├─ src/
│  └─ fastapi_service/
│     ├─ __init__.py
│     ├─ app.py
│     └─ api/
│        ├─ __init__.py
│        └─ routes.py
└─ tests/
   └─ test_health.py
```