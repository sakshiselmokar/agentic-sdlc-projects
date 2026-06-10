from fastapi.testclient import TestClient
from main import app
import os

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_readme_contains_overview():
    assert os.path.exists("README.md"), "README.md should exist"
    with open("README.md", "r", encoding="utf-8") as f:
        content = f.read()
    assert "A browser calculator for students" in content
    assert "## Overview" in content
