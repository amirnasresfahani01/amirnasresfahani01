"""Local, extractive question answering with paragraph citations."""

from fastapi import FastAPI
from pydantic import BaseModel, Field
from sklearn.feature_extraction.text import TfidfVectorizer

app = FastAPI(title="Paragraph evidence")


class Query(BaseModel):
    question: str = Field(min_length=2, max_length=500)
    document: str = Field(min_length=2, max_length=100000)
    k: int = Field(default=3, ge=1, le=10)


@app.post("/answer")
def answer(q: Query):
    paragraphs = [p.strip() for p in q.document.split("\n\n") if p.strip()]
    if not paragraphs:
        return {"answer": None, "sources": []}
    index = TfidfVectorizer(
        ngram_range=(1, 2), stop_words="english", max_features=30000
    )
    try:
        matrix = index.fit_transform(paragraphs)
    except ValueError:
        return {"answer": None, "sources": []}
    scores = (matrix @ index.transform([q.question]).T).toarray().ravel()
    hits = [
        {
            "paragraph": int(i) + 1,
            "text": paragraphs[i],
            "score": round(float(scores[i]), 5),
        }
        for i in (-scores).argsort(kind="stable")[: q.k]
        if scores[i] > 0
    ]
    return {"answer": hits[0]["text"] if hits else None, "sources": hits}
