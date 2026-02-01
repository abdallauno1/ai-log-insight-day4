# ai-log-insight

AI-powered log analysis project built incrementally with a DevOps and software engineering mindset.

The goal of this project is to demonstrate how traditional log ingestion and observability pipelines can be progressively enhanced with AI techniques such as vector embeddings, semantic search, and retrieval-based analysis to support incident investigation and root-cause analysis.

This is not a black-box AI demo, but a pragmatic, explainable system designed around real operational workflows.

---

## Project Overview

`ai-log-insight` ingests structured application logs, stores them persistently, and allows operators to:

- search logs using semantic similarity instead of keywords
- retrieve relevant log context across services
- ask high-level incident questions and receive evidence-backed insights

The project evolves step by step, from basic ingestion to AI-assisted analysis.

---

## Final Architecture (Day 4)

![ai-log-insight Architecture](./ai-log-insight-day4-diagram.png)

### Core Components

- **Ingestion Service**
  - Python-based service
  - Sends structured JSON logs to the backend API
  - Simulates logs produced by multiple application services

- **API Service**
  - Built with FastAPI
  - Responsibilities:
    - Persist logs into SQLite
    - Generate embeddings from log messages
    - Index embeddings using FAISS
    - Retrieve relevant logs for analysis
    - Produce root-cause insights based on retrieved context

- **Storage Layer**
  - SQLite for structured log persistence
  - FAISS for vector similarity search

- **Dashboard**
  - Minimal UI served via Nginx
  - Allows operators to ask incident-related questions
  - Displays retrieved evidence and analysis results

---

## How the System Works

### 1. Log Ingestion
Logs are sent to the backend via:

POST /logs


Each log is:
- stored in SQLite
- converted into a vector embedding
- indexed in FAISS for similarity search

---

### 2. Semantic Retrieval
When a query or question is submitted, the system:

- embeds the query text
- retrieves the most semantically similar logs from FAISS
- fetches the corresponding log entries from SQLite

---

### 3. RAG-style Analysis (Day 4)
The retrieved logs are used as **context** to build a structured analysis response.

The analysis endpoint:


POST /logs/analyze


Returns:
- the original question
- a possible root-cause explanation
- the supporting log evidence

This follows a Retrieval-Augmented pattern, keeping reasoning grounded in real log data.

---

## API Endpoints

### Health Check

GET /health


---

### Log Ingestion


POST /logs


Example payload:
```json
{
  "timestamp": "2026-01-28T12:00:00Z",
  "level": "ERROR",
  "service": "payment",
  "message": "Payment timeout from gateway"
}

Incident Analysis
POST /logs/analyze


Example payload:

{
  "question": "Why did the payment service fail?",
  "k": 5
}

Tech Stack

Python 3.11

FastAPI + Uvicorn

SQLite (persistent log storage)

FAISS (vector similarity search)

SentenceTransformers (text embeddings)

NumPy

Docker

Docker Compose

Nginx (dashboard)

Repository Structure
ai-log-insight/
│
├── api/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── ingestion-service/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── dashboard/
│   ├── index.html
│   └── Dockerfile
│
├── docker-compose.yml
├── ai-log-insight-day4-diagram.png
└── README.md

How to Run

Requirements:

Docker

Docker Compose

Run locally:

docker-compose up --build

Access

API health:

http://localhost:8000/health


Dashboard:

http://localhost:8080


From the dashboard, you can submit questions such as:

Why did the payment service fail?

What caused repeated payment retries?

Which service is responsible for the incident?

Design Choices

SQLite is used for simplicity while still providing realistic persistence.

FAISS enables fast and explainable semantic retrieval.

The system favors clarity and debuggability over complex orchestration.

AI is used as an enhancement layer, not as a replacement for observability fundamentals.

Limitations

Single-node setup

No authentication or authorization

No distributed tracing

Analysis logic is heuristic (no external LLM yet)

These limitations are intentional to keep the project focused and explainable.

Author

Abdalla Mady
Software Developer & DevOps Engineer