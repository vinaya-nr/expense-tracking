# Expense Management System

A full-stack **Expense Management System** built using **FastAPI** for the backend and **Streamlit** for the frontend. The project enables users to record, update, analyze, and manage daily and monthly expenses efficiently. It uses a local MySQL database for persistent storage and **pytest** for robust automated testing.

---

## 🚀 Features

- Add, update, delete, and view daily expenses  
- Monthly expense summaries  
- Category-wise analytics dashboard  
- RESTful API using **FastAPI**  
- Streamlit-based interactive UI  
- MySQL database integration  
- Production-grade project structure  
- Automated testing using **pytest** and mocks  
- **Code coverage reporting** for both frontend and backend  

---

## 🏗️ Project Architecture

```
project-expense-tracking/
│
├── backend/
│   ├── __init__.py
│   ├── db_helper.py          # Database CRUD operations
│   ├── logging_setup.py      # Centralized logging configuration
│   └── server.py             # FastAPI backend server
│
├── frontend/
│   ├── add_update_ui.py      # Add / update expenses UI
│   ├── analytics_ui.py       # Expense analytics dashboard
│   └── app.py                # Streamlit main entry point
│
├── tests/
│   ├── backend/
│   │   ├── test_db_helper.py
│   │   └── test_server.py
│   ├── frontend/
│   │   ├── test_add_update_ui.py
│   │   └── test_analytics_ui.py
│   └── conftest.py           # Pytest fixtures
│
├── logs/
│   └── server.log
│
├── .coverage                  # Test coverage data
├── requirements.txt
└── README.md
```

---

## 🛠 Tech Stack

| Layer      | Technology                    |
|----------- |-------------------------------|
| Frontend   | Streamlit                     |
| Backend    | FastAPI                        |
| Database   | MySQL (local)                  |
| ORM / DB Access | mysql-connector-python     |
| Testing    | Pytest + Mock                  |
| Coverage   | pytest-cov                     |

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone <your-repo-url>
cd project-expense-tracking
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Setup MySQL Database

Create a MySQL database and required tables. Update your DB credentials inside:

```python
backend/db_helper.py
```

### 5️⃣ Create `expenses` Table

After cloning, users can create the required table using the following SQL statement:

```sql
CREATE DATABASE IF NOT EXISTS expense_manager;
USE expense_manager;

CREATE TABLE `expenses` (
  `id` int NOT NULL AUTO_INCREMENT,
  `expense_date` date NOT NULL,
  `amount` float NOT NULL,
  `category` varchar(255) NOT NULL,
  `notes` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Example query for specific date
SELECT * FROM expense_manager.expenses WHERE expense_date LIKE '2024-08-15';
```

### 6️⃣ Run Backend Server

```bash
uvicorn backend.server:app --reload
```

Backend runs at: [http://127.0.0.1:8000](http://127.0.0.1:8000)  
Swagger API docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 7️⃣ Run Frontend (Streamlit)

```bash
streamlit run frontend/app.py
```

Frontend UI runs at: [http://localhost:8501](http://localhost:8501)

---

## 🧪 Testing & Code Coverage

Tests have been added for both **backend** and **frontend**.  

- Backend tests written using **Copilot-assisted Pytest**  
- Frontend tests written using **ChatGPT-assisted Pytest**

### Run All Tests

```bash
pytest -v
```

### Run Coverage Report

```bash
pytest --cov=backend --cov=frontend
```

### Sample Coverage Output

**Backend Coverage** (14 tests passed, 99% total):

```
Name                       Stmts   Miss  Cover
----------------------------------------------
backend/__init__.py            0      0   100%
backend/db_helper.py          41      1    98%
backend/logging_setup.py      14      0   100%
backend/server.py             42      0   100%
----------------------------------------------
TOTAL                         97      1    99%
```

**Frontend Coverage** (14 tests passed, 84% total):

```
Name                        Stmts   Miss  Cover
-----------------------------------------------
frontend/add_update_ui.py      43      3    93%
frontend/analytics_ui.py       21      0   100%
frontend/app.py                 9      9     0%
-----------------------------------------------
TOTAL                          73     12    84%
```

> Frontend coverage includes Streamlit UI interactions.  

---

## 🧠 Design Principles Followed

- Clean project structure  
- Separation of concerns  
- Dependency injection  
- Mocked DB testing  
- Production-grade logging  
- API-driven architecture  

---

## 📌 API Overview

| Method | Endpoint             | Description                  |
|--------|--------------------|------------------------------|
| GET    | /expenses/{date}    | Fetch expenses for a date    |
| POST   | /expenses/{date}    | Add / update expenses        |
| DELETE | /expenses/{date}    | Delete expenses              |
| GET    | /analytics          | Category summary             |
| GET    | /monthly-summary    | Monthly analytics            |

---

## 🏆 Key Highlights

- Fully tested backend APIs  
- Frontend Streamlit UI tests included  
- DB calls mocked in tests  
- High test coverage (99% backend, 84% frontend)  
- Real-world project folder structure  
- Ideal reference for **FastAPI + Streamlit + Pytest learning**  

---

## 👩‍💻 Author

**Vinaya NR**  
Python | FastAPI | Backend Engineering | AI Transition Learner

---

## 📜 License

This project is for learning and demonstration purposes.

---

## ⭐ If You Like This Project

Star ⭐ the repo and feel free to fork & extend!  

Happy Coding 🚀

