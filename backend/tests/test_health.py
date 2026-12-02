"""Pruebas del endpoint de disponibilidad."""

import unittest

from fastapi import FastAPI
from fastapi.testclient import TestClient

from backend.api.routes import health


class HealthHttpTests(unittest.TestCase):
    def setUp(self):
        app = FastAPI()
        app.include_router(health.router)
        self.client = TestClient(app)

    def test_health_returns_ok(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})


if __name__ == "__main__":
    unittest.main()
