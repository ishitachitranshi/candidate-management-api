# 🚀 Candidate Management API

A FastAPI-based backend service to manage recruitment candidates with validation, filtering, and analytics.

---

## 📌 Overview

This project provides a simple yet scalable backend API for managing candidates in a recruitment system.
It supports candidate creation, retrieval, status updates, and includes an analytics feature to derive insights.

---

## 🛠️ Tech Stack

* **Python**
* **FastAPI**
* **Pydantic**

---

## ⚙️ Features

### ✅ 1. Create Candidate

* Add new candidates with:

  * Name
  * Email (validated)
  * Skill
  * Status
* Prevents duplicate email entries

---

### 📋 2. Get All Candidates

* Fetch all candidates
* Optional filtering by status
  Example:

  ```
  /candidates?status=interview
  ```

---

### 🔄 3. Update Candidate Status

* Update candidate status dynamically
* Supported statuses:

  * `applied`
  * `interview`
  * `selected`
  * `rejected`

---

### 🌟 4. Analytics (Bonus Feature)

Provides useful insights:

* Total number of candidates
* Status distribution
* Top candidates ranking (based on skill + status)

---

## 📊 API Endpoints

| Method | Endpoint                  | Description        |
| ------ | ------------------------- | ------------------ |
| POST   | `/candidates`             | Create candidate   |
| GET    | `/candidates`             | Get all candidates |
| PUT    | `/candidates/{id}/status` | Update status      |
| GET    | `/candidates/analytics`   | Get analytics      |

---

## ▶️ How to Run Locally

```bash
# Install dependencies
pip install fastapi uvicorn pydantic email-validator

# Run server
uvicorn main:app --reload
```

Open in browser:

```
http://127.0.0.1:8000/docs
```

---

## 🧪 Example Request

### Create Candidate

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "skill": "Python",
  "status": "applied"
}
```

---

## 💡 Design Decisions

* Used **Pydantic models** for strong validation
* In-memory storage for simplicity and quick setup
* Modular structure (`schemas`, `database`, `main`)
* Clean and readable API design

---

## 🚀 Future Improvements

* Add database (PostgreSQL / SQLite)
* Implement authentication (JWT)
* Pagination for large datasets
* Dockerize the application

---

## 🎯 Why This Project Stands Out

Unlike basic CRUD implementations, this project includes:

* Data validation and error handling
* Duplicate prevention logic
* Analytics and ranking feature

This demonstrates both backend development skills and product thinking.

---

## 👩‍💻 Author

**Ishita Chitranshi**

---
