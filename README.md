# Technical Test - FastAPI CRUD

Simple CRUD API built using FastAPI and SQLAlchemy.

## Features

- Get all tasks
- Get task by ID
- Create task
- Update task
- Delete task

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- Uvicorn

## Installation

Clone repository

```bash
git clone <repository-url>
```

Masuk ke folder project

```bash
cd backend
```

Buat virtual environment

```bash
python -m venv venv
```

Aktifkan virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependency

```bash
pip install -r requirements.txt
```

## Environment Variable

Create `.env`

```env
DATABASE_URL=postgresql://username:password@localhost:5432/database_name
```

## Run Application

```bash
uvicorn app.main:app --reload
```

API Documentation

```
http://127.0.0.1:8000/docs
```

## Project Structure

```
backend
│
├── app
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── requirements.txt
└── README.md
```
