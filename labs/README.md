# Three local engineering labs

Each folder is an independent FastAPI service. From this directory use Python 3.12 in a clean virtual environment.

```sh
python -m pip install -r requirements.txt
python -m unittest -v test_labs
python -m uvicorn retrieval.app:app --port 8001
```

Open the matching loopback address in a browser and use **Try it out** under `/docs`. Run each service in its own terminal. Use only synthetic or public inputs. These demos have no authentication.

## Paragraph evidence

At http://127.0.0.1:8001/docs send `{"question":"stock","document":"Sales rose.\n\nStock fell."}` to `POST /answer`. The top extract is paragraph 2. A sparse TF-IDF index ranks English paragraphs by cosine similarity. Zero overlap gives an empty result. Extracts are verbatim and a word match does not guarantee relevance.

## Minute ledger

Run `python -m uvicorn stream.app:app --port 8002`. Send `{"event_id":"sale-1","occurred_at":"2025-01-01T10:00:00Z","cents":1250}` to `POST /events`. Repeat it and check the dashboard at http://127.0.0.1:8002/. One order contributes 12.50. Conflicting replays return 409. Late events update their original UTC minute. SQLite is local to one host and the page polls every five seconds.

## Model gate

Run `python -m mlops.train` followed by `python -m uvicorn mlops.app:app --port 8003`. Post `{"features":[0,1,0,1]}` to `/predict`. Check `/metrics` for the request count and score distribution. Training uses generated features, a fixed split and a validation AUC gate of 0.80. Failed candidates leave the prior JSON artifact intact. Use a single trainer. This is a deployment exercise with no external validation.

For optional experiment tracking install `mlflow-skinny==3.19.0`, `sqlalchemy==2.1.10` and `alembic` then run `python -m mlops.train --track`. The tracking store is local. The container runs retrieval by default. From this directory build with `docker build -t ane-labs .` and run with `docker run --rm -p 127.0.0.1:8001:8001 ane-labs`.

AI-assisted implementation. Review the tests and scope before reusing these examples.
