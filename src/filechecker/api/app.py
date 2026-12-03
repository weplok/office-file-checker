from fastapi import FastAPI

app = FastAPI(title="FileChecker", version="0.1.0", docs_url=None, redoc_url=None)


@app.get("/health", tags=["operations"])
def health() -> dict[str, str]:
    return {"status": "ok"}
