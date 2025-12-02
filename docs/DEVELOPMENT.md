# Development Guide

Essential information for developing QViz locally.

## Quick Start

```bash
# Using Nix (recommended)
nix develop

# Backend
cd backend
uv sync
bash scripts/generate_parser.sh
uv run fastapi dev app/main.py

# Frontend (separate terminal)
cd frontend
npm install
npm run generate:api
npm run dev
```

Backend: <http://localhost:8000>
Frontend: <http://localhost:5173>

## Using Podman Compose

```bash
# Start services
podman compose up

# Rebuild
podman compose up --build

# Stop
podman compose down
```

Frontend: <http://localhost:3000>
Backend: <http://localhost:8000>

## Testing

```bash
# Backend tests
cd backend
uv run pytest tests/

# With coverage
uv run pytest tests/ --cov=app

# Frontend type checking
cd frontend
npm run check
```

## Code Quality

```bash
# Backend
cd backend
uv run ruff check app/
uv run ruff format app/

# Frontend
cd frontend
npx biome check src/
npx biome check --write src/
```

## Parser Development

After modifying `backend/app/parsers/openqasm2/grammar/OpenQASM2.g4`:

```bash
cd backend
bash scripts/generate_parser.sh
uv run pytest tests/unit/test_parser.py
```

## API Client Regeneration

When backend OpenAPI changes:

```bash
cd frontend
npm run generate:api
```

## Database Reset

```bash
cd backend
rm -f data/qviz.db
```

Database recreates automatically on next backend start.

## Common Tasks

### Add New Gate

1. Parser already supports all OpenQASM 2.0 gates
2. Update `frontend/src/lib/circuitConverter.ts`
3. Update `frontend/src/lib/components/nodes/GateNode.svelte`

### Add API Endpoint

1. Add route in `backend/app/api/routes.py`
2. Add schema in `backend/app/storage/schemas.py`
3. Add repository method in `backend/app/storage/repository.py`
4. Add test in `backend/tests/e2e/test_circuit_flow.py`
5. Regenerate frontend client: `npm run generate:api`

### Add Component

1. Create in `frontend/src/lib/components/`
2. Use Svelte 5 runes syntax
3. Use DaisyUI for styling

## Pre-commit Hooks

Automatically run via Nix flake:

- Ruff (Python)
- Biome (TypeScript/Svelte)
- Markdownlint
- Commitizen

## Troubleshooting

### Backend won't start

```bash
cd backend
rm -rf .venv
uv sync
bash scripts/generate_parser.sh
```

### Frontend API errors

```bash
# Ensure backend is running
curl http://localhost:8000/health

# Regenerate client
cd frontend
npm run generate:api
```

### Parser errors

```bash
cd backend
bash scripts/generate_parser.sh
```

### Database locked

```bash
pkill -f fastapi
rm -f backend/data/qviz.db-shm backend/data/qviz.db-wal
```

## Resources

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [SvelteKit Docs](https://kit.svelte.dev/)
- [OpenQASM 2.0 Spec](https://arxiv.org/pdf/1707.03429v2)
