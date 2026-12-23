from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from fastapi.testclient import TestClient
from mlops import app as service
from mlops.train import train
from retrieval import app as docs
from stream import app as events


class Labs(TestCase):
    def test_citations_and_abstention(self):
        client = TestClient(docs.app)

        def ask(q):
            return client.post(
                "/answer",
                json={"document": "Sales rose.\n\nStock fell.", "question": q},
            ).json()

        self.assertEqual(ask("Stock")["sources"][0]["paragraph"], 2)
        self.assertIsNone(ask("transport")["answer"])

    def test_replays_and_conflicts(self):
        client = TestClient(events.app)
        with TemporaryDirectory() as d, patch.object(events, "DB", Path(d) / "ledger"):
            e = dict(event_id="one", occurred_at="2025-01-01T01:00:00+01:00", cents=200)
            self.assertTrue(client.post("/events", json=e).json()["inserted"])
            self.assertFalse(client.post("/events", json=e).json()["inserted"])
            self.assertEqual(
                client.post("/events", json=dict(e, cents=3)).status_code, 409
            )
            self.assertEqual(
                client.get("/minutes").json(),
                [dict(utc="2025-01-01T00:00", orders=1, cents=200)],
            )
            self.assertIn("2.00", client.get("/").text)

    def test_gate_and_metrics(self):
        client = TestClient(service.app)
        with (
            TemporaryDirectory() as d,
            patch.object(service, "MODEL", Path(d) / "model.json"),
        ):
            q = {"features": [0, 1, 0, 1]}
            self.assertEqual(client.post("/predict", json=q).status_code, 503)
            train(service.MODEL)
            before = service.MODEL.read_bytes()
            with self.assertRaises(ValueError):
                train(service.MODEL, threshold=1.01)
            self.assertEqual(service.MODEL.read_bytes(), before)
            self.assertTrue(
                0 < client.post("/predict", json=q).json()["probability"] < 1
            )
            self.assertIn("lab_predictions_total", client.get("/metrics").text)
