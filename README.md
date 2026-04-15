# 📦 CDC Pipeline with PostgreSQL, Meilisearch, and Docker

## 🚀 Project Overview

This project demonstrates a **Change Data Capture (CDC) pipeline** using:

* **PostgreSQL** → Source database
* **Python Consumer** → Reads latest data
* **Meilisearch** → Search engine for indexing data
* **Node.js API (SSE)** → Streams real-time updates
* **Docker Compose** → Orchestration

The system continuously syncs data from PostgreSQL to Meilisearch and provides real-time updates via an API.

---

## 🏗️ Architecture

```
PostgreSQL  --->  Python CDC Consumer  --->  Meilisearch
       |                                         |
       |                                         |
       ------------->  Node.js API (SSE)  --------
```

---

## 📁 Project Structure

```
cdc-project/
│
├── docker-compose.yml
├── init-db/
│   └── init.sql
│
├── cdc-consumer/
│   ├── Dockerfile
│   └── app.py
│
├── api/
│   ├── Dockerfile
│   └── server.js
│
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/babysowmya/cdc_project
cd cdc-project
```

### 2️⃣ Run the project

```bash
docker compose up --build
```

---

## 🧪 Testing the Pipeline

### 1️⃣ Insert data into PostgreSQL

```bash
docker exec -it postgres psql -U user -d cdc_db
```

```sql
INSERT INTO products (name, description, price)
VALUES ('Laptop', 'Gaming Laptop', 75000);
```

---

### 2️⃣ Verify logs

```bash
docker logs -f cdc-project-cdc-consumer-1
```

You should see:

```
Connected to DB ✅
Synced data...
```

---

### 3️⃣ Check Meilisearch UI

Open:

```
http://localhost:7700
```

You should see:

* `products` index
* Inserted product data

---

### 4️⃣ Test Real-time API

Open in browser:

```
http://localhost:8000/api/cdc-stream
```

You will see:

```
data: {"table":"products","operation":"UPDATE","timestamp":"..."}
```

---

## 🔧 Key Components

### 🐘 PostgreSQL

* Stores product data
* Logical replication enabled (`wal_level=logical`)

---

### 🐍 CDC Consumer (Python)

* Connects to PostgreSQL
* Fetches latest records
* Sends data to Meilisearch

---

### 🔍 Meilisearch

* Indexes product data
* Enables fast search

---

### 🌐 Node.js API (SSE)

* Streams real-time updates
* Uses Server-Sent Events

---

## 🐳 Docker Commands

### Stop containers

```bash
docker compose down
```

### Remove volumes (reset DB)

```bash
docker compose down -v
```

### View running containers

```bash
docker ps
```

---

## ✅ Output

✔ Data synced from PostgreSQL to Meilisearch
✔ Real-time updates via API
✔ Fully containerized pipeline

---

## 👨‍💻 Author

**Sunkara Sowmya**