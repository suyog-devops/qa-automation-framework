import os
import psycopg2
import redis
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok", "env": os.getenv("APP_ENV", "local")}

@app.get("/db-check")
def db_check():
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "finledger"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres"),
    )
    cur = conn.cursor()
    cur.execute("SELECT 1;")
    result = cur.fetchone()[0]
    cur.close()
    conn.close()
    return {"db_connected": result == 1}

@app.get("/cache-check")
def cache_check():
    r = redis.Redis(host=os.getenv("REDIS_HOST", "localhost"), port=6379)
    r.set("ping", "pong")
    return {"redis_value": r.get("ping").decode("utf-8")}

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
      <head><title>FinLedger Portal</title></head>
      <body>
        <h1>FinLedger Dashboard</h1>
        <form id="tx-form">
          <input id="amount" type="number" placeholder="Amount" />
          <button id="submit-btn" type="button" onclick="document.getElementById('status').innerText='Submitted'">Submit</button>
        </form>
        <p id="status">Ready</p>
      </body>
    </html>
    """
