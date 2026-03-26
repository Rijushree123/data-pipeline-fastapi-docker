# 🚀 Data Ingestion Pipeline (FastAPI + PostgreSQL + Docker)

## 📌 Overview

This project is a microservices-based data pipeline that:

* Fetches customer data from a mock API
* Stores it in PostgreSQL
* Provides paginated APIs to retrieve data

---

## 🛠️ Tech Stack

* FastAPI
* PostgreSQL
* Docker & Docker Compose
* SQLAlchemy

---

## 🧩 Architecture

* **Mock Server** → Simulates external API
* **Pipeline Service** → Fetches & stores data
* **PostgreSQL** → Database

---

## ⚙️ Setup Instructions

```bash
docker-compose up --build
```

---

## 🔗 API Endpoints

### 1. Ingest Data

POST /api/ingest

### 2. Get Customers

GET /api/customers?page=1&limit=5

---

## 🧪 Testing

Use Postman to:

1. Call ingest API
2. Fetch stored data

---

## 💡 Key Features

* Dockerized microservices
* Health check for DB readiness
* Clean REST APIs
* Pagination support

---

## 👩‍💻 Author

Rijushree Guha
GitHub: https://github.com/Rijushree123
