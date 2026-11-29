# ⚡ FastAPI

A collection of FastAPI projects, examples, and experiments, built while learning and building modern, high-performance Python APIs.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-4051B5)

## 📌 Overview

This repository contains hands-on FastAPI code covering routing, request/response validation with Pydantic, and API design best practices. Each example is meant to be simple, readable, and runnable.

## ✨ Features

- RESTful endpoints (GET, POST, PUT, DELETE)
- Path and query parameters
- Request validation with Pydantic models
- Automatic interactive docs (Swagger UI & ReDoc)
- Async support

## 🛠️ Tech Stack

- **Language:** Python 3.10+
- **Framework:** FastAPI
- **Server:** Uvicorn
- **Validation:** Pydantic

## 📁 Project Structure

```
FastAPI/
├── main.py            # App entry point
├── requirements.txt   # Dependencies
└── README.md
```

> Update this tree to match the actual folders in the repo.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/prethul/FastAPI.git
cd FastAPI
```

### 2. Create a virtual environment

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

### 4. Run the server

```bash
uvicorn main:app --reload
```

The API will be live at `http://127.0.0.1:8000`.

## 📖 API Documentation

FastAPI generates docs automatically:

| Docs | URL |
|------|-----|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

## 🔗 Example Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check / welcome |
| GET | `/items/{id}` | Get an item by ID |
| POST | `/items` | Create a new item |

## 🗺️ Roadmap

- [ ] CRUD with a database (SQLAlchemy)
- [ ] JWT authentication
- [ ] Docker support
- [ ] Deployment

## 👤 Author

**Dipto Howlader Prethul**
- GitHub: [@prethul](https://github.com/prethul)
- LinkedIn: [dipto-howlader-prethul](https://linkedin.com/in/dipto-howlader-prethul-603808333/)

## ⭐ Support

If you find this useful, consider giving the repo a star!
