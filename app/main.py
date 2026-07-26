from fastapi import FastAPI

app = FastAPI(
    title="backstage-generated-inventory-api",
    description="Test FastAPI service generated from the upgraded Backstage template.",
    version="1.0.0",
)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "service": "backstage-generated-inventory-api",
        "status": "running",
        "environment": "development",
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": "backstage-generated-inventory-api",
    }