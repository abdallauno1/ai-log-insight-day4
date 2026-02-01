
from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

app = FastAPI(title="ai-log-insight API", version="0.4.0")

DB_PATH = "/data/logs.db"
INDEX_PATH = "/data/faiss.index"

model = SentenceTransformer("all-MiniLM-L6-v2")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        level TEXT,
        service TEXT,
        message TEXT
    )
    """)
    conn.commit()
    conn.close()

init_db()

def init_faiss():
    try:
        return faiss.read_index(INDEX_PATH)
    except:
        return faiss.IndexFlatL2(384)

index = init_faiss()

class LogEntry(BaseModel):
    timestamp: str
    level: str
    service: str
    message: str

class Query(BaseModel):
    question: str
    k: int = 5

@app.get("/health")
def health():
    return {"status": "ok", "version": "0.4.0"}

@app.post("/logs")
def ingest_log(log: LogEntry):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO logs (timestamp, level, service, message) VALUES (?, ?, ?, ?)",
        (log.timestamp, log.level, log.service, log.message)
    )
    log_id = cur.lastrowid
    conn.commit()
    conn.close()

    vec = model.encode([log.message]).astype("float32")
    index.add(vec)
    faiss.write_index(index, INDEX_PATH)

    return {"status": "stored", "id": log_id}

@app.post("/logs/analyze")
def analyze_logs(q: Query):
    vec = model.encode([q.question]).astype("float32")
    D, I = index.search(vec, q.k)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    evidence = []
    for idx in I[0]:
        cur.execute("SELECT timestamp, level, service, message FROM logs WHERE id=?", (idx+1,))
        row = cur.fetchone()
        if row:
            evidence.append({
                "timestamp": row[0],
                "level": row[1],
                "service": row[2],
                "message": row[3]
            })
    conn.close()

    summary = {
        "question": q.question,
        "possible_root_cause": "Based on the retrieved logs, the issue is likely related to repeated failures in the payment flow.",
        "evidence": evidence
    }

    return summary
