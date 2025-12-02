from fastapi import FastAPI

app = FastAPI(
    title="QViz API",
    description="Quantum Circuit Visualizer",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy", "version": "0.1.0"}
