# QViz Backend

Quantum Circuit Visualizer - FastAPI Backend

## Quick Start

### Install Dependencies

```bash
uv sync
```

### Run Development Server

```bash
uv run fastapi dev app/main.py
```

The API will be available at http://localhost:8000

### API Documentation

- Interactive API docs (Swagger UI): http://localhost:8000/docs
- Alternative API docs (ReDoc): http://localhost:8000/redoc
- OpenAPI schema: http://localhost:8000/openapi.json

### Health Check

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status": "healthy", "version": "0.1.0"}
```

## Development

### Project Structure

```
backend/
├── app/                  # Main application package
│   ├── __init__.py
│   └── main.py          # FastAPI application
├── pyproject.toml       # Project dependencies
└── README.md           # This file
```

### Adding Dependencies

```bash
uv add <package-name>
```

### Code Quality

```bash
# Format code
uv run ruff format

# Lint code
uv run ruff check

# Type check
uv run ty check
```
