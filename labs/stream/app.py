"""Replay-safe event ingestion and event-time totals in integer cents."""

import sqlite3
from contextlib import closing
from datetime import timezone
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import AwareDatetime, BaseModel, Field

app = FastAPI(title="Minute ledger")
DB = Path("events.sqlite3")


class Event(BaseModel):
    event_id: str = Field(min_length=1, max_length=96, pattern="^[a-zA-Z0-9_-]+$")
    occurred_at: AwareDatetime
    cents: int = Field(strict=True, ge=1, le=100000000)


def connect():
    db = sqlite3.connect(DB, timeout=10)
    db.execute(
        "CREATE TABLE IF NOT EXISTS events(id TEXT PRIMARY KEY,stamp TEXT NOT NULL,cents INTEGER NOT NULL)"
    )
    db.execute("CREATE INDEX IF NOT EXISTS by_stamp ON events(stamp)")
    return db


@app.post("/events")
def ingest(e: Event):
    stamp = e.occurred_at.astimezone(timezone.utc).isoformat()
    with closing(connect()) as db, db:
        result = db.execute(
            "INSERT OR IGNORE INTO events VALUES(?,?,?)", (e.event_id, stamp, e.cents)
        )
        if not result.rowcount and db.execute(
            "SELECT stamp,cents FROM events WHERE id=?", (e.event_id,)
        ).fetchone() != (stamp, e.cents):
            raise HTTPException(409, "Event ID already has a different payload")
        return {"inserted": bool(result.rowcount)}


@app.get("/minutes")
def minutes():
    with closing(connect()) as db:
        return [
            dict(utc=m, orders=n, cents=c)
            for m, n, c in db.execute(
                "SELECT substr(stamp,1,16),count(*),sum(cents) FROM events GROUP BY 1 ORDER BY 1 DESC LIMIT 60"
            )
        ]


@app.get("/", response_class=HTMLResponse)
def dashboard():
    rows = "".join(
        f"<tr><td>{r['utc']}</td><td>{r['orders']}</td><td>{r['cents'] / 100:,.2f}</td></tr>"
        for r in minutes()
    )
    return (
        '<meta http-equiv="refresh" content="5"><title>Minute ledger</title><style>body{background:#102238;color:white;font:18px system-ui;margin:5%}td,th{padding:10px 24px;text-align:right}th{color:#71e2c4}</style><h1>Latest active minutes</h1><table><tr><th>UTC</th><th>Orders</th><th>Sales</th></tr>'
        + rows
        + "</table>"
    )
