# Local AI-Powered Student Management System

### Backend REST API with Local AI Integration

**Developed by:** NETRA K

---

## 1. Project Overview

The **Local AI-Powered Student Management System** is a backend REST API developed using Python and FastAPI. It provides student record management and note management through CRUD operations, along with AI-powered question answering using a locally running Ollama model.

The application uses SQLite for persistent data storage and runs as a Linux background service using systemd, with automatic restart and centralized logging through journalctl.

**This is a backend-only application.** Its APIs can be accessed and tested using HTTP clients or the interactive Swagger documentation.

## 2. Features

- **Student Management:** Create, retrieve, update and delete student records.
- **Notes Management:** Perform CRUD operations on student notes.
- **Local AI Integration:** Ask questions and receive AI-generated answers using Ollama.
- **AI Conversation History:** Store and retrieve previous questions and answers from SQLite.
- **Database Persistence:** Store application data using SQLite and SQLAlchemy ORM.
- **Data Validation:** Validate incoming API requests using Pydantic.
- **Duplicate Email Protection:** Prevent duplicate student email addresses.
- **Error Handling:** Handle missing records, invalid requests and unavailable AI services.
- **Interactive API Documentation:** Explore and test endpoints through Swagger UI.
- **Linux Background Service:** Run the application using systemd.
- **Automatic Service Recovery:** Restart the application automatically when it fails.
- **Centralized Logging:** Monitor service activity and errors using journalctl.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API development |
| SQLAlchemy ORM | Database operations |
| Pydantic | Data validation |
| SQLite | Database storage |
| Ollama | Local AI model execution |
| Llama 3.2:1B | AI-powered question answering |
| Uvicorn | Running the FastAPI application |
| Ubuntu / WSL | Linux development environment |
| systemd | Background service management |
| journalctl | Service log monitoring |
| Git and GitHub | Version control and source code hosting |

## 4. AI Model Selection

**Model Used: `llama3.2:1b`**

The project uses the Llama 3.2:1B language model through Ollama for AI-powered question answering.

### Why I selected this model

- It is a lightweight model suitable for local execution.
- It requires fewer system resources compared with larger models.
- It allows AI-powered question answering without depending on paid cloud AI APIs.
- It can be integrated with the Python backend through Ollama's local HTTP API.

Using Ollama allows the application to communicate with the locally running language model and retrieve generated answers.

## 5. Project Structure

```text
LocalAIStudentProject/
│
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
│
├── screenshots/
│
├── local-ai-student.service
├── requirements.txt
├── .gitignore
└── README.md
```

The SQLite database (`students.db`) and virtual environment (`.venv/`) are generated locally and excluded from version control.

## 6. Installation and Running

### Prerequisites

Make sure the following are available:

- Ubuntu or WSL 2 with systemd enabled.
- Python 3 with virtual environment support.
- Ollama installed and running.
- The `llama3.2:1b` model downloaded locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/netrakrishnakumar2007-cell/LocalAIStudentProject.git

cd LocalAIStudentProject
```

### Step 2: Download and Verify the AI Model

Download the required model using Ollama:

```bash
ollama pull llama3.2:1b
```

Verify the locally available models:

```bash
ollama list
```

Check the Ollama API:

```bash
curl http://127.0.0.1:11434/api/tags
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

Start the FastAPI application:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

For local development with automatic reload:

```bash
uvicorn app.main:app --reload
```

### Step 6: Access the API Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

The interactive Swagger UI allows users to explore the available endpoints, provide request data and test API operations.

## 7. API Endpoints

The application provides the following REST API endpoints.

### Health Check

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks whether the application is running. |

### Student Management

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/students` | Creates a new student record. |
| GET | `/students` | Retrieves all student records. |
| GET | `/students/{id}` | Retrieves a student using their ID. |
| PUT | `/students/{id}` | Updates an existing student record. |
| DELETE | `/students/{id}` | Deletes a student record. |

### Notes Management

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/notes/` | Creates a new note. |
| GET | `/notes/` | Retrieves all notes. |
| GET | `/notes/{note_id}` | Retrieves a note using its ID. |
| PUT | `/notes/{note_id}` | Updates an existing note. |
| DELETE | `/notes/{note_id}` | Deletes a note. |

