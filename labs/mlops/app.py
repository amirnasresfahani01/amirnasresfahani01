import json
import math
from pathlib import Path

from fastapi import FastAPI, HTTPException, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest
from pydantic import BaseModel, Field

app = FastAPI(title="Model gate")
COUNT = Counter("lab_predictions", "Completed predictions")
SCORE = Histogram(
    "lab_probability", "Predicted probabilities", buckets=(0.1, 0.25, 0.5, 0.75, 0.9, 1)
)
MODEL = Path("model.json")


class Request(BaseModel):
    features: list[float] = Field(min_length=4, max_length=4)


@app.post("/predict")
def predict(q: Request):
    if not all(abs(v) <= 100 for v in q.features):
        raise HTTPException(422, "Feature outside demo bounds")
    if not MODEL.exists():
        raise HTTPException(503, "Train first")
    m = json.loads(MODEL.read_text())
    z = m["bias"] + sum(w * x for w, x in zip(m["weights"], q.features, strict=True))
    p = 1 / (1 + math.exp(-max(-500, min(500, z))))
    COUNT.inc()
    SCORE.observe(p)
    return {"probability": p, "validation_auc": m["auc"]}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
