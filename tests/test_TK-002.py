from fastapi.testclient import TestClient
from main import app
import os

client = TestClient(app)

def test_ci_workflow_exists():
    assert os.path.exists('.github/workflows/ci.yml'), "CI workflow file should exist"

def test_ci_workflow_triggers_on_push_and_pr():
    with open('.github/workflows/ci.yml', 'r', encoding='utf-8') as f:
        content = f.read()
    assert 'push:' in content, "Workflow should trigger on push"
    assert 'pull_request:' in content, "Workflow should trigger on pull request"

def test_ci_workflow_contains_test_step():
    with open('.github/workflows/ci.yml', 'r', encoding='utf-8') as f:
        content = f.read()
    assert 'Run tests' in content, "Workflow should include a test execution step"
