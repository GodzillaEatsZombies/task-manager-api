# Task Manager API

A clean, professional REST API built with FastAPI demonstrating full CRUD operations, data validation, and automatic API documentation.

![API Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.11+-green)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.5-teal)
![License](https://img.shields.io/badge/license-MIT-purple)

## 🎯 Project Overview

This Task Manager API is a portfolio project showcasing backend development skills with modern Python frameworks. It provides a complete RESTful API for managing tasks with full Create, Read, Update, and Delete (CRUD) functionality.

**Key Features:**
- ✅ Full CRUD operations
- ✅ Data validation with Pydantic
- ✅ Auto-generated Swagger/OpenAPI documentation
- ✅ Proper HTTP status codes and error handling
- ✅ In-memory data storage (easily adaptable to databases)
- ✅ Query filtering by status and priority
- ✅ Clean, production-ready code structure

## 📸 Screenshots

### Swagger UI - API Documentation
![Task Manager API - Swagger UI](./screenshots/task-manager-api-screenshot.png)

### Create Task (POST /tasks)
![Create Task - Endpoint](./screenshots/create-task-screenshot.png)
![Create Task - Request](./screenshots/create-task1-screenshot1.png)
![Create Task - Response](./screenshots/create-task1-screenshot2.png)

### Get All Tasks (GET /tasks)
![Get All Tasks - Request](./screenshots/get-all-tasks-screenshot1.png)
![Get All Tasks - Response](./screenshots/get-all-tasks-screenshot2.png)

### Update Task (PUT /tasks/{id})
![Update Task - Request](./screenshots/update-task-screenshot1.png)
![Update Task - Response](./screenshots/update-task-screenshot2.png)

### Delete Task (DELETE /tasks/{id})
![Delete Task - Request](./screenshots/delete-task-screenshot1.png)
![Delete Task - Response](./screenshots/delete-task-screenshot2.png)

## 🛠️ Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **Python 3.11+** - Programming language
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - ASGI web server implementation

## 📋 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Welcome endpoint with API information |
| `POST` | `/tasks` | Create a new task |
| `GET` | `/tasks` | Get all tasks (supports filtering) |
| `GET` | `/tasks/{task_id}` | Get a specific task by ID |
| `PUT` | `/tasks/{task_id}` | Update an existing task |
| `DELETE` | `/tasks/{task_id}` | Delete a task |
| `GET` | `/health` | Health check endpoint |

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YourUsername/TaskManagerAPI.git
   cd TaskManagerAPI
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the API

Start the development server:

```bash
uvicorn main:app --reload
```

The API will be available at:
- **API Base URL:** http://127.0.0.1:8000
- **Swagger UI (Interactive Docs):** http://127.0.0.1:8000/docs
- **ReDoc (Alternative Docs):** http://127.0.0.1:8000/redoc

## 📖 Usage Examples

### Create a Task

```bash
curl -X POST "http://127.0.0.1:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete Upwork profile",
    "description": "Add portfolio projects and set hourly rate",
    "status": "in_progress",
    "priority": "high"
  }'
```

**Response:**
```json
{
  "id": 1,
  "title": "Complete Upwork profile",
  "description": "Add portfolio projects and set hourly rate",
  "status": "in_progress",
  "priority": "high",
  "created_at": "2025-11-21T09:24:28.642612",
  "updated_at": "2025-11-21T09:24:28.642612"
}
```

### Get All Tasks

```bash
curl -X GET "http://127.0.0.1:8000/tasks"
```

### Filter Tasks by Status

```bash
curl -X GET "http://127.0.0.1:8000/tasks?status=completed"
```

### Update a Task

```bash
curl -X PUT "http://127.0.0.1:8000/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"status": "completed"}'
```

### Delete a Task

```bash
curl -X DELETE "http://127.0.0.1:8000/tasks/1"
```

## 🔧 Data Models

### Task Model

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | integer | Auto-generated | Unique task identifier |
| `title` | string | Yes | Task title (1-100 characters) |
| `description` | string | No | Task description (max 500 characters) |
| `status` | enum | No | `todo`, `in_progress`, `completed` (default: `todo`) |
| `priority` | enum | No | `low`, `medium`, `high` (default: `medium`) |
| `created_at` | datetime | Auto-generated | Timestamp of creation |
| `updated_at` | datetime | Auto-generated | Timestamp of last update |

## 📊 Project Structure

```
TaskManagerAPI/
├── screenshots/         # API endpoint screenshots
│   ├── task-manager-api-screenshot.png
│   ├── create-task-screenshot.png
│   ├── create-task1-screenshot1.png
│   ├── create-task1-screenshot2.png
│   ├── create-task2-screenshot1.png
│   ├── create-task2-screenshot2.png
│   ├── create-task3-screenshot1.png
│   ├── create-task3-screenshot2.png
│   ├── get-all-tasks-screenshot1.png
│   ├── get-all-tasks-screenshot2.png
│   ├── update-task-screenshot1.png
│   ├── update-task-screenshot2.png
│   ├── delete-task-screenshot1.png
│   └── delete-task-screenshot2.png
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## 🎓 Skills Demonstrated

- **REST API Design** - Proper HTTP methods, status codes, and endpoints
- **FastAPI Framework** - Modern async Python web framework
- **Data Validation** - Pydantic models with type hints
- **API Documentation** - Auto-generated OpenAPI/Swagger docs
- **Error Handling** - HTTP exceptions with meaningful messages
- **Python Best Practices** - Type hints, docstrings, enums
- **CRUD Operations** - Complete Create, Read, Update, Delete

## 🔮 Future Enhancements

- [ ] SQLite/PostgreSQL database integration
- [ ] User authentication (JWT tokens)
- [ ] Pagination for GET /tasks endpoint
- [ ] Task categories/tags
- [ ] Due dates and reminders
- [ ] Unit tests with pytest
- [ ] Cloud deployment (Railway, Render, etc.)

## 💡 Use Cases

This API architecture is suitable for:
- Task management applications
- To-do list apps
- Project management systems
- Workflow tracking tools
- Learning FastAPI and REST API development

## 📝 License

This project is open source and available under the MIT License.

## 👨‍💻 Developer

Built by **Raymond** as part of a freelance portfolio to demonstrate backend development capabilities.

**Skills:** Python, FastAPI, REST APIs, Data Validation, API Documentation

---

⭐ **Available for freelance work!** Need a backend developer? I specialize in building clean, efficient APIs with modern Python frameworks.