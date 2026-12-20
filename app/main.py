"""Small API used to demonstrate a security-focused delivery pipeline."""

from fastapi import FastAPI

app = FastAPI(
    title="DevSecOps Demo API",
    version="0.1.0",
    description="A deliberately small API for demonstrating Secure SDLC controls.",
)


@app.get("/health", tags=["operations"])
def health() -> dict[str, str]:
    """Return a health response suitable for local and CI smoke checks."""
    return {"status": "ok"}


@app.get("/api/v1/greeting/{name}", tags=["demo"])
def greeting(name: str) -> dict[str, str]:
    """Return a simple greeting; FastAPI handles JSON encoding safely."""
    return {"message": f"Hello, {name}!"}
