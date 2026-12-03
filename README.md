# FileChecker developer setup

FileChecker is being built as a static document behavior reporting service. This foundation currently serves only a health endpoint and defines the future report data contract. It does not accept uploads or analyze documents yet. The product reports possible behavior and coverage; it does not certify safety.

## Local setup (Windows PowerShell)

Run these commands from the repository root with Python 3.14 available:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-cache-dir -r requirements.lock
.\.venv\Scripts\python.exe -m pip install --no-cache-dir --no-deps -e .
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m uvicorn filechecker.api.app:app --host 127.0.0.1 --port 8000
```

In another PowerShell terminal, verify the running endpoint:

```powershell
curl.exe --fail http://127.0.0.1:8000/health
```

The expected response is `{"status":"ok"}`. Stop the service with Ctrl+C.

For development checks, install the pinned direct development tools, then run:

```powershell
.\.venv\Scripts\python.exe -m pip install --no-cache-dir -e '.[dev]'
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check src tests
.\.venv\Scripts\python.exe -m ruff format --check src tests
```

The production dependency closure is pinned in `requirements.lock`; direct runtime and development requirements and tool settings are in `pyproject.toml`. The Docker Compose file is a local service skeleton for this health-only stage. Its startup configuration is inspected with `docker compose config --quiet`; full deployment validation belongs to task 7.3.

See [report/API contract v1](docs/api-contract-v1.md) and the [OpenSpec MVP plan](openspec/changes/deliver-filechecker-mvp/tasks.md).
