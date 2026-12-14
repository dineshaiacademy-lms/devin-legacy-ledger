from fastapi import FastAPI

from app.routers import entries

app = FastAPI(title="Legacy Ledger Service", version="0.1.0")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


app.include_router(entries.router)
