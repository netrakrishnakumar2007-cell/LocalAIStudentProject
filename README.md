# Local AI-Powered Student Management System

Backend-only REST API built with Python, FastAPI, SQLAlchemy ORM, Pydantic, and SQLite, integrated with a locally running Ollama LLM (`llama3.2:1b`). The service is configured to run in the background on Ubuntu/WSL using `systemd` and logs through `journalctl`.

## Overview

This project provides:
- Student record management via RESTful CRUD endpoints backed by SQLite.
- Local AI question-answering powered by Ollama (`llama3.2:1b`) with full Q&A history persisted in SQLite.
- A ready-to-use `systemd` unit file for automatic startup, crash recovery, and centralized journal logging.

There is no frontend; interact with the API via HTTP clients or the built-in Swagger UI at `/docs`.

## Features

- FastAPI REST API with interactive OpenAPI/Swagger documentation
- Student CRUD operations (`POST`, `GET`, `PUT`, `DELETE`) with Pydantic validation
- Duplicate email protection (`HTTP 409 Conflict`) and missing-record handling (`HTTP 404 Not Found`)
- SQLite database persistence with automatic table creation on startup
- Local AI question-answering using Ollama and `llama3.2:1b`
  - `POST /ai/ask` to query the local model and persist the Q&A pair
  - `GET /ai/history` to retrieve saved question-and-answer history
- Graceful error handling when the local Ollama service is unreachable or returns an invalid response (`HTTP 502` / `HTTP 503`)
- Linux `systemd` background service (`local-ai-student.service`)
- Automatic restart after failure (`Restart=on-failure`, `RestartSec=5`)
- Logging via `journalctl`

## Technologies Used

- **Python** 3.14
- **FastAPI** (`0.168.5`)
- **Uvicorn** (`0.58.0`)
- **SQLAlchemy ORM** (`2.1.10`)
- **Pydantic** (`2.14.4`, installed via FastAPI)
- **SQLite** (local file database)
- **Ollama** with **`llama3.2:1b`** (local HTTP API via Python standard library `urllib`)
- **Linux `systemd` & `journalctl`**

## AI Model Selection

This project uses `llama3.2:1b` through Ollama.

I selected this model because:
- It is lightweight and suitable for running locally.
- It requires fewer system resources than larger models.
- It allows AI question-answering without paid cloud API services.

## Project Structure

LocalAIStudentProject/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── routers/
│       ├── __init__.py
│       ├── students.py
│       ├── notes.py
│       └── ai.py
├── screenshots/
├── local-ai-student.service
├── requirements.txt
├── .gitignore
└── README.md

> `students.db` and `.venv/` are generated locally and excluded from version control via `.gitignore`.

## Prerequisites

