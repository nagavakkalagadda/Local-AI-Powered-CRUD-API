# 🚀 Local AI-Powered CRUD API

### A Python REST API with Local Artificial Intelligence Integration

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688?logo=fastapi)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite)
![Ollama](https://img.shields.io/badge/AI-Ollama-black)
![Linux](https://img.shields.io/badge/Platform-Ubuntu-orange?logo=ubuntu)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

## 📌 1. Project Overview

**Local AI-Powered CRUD API** is a Python-based backend application that combines RESTful API development with locally hosted Artificial Intelligence.

The application is developed using **FastAPI**, **SQLite**, and **SQLAlchemy**, with **Ollama and Llama 3.2 (1B)** providing local AI question-answering capabilities.

It allows users to manage notes through CRUD operations, submit questions to a locally running AI model, and maintain a persistent history of AI conversations.

The application also uses Linux `systemd` to manage the API as a background service with automatic restart and centralized logging.

## 🎯 2. Project Objectives

- Develop RESTful APIs using FastAPI.
- Implement complete CRUD operations.
- Store application data using SQLite.
- Integrate a locally hosted AI model.
- Maintain AI question-and-answer history.
- Implement error handling for unavailable AI services.
- Deploy the application as a Linux systemd service.
- Maintain application logs and automatic service recovery.

## ✨ 3. Key Features

| Feature | Description |
|---|---|
| Create Notes | Add new notes with title and content. |
| Read Notes | Retrieve all notes or an individual note. |
| Update Notes | Modify existing note information. |
| Delete Notes | Remove unwanted notes. |
| Local AI Integration | Ask questions using Llama 3.2 (1B). |
| AI History | Store and retrieve previous AI conversations. |
| Error Handling | Return HTTP 503 when Ollama is unavailable. |
| Background Execution | Run the API through systemd. |
| Automatic Restart | Restart the service following an unexpected failure. |
| Logging | Monitor service activity using journalctl. |

## 🛠️ 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API development |
| SQLite | Local database |
| SQLAlchemy | Database ORM |
| Pydantic | Request and response validation |
| Ollama | Local AI model execution |
| Llama 3.2 (1B) | AI question answering |
| Requests | Communication with Ollama |
| Ubuntu WSL | Linux development environment |
| systemd | Background service management |
| Git & GitHub | Version control and hosting |

## 🏗️ 5. System Architecture

The application follows a modular architecture in which the API communicates with the database and local AI engine.

### Overall Architecture Diagram

```mermaid
flowchart TD
    A[User / API Client] --> B[FastAPI Application]
    B --> C[API Routes]
    C --> D[CRUD Operations]
    C --> E[AI Question Handler]
    D --> F[(SQLite Database)]
    E --> G[Ollama Runtime]
    G --> H[Llama 3.2 1B Model]
    H --> E
    E --> F
    F --> I[AI History Storage]
    B --> J[JSON Response]
    J --> A
    K[Linux systemd] --> B
    K --> L[Automatic Restart and Logs]
```

### AI Processing Workflow

```mermaid
flowchart TD
    A[User submits a question] --> B[FastAPI /ai/ask]
    B --> C[Validate request]
    C --> D[Send prompt to Ollama]
    D --> E[Llama 3.2 1B]
    E --> F[Generate AI response]
    F --> G[Save question and answer]
    G --> H[(SQLite Database)]
    H --> I[Return JSON response]
    I --> J[User receives answer]
```

### Notes CRUD Workflow

```mermaid
flowchart TD
    A[Client Request] --> B[FastAPI]
    B --> C{Requested Operation}
    C -->|POST| D[Create Note]
    C -->|GET| E[Retrieve Notes]
    C -->|PUT| F[Update Note]
    C -->|DELETE| G[Delete Note]
    D --> H[(SQLite)]
    E --> H
    F --> H
    G --> H
    H --> I[JSON Response]
```

## 🗄️ 6. Database Design

The application uses SQLite for persistent local storage.

### Database Tables

**Table 1: notes**

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| title | String | Note title |
| content | Text | Note description |
| created_at | DateTime | Creation timestamp |

**Table 2: ai_history**

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| question | Text | User's question |
| answer | Text | AI-generated response |
| created_at | DateTime | Conversation timestamp |

### Database Relationship Overview

```mermaid
erDiagram
    NOTES {
        int id PK
        string title
        text content
        datetime created_at
    }

    AI_HISTORY {
        int id PK
        text question
        text answer
        datetime created_at
    }
```

Both tables are stored in the local SQLite database file `notes.db`.

## 📡 7. API Documentation

Interactive API documentation is provided by Swagger UI.

**Local documentation URL:**

`http://localhost:8000/docs`

### Notes API Endpoints

| HTTP Method | Endpoint | Function |
|---|---|---|
| POST | `/notes/` | Create a note |
| GET | `/notes/` | Retrieve all notes |
| GET | `/notes/{note_id}` | Retrieve a note by ID |
| PUT | `/notes/{note_id}` | Update a note |
| DELETE | `/notes/{note_id}` | Delete a note |

### AI API Endpoints

| HTTP Method | Endpoint | Function |
|---|---|---|
| POST | `/ai/ask` | Submit a question to local AI |
| GET | `/ai/history` | Retrieve AI conversation history |

### Example: Create a Note

**Request**

```json
{
  "title": "First Note",
  "content": "This is my first API note."
}
```

**Endpoint**

`POST /notes/`

### Example: Ask Local AI

**Request**

```json
{
  "question": "Explain artificial intelligence in simple words."
}
```

**Endpoint**

`POST /ai/ask`

**Expected response structure**

```json
{
  "id": 1,
  "question": "Explain artificial intelligence in simple words.",
  "answer": "AI is a technology that enables computers to perform tasks that normally require human intelligence.",
  "created_at": "2026-12-30T15:00:00"
}
```

*The answer and timestamp above are illustrative; actual output is generated by the local model.*

## 📂 8. Project Directory Structure

```text
local-ai-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── ai.py
│
├── venv/
│
├── requirements.txt
├── .gitignore
└── README.md
```

### Module Responsibilities

- `main.py` – FastAPI application and API endpoints.
- `database.py` – SQLite database connection and session management.
- `models.py` – SQLAlchemy database models.
- `schemas.py` – Pydantic request and response schemas.
- `ai.py` – Communication with the Ollama AI service.
- `requirements.txt` – Python dependencies.
- `.gitignore` – Files excluded from Git tracking.

## ⚙️ 9. Installation and Setup

### Prerequisites

- Python 3
- Ubuntu Linux / WSL2
- Git
- Ollama
- Internet connection for initial dependency and model downloads

### Step 1: Clone the Repository

```bash
git clone https://github.com/nagavakkalagadda/Local-AI-Powered-CRUD-API.git
cd local-ai-api
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install and Download the AI Model

Install Ollama, then execute:

```bash
ollama pull llama3.2:1b
```

Verify the downloaded model:

```bash
ollama list
```

### Step 5: Start the Application

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Step 6: Open Swagger UI

Visit:

`http://localhost:8000/docs`

## 🐧 10. Linux systemd Service Configuration

The application is configured to operate as a Linux background service.

### Service File

Location:

`/etc/systemd/system/local-ai-api.service`

### Service Configuration

```ini
[Unit]
Description=Local AI Powered CRUD API
After=network.target ollama.service

[Service]
User=vnaga_phanendra
WorkingDirectory=/home/vnaga_phanendra/local-ai-api
ExecStart=/home/vnaga_phanendra/local-ai-api/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```

### Service Management Commands

```bash
sudo systemctl daemon-reload
sudo systemctl enable local-ai-api
sudo systemctl start local-ai-api
sudo systemctl status local-ai-api
```

### View Application Logs

```bash
sudo journalctl -u local-ai-api -f
```

### Restart the Application

```bash
sudo systemctl restart local-ai-api
```

## 🖼️ 11. Application Screenshots

Add genuine screenshots captured from your running application in the `screenshots/` directory.

| Screenshot | Image |
|---|---|
| Swagger API Documentation | `screenshots/swagger-ui.png` |
| Notes CRUD Operations | `screenshots/crud-operations.png` |
| AI Question and Answer | `screenshots/ai-response.png` |
| AI Conversation History | `screenshots/ai-history.png` |
| systemd Service Status | `screenshots/systemd-status.png` |

Once the images are added, display them using:

```markdown
![Swagger UI](screenshots/swagger-ui.png)
![CRUD Operations](screenshots/crud-operations.png)
![AI Response](screenshots/ai-response.png)
![AI History](screenshots/ai-history.png)
![Systemd Status](screenshots/systemd-status.png)
```

## 🔐 12. Error Handling

The application handles common API and AI service errors.

| HTTP Status | Meaning |
|---|---|
| 200 | Successful request |
| 404 | Requested note not found |
| 503 | Ollama AI service unavailable |

When Ollama cannot be reached, the AI endpoint returns HTTP 503 instead of treating the request as successful.

## 🚀 13. Future Enhancements

- User authentication and authorization.
- API key protection.
- Improved AI response streaming.
- Search and filtering for notes.
- Pagination for large datasets.
- Docker-based deployment.
- Frontend dashboard for note management.
- Advanced AI conversation management.

## 🎓 14. Learning Outcomes

Through this project, the following concepts are demonstrated:

1. RESTful API development using FastAPI.
2. Database integration using SQLite and SQLAlchemy.
3. Local AI model integration through Ollama.
4. Request validation using Pydantic.
5. Linux service configuration using systemd.
6. Application monitoring using journalctl.
7. Version control and project documentation using GitHub.

## 👨‍💻 15. Project Information

**Project Title:** Local AI-Powered CRUD API

**Project Category:** Cybersecurity / Python With AI

**Development Environment:** Ubuntu WSL2

**Backend Framework:** FastAPI

**Database:** SQLite

**AI Model:** Llama 3.2 (1B)

**AI Runtime:** Ollama

**Service Manager:** systemd

**Author:** V.NAGA PHANENDRA

**GitHub Repository:** https://github.com/nagavakkalagadda/Local-AI-Powered-CRUD-API.git

---

## 📜 License

This project is intended for educational and learning purposes. Add a suitable open-source license if you decide to distribute it publicly.

---

⭐ **If you find this project useful, consider giving the repository a star!**
