# ⚡ FastAPI Basics: Building REST APIs with Python

A beginner-friendly project for learning **[FastAPI](https://fastapi.tiangolo.com/)**, the modern, high-performance Python framework for building APIs. It starts with a simple **"Hello World" API**, then builds a **Course API** with **path parameters**, **query parameters**, **request body validation** using Pydantic, and **error handling**.

> 🎯 Learn how to create endpoints, return JSON, validate data, and test everything in the browser with FastAPI's automatic docs.

---

## 📚 What's Inside

| # | File | Description | Concepts |
|---|------|-------------|----------|
| 1 | `fapi_program.py` | 👋 **First FastAPI app**: welcome and greeting endpoints | `FastAPI()`, `@app.get()`, returning JSON |
| 2 | `app.py` | 🎓 **Course API**: list, get, search, and create courses | Path params · query params · Pydantic models · `HTTPException` · status codes |
| — | `courses.py` | 📦 Sample course data (in-memory dictionary) | Separating data from logic |

---

## 👋 App 1: First FastAPI App (`fapi_program.py`)

| Method | Endpoint | Response |
|--------|----------|----------|
| `GET` | `/welcome` | `{"message": "Welcome to the Fast API!"}` |
| `GET` | `/greet` | `{"message": "Hello World!"}` |

---

## 🎓 App 2: Course API (`app.py`)

### 🔗 Endpoints

| Method | Endpoint | Description | Concept | Status |
|--------|----------|-------------|---------|--------|
| `GET` | `/courses` | Get all courses | Basic GET | `200` |
| `GET` | `/courses/{course_id}` | Get one course by ID | **Path parameter** | `200` / `404` |
| `GET` | `/course-search?search=python` | Search courses by name (case-insensitive) | **Query parameter** | `200` |
| `POST` | `/course` | Create a new course | **Request body + Pydantic validation** | `201` |

### 📦 Sample Data (`courses.py`)

| Course ID | Course Name | Price |
|-----------|-------------|-------|
| 101 | GEN AI | ₹2,000 |
| 102 | Python Full Stack | ₹1,500 |
| 103 | Java Full Stack | ₹1,800 |
| 104 | Data Science | ₹2,500 |

### 📨 Example Requests & Responses

**Get a course by ID**

```http
GET /courses/101
```

```json
{
  "course_name": "GEN AI",
  "course_price": 2000
}
```

**Course not found**

```http
GET /courses/999
```

```json
{
  "detail": "Course not found"
}
```

*(Status: `404 Not Found`)*

**Search courses**

```http
GET /course-search?search=full stack
```

```json
[
  { "course_id": 102, "course_name": "Python Full Stack", "course_price": 1500 },
  { "course_id": 103, "course_name": "Java Full Stack", "course_price": 1800 }
]
```

**Create a course**

```http
POST /course
Content-Type: application/json

{
  "course_id": 105,
  "course_name": "DevOps",
  "course_price": 1700
}
```

```json
{
  "message": "Course created",
  "course": { "course_id": 105, "course_name": "DevOps", "course_price": 1700 }
}
```

*(Status: `201 Created`)*

> ℹ️ The POST endpoint shows how request validation works. It **returns** the course but doesn't save it yet (there's a placeholder for database logic).

---

## 🧠 Concepts Covered

| Concept | Example |
|---------|---------|
| 🚀 Creating an app | `app = FastAPI()` |
| 🛣️ Routes | `@app.get("/courses")`, `@app.post("/course")` |
| 🎯 Path parameters | `/courses/{course_id}` with `course_id: int` (converted automatically) |
| 🔍 Query parameters | `/course-search?search=python` with `search: str` |
| 📝 Request body | A Pydantic `BaseModel` (`Course`) |
| ✅ Automatic validation | Wrong data types return a `422` error automatically |
| ⚠️ Error handling | `raise HTTPException(status_code=404, ...)` |
| 🔢 Custom status codes | `@app.post(..., status_code=201)` |
| 📖 Auto-generated docs | Swagger UI at `/docs`, ReDoc at `/redoc` |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Python](https://www.python.org/) | Programming language |
| [FastAPI](https://fastapi.tiangolo.com/) | Web framework for building APIs |
| [Pydantic](https://docs.pydantic.dev/) | Data validation |
| [Uvicorn](https://www.uvicorn.org/) | ASGI server that runs the app |

---

## 📁 Project Structure

```
fast-api/
├── fapi_program.py     # 1. First FastAPI app (welcome and greet)
├── app.py              # 2. Course API (GET, search, POST)
├── courses.py          # Sample course data
└── requirements.txt    # Python dependencies
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/fast-api.git
cd fast-api
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run an app

**👋 First FastAPI app**

```bash
uvicorn fapi_program:app --reload
```

**🎓 Course API**

```bash
uvicorn app:app --reload
```

The API runs at **http://127.0.0.1:8000**.

> 💡 `--reload` restarts the server automatically whenever you save a change.

---

## 📖 Test with the Interactive Docs

FastAPI creates interactive API documentation automatically:

| Docs | URL |
|------|-----|
| **Swagger UI** | http://127.0.0.1:8000/docs |
| **ReDoc** | http://127.0.0.1:8000/redoc |

In Swagger UI, click an endpoint → **Try it out** → **Execute** to send real requests from your browser. No Postman needed!

You can also open GET endpoints directly in your browser:

- http://127.0.0.1:8000/courses
- http://127.0.0.1:8000/courses/101
- http://127.0.0.1:8000/course-search?search=python

---

## 🔮 What to Learn Next

- ✏️ **Update** (`PUT`) and 🗑️ **Delete** (`DELETE`) endpoints to complete the CRUD operations
- 💾 Actually save new courses (to the dictionary first, then to a database)
- 🗄️ Connect to a real database (MySQL, PostgreSQL, or SQLite with SQLAlchemy)
- 🧩 Organize routes with `APIRouter`
- 🔐 Add authentication (API keys or JWT)
- ✅ Add field rules with Pydantic's `Field()` (for example, `course_price > 0`)

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to fork the repo and open a pull request.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

⭐ If this repo helped you learn FastAPI, give it a star!
