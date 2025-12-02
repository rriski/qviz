from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

from app.api.routes import router as circuits_router

app = FastAPI(
    title="QViz API",
    description="Quantum Circuit Visualizer",
    version="0.1.0",
    docs_url=None,  # Disable Swagger UI
    redoc_url=None,  # Disable ReDoc
)

app.include_router(circuits_router)


@app.get("/docs", include_in_schema=False)
async def scalar_html():
    """API documentation (Scalar)."""
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )


@app.get("/health")
def health_check() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy", "version": "0.1.0"}