- Ubuntu (native or WSL 2 with `systemd` enabled)
- Python 3.14 with `venv` support
- [Ollama](https://ollama.com/) installed and running locally at `http://127.0.0.1:11434`
- The `llama3.2:1b` model pulled locally

> **Important:** Ollama and `llama3.2:1b` must be installed locally on the machine. This project uses no cloud AI services and requires **no paid AI API key**.

## Setup and Running (Ubuntu / WSL)

1. **Pull and verify the local AI model:**
   ```bash
   ollama pull llama3.2:1b
   curl http://127.0.0.1:11434/api/tags
   ```

2. **Create and activate a virtual environment inside the project directory:**
   ```bash
   cd LocalAIStudentProject
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API server manually:**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```   (For local development with auto-reload, add `--reload`.)

## API Endpoints

| Method | Path | Description | Status Codes |
|---|---|---|---|
| GET | `/health` | Health check | 200 |
| POST | `/students` | Create a student | 201, 409, 422 |
| GET | `/students` | List all students | 200 |
| GET | `/students/{id}` | Get a student by ID | 200, 404 |
| PUT | `/students/{id}` | Update a student | 200, 404, 409, 422 |
| DELETE | `/students/{id}` | Delete a student | 204, 404 |
| POST | `/notes/` | Create a note | 201, 422 |
| GET | `/notes/` | List all notes | 200 |
| GET | `/notes/{note_id}` | Get a note by ID | 200, 404 |
| PUT | `/notes/{note_id}` | Update a note | 200, 404, 422 |
| DELETE | `/notes/{note_id}` | Delete a note | 204, 404 |
| POST | `/ai/ask` | Ask the local AI model and save the Q&A | 201, 422, 502, 503 |
| GET | `/ai/history` | Retrieve saved AI questions and answers | 200 |

### Example Request Bodies

`POST /students` / `PUT /students/{id}`:
```json
   ollama pull llama3.2:1b
   curl http://127.0.0.1:11434/api/tags
   ```

2. **Create and activate a virtual environment inside the project directory:**
   ```bash
   cd LocalAIStudentProject
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API server manually:**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```   (For local development with auto-reload, add `--reload`.)

## API Endpoints

| Method | Path | Description | Status Codes |
|---|---|---|---|
| GET | `/health` | Health check | 200 |
| POST | `/students` | Create a student | 201, 409, 422 |
| GET | `/students` | List all students | 200 |
| GET | `/students/{id}` | Get a student by ID | 200, 404 |
| PUT | `/students/{id}` | Update a student | 200, 404, 409, 422 |
| DELETE | `/students/{id}` | Delete a student | 204, 404 |
| POST | `/notes/` | Create a note | 201, 422 |
| GET | `/notes/` | List all notes | 200 |
| GET | `/notes/{note_id}` | Get a note by ID | 200, 404 |
| PUT | `/notes/{note_id}` | Update a note | 200, 404, 422 |
| DELETE | `/notes/{note_id}` | Delete a note | 204, 404 |
| POST | `/ai/ask` | Ask the local AI model and save the Q&A | 201, 422, 502, 503 |
| GET | `/ai/history` | Retrieve saved AI questions and answers | 200 |

### Example Request Bodies

`POST /students` / `PUT /students/{id}`:
```json
{   ollama pull llama3.2:1b
   curl http://127.0.0.1:11434/api/tags
   ```

2. **Create and activate a virtual environment inside the project directory:**
   ```bash
   cd LocalAIStudentProject
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API server manually:**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```   (For local development with auto-reload, add `--reload`.)

## API Endpoints

| Method | Path | Description | Status Codes |
|---|---|---|---|
| GET | `/health` | Health check | 200 |
| POST | `/students` | Create a student | 201, 409, 422 |
| GET | `/students` | List all students | 200 |
| GET | `/students/{id}` | Get a student by ID | 200, 404 |
| PUT | `/students/{id}` | Update a student | 200, 404, 409, 422 |
| DELETE | `/students/{id}` | Delete a student | 204, 404 |
| POST | `/notes/` | Create a note | 201, 422 |
| GET | `/notes/` | List all notes | 200 |
| GET | `/notes/{note_id}` | Get a note by ID | 200, 404 |
| PUT | `/notes/{note_id}` | Update a note | 200, 404, 422 |
| DELETE | `/notes/{note_id}` | Delete a note | 204, 404 |
| POST | `/ai/ask` | Ask the local AI model and save the Q&A | 201, 422, 502, 503 |
| GET | `/ai/history` | Retrieve saved AI questions and answers | 200 |

### Example Request Bodies

`POST /students` / `PUT /students/{id}`:
```json
{   ollama pull llama3.2:1b
   curl http://127.0.0.1:11434/api/tags
   ```

2. **Create and activate a virtual environment inside the project directory:**
   ```bash
   cd LocalAIStudentProject
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API server manually:**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```   (For local development with auto-reload, add `--reload`.)

## API Endpoints

| Method | Path | Description | Status Codes |
|---|---|---|---|
| GET | `/health` | Health check | 200 |
| POST | `/students` | Create a student | 201, 409, 422 |
| GET | `/students` | List all students | 200 |
| GET | `/students/{id}` | Get a student by ID | 200, 404 |
| PUT | `/students/{id}` | Update a student | 200, 404, 409, 422 |
| DELETE | `/students/{id}` | Delete a student | 204, 404 |
| POST | `/notes/` | Create a note | 201, 422 |
| GET | `/notes/` | List all notes | 200 |
| GET | `/notes/{note_id}` | Get a note by ID | 200, 404 |
| PUT | `/notes/{note_id}` | Update a note | 200, 404, 422 |
| DELETE | `/notes/{note_id}` | Delete a note | 204, 404 |
| POST | `/ai/ask` | Ask the local AI model and save the Q&A | 201, 422, 502, 503 |
| GET | `/ai/history` | Retrieve saved AI questions and answers | 200 |

### Example Request Bodies

`POST /students` / `PUT /students/{id}`:
```json
{   ollama pull llama3.2:1b
   curl http://127.0.0.1:11434/api/tags
   ```

2. **Create and activate a virtual environment inside the project directory:**
   ```bash
   cd LocalAIStudentProject
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API server manually:**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```   (For local development with auto-reload, add `--reload`.)

## API Endpoints

| Method | Path | Description | Status Codes |
|---|---|---|---|
| GET | `/health` | Health check | 200 |
| POST | `/students` | Create a student | 201, 409, 422 |
| GET | `/students` | List all students | 200 |
| GET | `/students/{id}` | Get a student by ID | 200, 404 |
| PUT | `/students/{id}` | Update a student | 200, 404, 409, 422 |
| DELETE | `/students/{id}` | Delete a student | 204, 404 |
| POST | `/notes/` | Create a note | 201, 422 |
| GET | `/notes/` | List all notes | 200 |
| GET | `/notes/{note_id}` | Get a note by ID | 200, 404 |
| PUT | `/notes/{note_id}` | Update a note | 200, 404, 422 |
| DELETE | `/notes/{note_id}` | Delete a note | 204, 404 |
| POST | `/ai/ask` | Ask the local AI model and save the Q&A | 201, 422, 502, 503 |
| GET | `/ai/history` | Retrieve saved AI questions and answers | 200 |

### Example Request Bodies

`POST /students` / `PUT /students/{id}`:
```json
{   ollama pull llama3.2:1b
   curl http://127.0.0.1:11434/api/tags
   ```

2. **Create and activate a virtual environment inside the project directory:**
   ```bash
   cd LocalAIStudentProject
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API server manually:**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```   (For local development with auto-reload, add `--reload`.)

## API Endpoints

| Method | Path | Description | Status Codes |
|---|---|---|---|
| GET | `/health` | Health check | 200 |
| POST | `/students` | Create a student | 201, 409, 422 |
| GET | `/students` | List all students | 200 |
| GET | `/students/{id}` | Get a student by ID | 200, 404 |
| PUT | `/students/{id}` | Update a student | 200, 404, 409, 422 |
| DELETE | `/students/{id}` | Delete a student | 204, 404 |
| POST | `/notes/` | Create a note | 201, 422 |
| GET | `/notes/` | List all notes | 200 |
| GET | `/notes/{note_id}` | Get a note by ID | 200, 404 |
| PUT | `/notes/{note_id}` | Update a note | 200, 404, 422 |
| DELETE | `/notes/{note_id}` | Delete a note | 204, 404 |
| POST | `/ai/ask` | Ask the local AI model and save the Q&A | 201, 422, 502, 503 |
| GET | `/ai/history` | Retrieve saved AI questions and answers | 200 |

### Example Request Bodies

`POST /students` / `PUT /students/{id}`:
```json
{   ollama pull llama3.2:1b
   curl http://127.0.0.1:11434/api/tags
   ```

2. **Create and activate a virtual environment inside the project directory:**
   ```bash
   cd LocalAIStudentProject
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API server manually:**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```   (For local development with auto-reload, add `--reload`.)

## API Endpoints

| Method | Path | Description | Status Codes |
|---|---|---|---|
| GET | `/health` | Health check | 200 |
| POST | `/students` | Create a student | 201, 409, 422 |
| GET | `/students` | List all students | 200 |
| GET | `/students/{id}` | Get a student by ID | 200, 404 |
| PUT | `/students/{id}` | Update a student | 200, 404, 409, 422 |
| DELETE | `/students/{id}` | Delete a student | 204, 404 |
| POST | `/notes/` | Create a note | 201, 422 |
| GET | `/notes/` | List all notes | 200 |
| GET | `/notes/{note_id}` | Get a note by ID | 200, 404 |
| PUT | `/notes/{note_id}` | Update a note | 200, 404, 422 |
| DELETE | `/notes/{note_id}` | Delete a note | 204, 404 |
| POST | `/ai/ask` | Ask the local AI model and save the Q&A | 201, 422, 502, 503 |
| GET | `/ai/history` | Retrieve saved AI questions and answers | 200 |

### Example Request Bodies

`POST /students` / `PUT /students/{id}`:
```json
{{
  "name": "Alice Smith",
  "age": 21,
  "email": "alice@example.com",
  "course": "Computer Science"
}
```

Validation rules:
- `name`: string, 1–200 characters
- `age`: integer, `1`–`149`- `email`: valid email format, 3–254 characters, unique across students
- `course`: string, 1–200 characters

`POST /ai/ask`:
```json
{
  "question": "What is Python?"
}
```

Validation rules:
- `question`: non-empty string (whitespace trimmed), 1–4000 characters

Response (`201`):
```json
{
  "id": 1,
  "question": "What is Python?",
  "answer": "...",
  "model": "llama3.2:1b",
  "created_at": "2026-12-27T00:00:00"
}
```
`POST /notes/` and `PUT /notes/{note_id}`:

{
  "title": "Learning FastAPI",
  "content": "Practising CRUD operations using FastAPI and SQLite."
}

Validation rules:
- title: string, 1–200 characters
- content: non-empty strin

## Swagger Documentation

While the server is running, open the interactive Swagger UI in your browser:

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **OpenAPI Schema:** `http://127.0.0.1:8000/openapi.json`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

## Running as a `systemd` Service

`local-ai-student.service` runs Uvicorn using the project's `.venv`, binds to `0.0.0.0:8000`, orders startup after `network-online.target` and `ollama.service`, restarts automatically on failure (`Restart=on-failure`, `RestartSec=5`), and sends output to the systemd journal.

> Before installing on another machine or user account, update `User`, `Group`, `WorkingDirectory`, `Environment`, and `ExecStart` inside `local-ai-student.service` to match your system.

### Install and Enable

```bash
sudo cp local-ai-student.service /etc/systemd/system/local-ai-student.service
sudo systemctl daemon-reload
sudo systemctl enable --now local-ai-student.service
```

### Manage the Service

```bash
# Start
sudo systemctl start local-ai-student.service

# Stop
sudo systemctl stop local-ai-student.service

# Restart
sudo systemctl restart local-ai-student.service

# Check status
sudo systemctl status local-ai-student.service
```

### View Logs (`journalctl`)

```bash
# Follow live logs
sudo journalctl -u local-ai-student.service -f

# View recent log lines
sudo journalctl -u local-ai-student.service -n 50 --no-pager

# View logs from the current boot
sudo journalctl -u local-ai-student.service -b --no-pager
```

## Database and Configuration Details

- **Database engine:** SQLite stored at `<project-root>/students.db` (resolved dynamically from `app/database.py` using `pathlib.Path`).
- **Connection settings:** SQLAlchemy `create_engine` with `check_same_thread=False`, `SessionLocal(autocommit=False, autoflush=False, bind=engine)`.
- **Automatic schema creation:** On application startup, FastAPI's `lifespan` handler runs `Base.metadata.create_all(bind=engine)`.
- **Tables:**
  - `students`: `id` (PK, integer), `name` (string, not null), `age` (integer, not null), `email` (string, not null, unique), `course` (string, not null)
  - `ai_history`: `id` (PK, integer), `question` (text, not null), `answer` (text, not null), `model` (string, not null), `created_at` (timezone-aware datetime, not null, UTC default)
- **Ollama configuration (`app/routers/ai.py`):**
  - Base URL: `http://127.0.0.1:11434` (`/api/generate` with `stream: false`)
  - Model: `llama3.2:1b`
  - Request timeout: `60` seconds
  - Unreachable service returns `503 Service Unavailable`; HTTP errors, invalid JSON, or empty responses return `502 Bad Gateway`.
- **Server binding:** `0.0.0.0:8000` (configured in `local-ai-student.service`).
- **Version control hygiene:** `.gitignore` excludes `.venv/`, `students.db`, `*.db`, `*.db-shm`, `*.db-wal`, `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `.coverage`, `.env`, `.idea/`, `.vscode/`, and temporary files.

## Challenges Faced and Solutions

**Problem:** Initially, I needed to understand how to keep my FastAPI application running in the background and make it restart automatically if it stopped unexpectedly.

**Solution:** I configured a systemd service with `Restart=on-failure`. I tested it by terminating the running process and verified that systemd automatically restarted the application.

## Screenshots

The following screenshots demonstrate the project implementation and testing:

1. Ollama model availability and response.
2. Notes CRUD endpoints and successful API requests.
3. AI question answering and saved AI history.
4. systemd service status and automatic restart.
5. journalctl service logs.
