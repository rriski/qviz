# Agent Development

QViz is a quantum circuit visualizer built with AI assistance. This file helps agents understand the codebase.

## What This Is

Web application for visualizing OpenQASM 2.0 quantum circuits:

- Backend: FastAPI with ANTLR4 parser, SQLite storage
- Frontend: SvelteKit with Svelte Flow visualization
- Deployment: Podman Compose

## Project Structure

```text
qviz/
├── backend/              # Python 3.14, FastAPI
│   ├── app/
│   │   ├── api/         # REST endpoints (routes.py)
│   │   ├── storage/     # Database (repository.py, models.py)
│   │   └── parsers/     # OpenQASM parser (ANTLR4)
│   └── tests/           # pytest tests
├── frontend/            # SvelteKit, Svelte 5
│   └── src/
│       ├── routes/      # Pages (+page.svelte)
│       └── lib/         # Components, API client
└── docs/                # Documentation
```

## Key Files

- `backend/app/api/routes.py` - API endpoints
- `backend/app/storage/repository.py` - Database operations
- `backend/app/parsers/openqasm2/parser.py` - QASM parsing
- `frontend/src/lib/circuitConverter.ts` - AST to diagram conversion
- `frontend/src/lib/components/StaticCircuit.svelte` - Circuit visualization

## Documentation

Before making changes, read:

- [ARCHITECTURE.md](docs/ARCHITECTURE.md) - System design and request flows
- [DEVELOPMENT.md](docs/DEVELOPMENT.md) - Setup and common tasks
- [API.md](docs/API.md) - REST API reference

## Quick Start

```bash
# Backend
cd backend
uv sync
bash scripts/generate_parser.sh
uv run fastapi dev app/main.py

# Frontend
cd frontend
npm install
npm run generate:api
npm run dev
```

## Common Tasks

**Add gate support**: Update `circuitConverter.ts` and `GateNode.svelte`

**Add API endpoint**: Update `routes.py`, `repository.py`, `schemas.py`, then regenerate frontend client

**Fix parser**: Edit grammar in `backend/app/parsers/openqasm2/grammar/`, run `scripts/generate_parser.sh`

**Update API client**: `cd frontend && npm run generate:api`

## Code Style

- Backend: Ruff (formatter + linter)
- Frontend: Biome (formatter + linter)
- Pre-commit hooks enforce style
- Use existing patterns in codebase

## Testing

```bash
# Backend
cd backend && uv run pytest tests/

# Frontend
cd frontend && npm run check
```

## Agent Tips

1. Inspect actual code before suggesting changes
2. Follow existing patterns and file organization
3. Keep changes minimal and focused
4. Run tests after changes
5. Update relevant documentation
6. Use linters, not LLMs, for formatting

## What Works Well

- Type safety (Pydantic, TypeScript, OpenAPI auto-generation)
- Simple tooling (uv, npm, Nix)
- Clear separation (backend/frontend)
- Static analysis catches issues early
