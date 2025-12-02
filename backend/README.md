# QViz Backend

Quantum Circuit Visualizer - FastAPI Backend

## Quick Start

```bash
# Install dependencies
uv sync

# Generate parser (requires antlr4)
./scripts/generate_parser.sh

# Run development server
uv run fastapi dev app/main.py
```

Visit http://localhost:8000/docs for API documentation.

## Project Structure

```
app/
├── main.py              # FastAPI application
├── config.py            # Configuration
├── storage/             # Database models and repository
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── repository.py
└── parsers/
    └── openqasm2/
        ├── grammar/     # OpenQASM 2.0 grammar
        └── generated/   # ANTLR4 generated parser
```

## Configuration

Set environment variables or create `.env` file:

```bash
DATABASE_URL=sqlite:///./data/qviz.db
DEBUG=false
```

## Database

SQLite database at `data/qviz.db` with `circuits` table:
- `id` - UUID primary key
- `qasm_source` - Original OpenQASM code
- `ast_json` - Parsed abstract syntax tree
- `created_at`, `updated_at` - Timestamps

## Development

```bash
# Add dependencies
uv add <package>

# Code quality
uv run ruff format
uv run ruff check
uv run ty check

# Run tests
uv run pytest
```

## Parser

OpenQASM 2.0 parser built with ANTLR4. Supports:
- Quantum/classical registers
- Basic gates (h, cx, x, y, z, etc.)
- Gate declarations
- Measurements and barriers

Regenerate parser after grammar changes:
```bash
./scripts/generate_parser.sh
```

## References

- [OpenQASM 2.0 Spec](https://arxiv.org/pdf/1707.03429v2)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [ANTLR4](https://github.com/antlr/antlr4)
