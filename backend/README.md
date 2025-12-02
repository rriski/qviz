# QViz Backend

Quantum Circuit Visualizer - FastAPI Backend

## Quick Start

```bash
uv sync
bash scripts/generate_parser.sh
uv run fastapi dev app/main.py
```

Visit <http://localhost:8000/docs> for API documentation.

## Development

```bash
# Run tests
uv run pytest tests/

# Run tests with coverage
uv run pytest tests/ --cov=app --cov-report=term-missing

# Generate HTML coverage report
uv run pytest tests/ --cov=app --cov-report=html
open htmlcov/index.html

# Code quality
uv run ruff check app/
uv run ruff format app/

# Generate parser
bash scripts/generate_parser.sh
```

## API Endpoints

### POST /v1/circuits/

```bash
curl -X POST http://localhost:8000/v1/circuits/ \
  -H "Content-Type: application/json" \
  -d '{"qasm_source": "OPENQASM 2.0;\nqreg q[2];\nh q[0];\ncx q[0], q[1];"}'
```

### GET /v1/circuits/{id}

```bash
curl http://localhost:8000/v1/circuits/{id}
```

### GET /v1/circuits/

```bash
curl http://localhost:8000/v1/circuits/
```

## Project Structure

```txt
app/
├── main.py              # FastAPI application
├── config.py            # Configuration
├── api/                 # API layer
│   ├── dependencies.py
│   └── routes.py
├── storage/             # Database layer
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── repository.py
└── parsers/             # Parser layer
    ├── models/
    │   └── ast.py
    └── openqasm2/
        ├── grammar/
        ├── generated/
        ├── visitor.py
        └── parser.py
```

## Configuration

Create `.env` file:

```bash
DATABASE_URL=sqlite:///./data/qviz.db
```

## References

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [OpenQASM 2.0 Spec](https://arxiv.org/pdf/1707.03429v2)
- [ANTLR4](https://github.com/antlr/antlr4)