### AI Question Answering

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/ai/ask` | Sends a question to the local AI model and saves the question-and-answer pair. |
| GET | `/ai/history` | Retrieves previously stored AI questions and answers. |

## 8. Example API Requests

### Student Creation

**Endpoint:** `POST /students`

Request body:

```json
{
  "name": "Alice Smith",
  "age": 21,
  "email": "alice@example.com",
  "course": "Computer Science"
}
```

### Notes Creation

**Endpoint:** `POST /notes/`

Request body:

```json
{
  "title": "Learning FastAPI",
  "content": "Practising CRUD operations using FastAPI and SQLite."
}
```

### AI Question Answering

**Endpoint:** `POST /ai/ask`

Request body:

```json
{
  "question": "What is Python?"
}
```

The application sends the question to the locally running Ollama model and returns the generated answer. The question and answer are also stored in the database and can be retrieved through `/ai/history`.

## 9. Swagger API Documentation

FastAPI provides interactive API documentation for exploring and testing the application.

While the application is running, the following URLs are available:

| Documentation | URL |
|---|---|
| Swagger UI | `http://127.0.0.1:8000/docs` |
| OpenAPI Schema | `http://127.0.0.1:8000/openapi.json` |
| ReDoc | `http://127.0.0.1:8000/redoc` |

## 10. Running as a Linux Background Service

The application is configured to run as a background service using **systemd** in Ubuntu/WSL.

The service configuration provides:

- Background execution of the FastAPI application.
- Automatic service startup.
- Automatic restart when the application fails.
- Centralized service logging through journalctl.

The service uses the following restart configuration:

```ini
Restart=on-failure
RestartSec=5
```

### Install and Enable the Service

The project includes `local-ai-student.service`.

Copy the service file into the systemd directory:

```bash
sudo cp local-ai-student.service /etc/systemd/system/local-ai-student.service
```

Reload systemd:

```bash
sudo systemctl daemon-reload
```

Enable and start the service:

```bash
sudo systemctl enable --now local-ai-student.service
```

### Manage the Service

Check service status:

```bash
sudo systemctl status local-ai-student.service
```

Start the service:

```bash
sudo systemctl start local-ai-student.service
```

Stop the service:

```bash
sudo systemctl stop local-ai-student.service
```

Restart the service:

```bash
sudo systemctl restart local-ai-student.service
```

### Monitor Service Logs

View service logs:

```bash
sudo journalctl -u local-ai-student.service
```

View the latest 50 log entries:

```bash
sudo journalctl -u local-ai-student.service -n 50 --no-pager
```

Monitor logs continuously:

```bash
sudo journalctl -u local-ai-student.service -f
```

## 11. Challenge Faced and Solution

### Challenge: Running the FastAPI Application as a Reliable Background Service

Initially, the FastAPI application was executed manually through the terminal. I wanted the application to continue running in the background and recover automatically if the process stopped unexpectedly.

### Solution

I configured a Linux systemd service for the FastAPI application.

I used `Restart=on-failure` to enable automatic recovery and `journalctl` to monitor service activity and errors.

To verify the configuration, I tested the service by terminating its running process and checking whether systemd automatically restarted it.

This helped me understand Linux service management, automatic process recovery and application logging.

## 12. GitHub and Version Control

Git and GitHub are used to maintain and host the project source code.

The `.gitignore` file excludes private and unnecessary files from version control, including:

```gitignore
venv/
.venv/
__pycache__/
*.py[cod]
*.db
*.db-shm
*.db-wal
.env
.idea/
.vscode/
```

This prevents virtual environments, Python cache files, local databases and environment-variable files from being included in the repository.

## 13. Project Screenshots

The following screenshots demonstrate the implementation and successful testing of the project's major features.

### 1. Ollama Model

Shows the locally available AI model and its response.

![Ollama Model](screenshots/01-ollama-model.png)

### 2. CRUD API Operation

Shows a successful Notes CRUD API response.

![CRUD API Response](screenshots/03-notes-crud-response-success.png)

### 3. AI Question Answering

Shows a question submitted to the local AI model and its generated answer.

![AI Question Answer](screenshots/06-ai-ask-response.png)

### 4. Systemd Service Status

Shows the application running as a Linux background service.

![Systemd Service Status](screenshots/08-systemd-status.png)

### 5. Journal Logs

Shows application service logs captured using journalctl.

![Journal Logs](screenshots/09-journal-logs.png)

## 14. Learning Outcomes

Through this project, I gained practical experience in:

- Developing REST APIs using Python and FastAPI.
- Implementing CRUD operations.
- Working with SQLite and SQLAlchemy ORM.
- Validating API data using Pydantic.
- Integrating a locally running AI language model using Ollama.
- Understanding Linux commands and systemd service management.
- Configuring automatic service recovery.
- Monitoring application logs using journalctl.
- Managing project source code using Git and GitHub.

---

**Built with Python, FastAPI, SQLite and Local AI.**