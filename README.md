# QViz - Quantum Circuit Visualizer

Web application for visualizing quantum circuits from OpenQASM 2.0.

## Features

- Parse and validate OpenQASM 2.0 circuits
- Interactive circuit visualization with node-based diagrams
- Store and retrieve circuits via REST API
- Type-safe frontend with auto-generated API client

## Quick Start

### Using Podman Compose

```bash
podman compose up
```

Visit <http://localhost:3000>

### Manual Setup

```bash
# Start backend
cd backend
uv sync
bash scripts/generate_parser.sh
uv run fastapi dev app/main.py

# Start frontend (in another terminal)
cd frontend
npm install
npm run generate:api
npm run dev
```

Visit <http://localhost:5173>

## Architecture

- **Backend**: FastAPI with ANTLR4 parser, SQLite storage
- **Frontend**: SvelteKit with Svelte Flow visualization
- **API**: REST with OpenAPI documentation

## Project Structure

```text
qviz/
├── backend/          # FastAPI backend
│   ├── app/
│   │   ├── api/      # REST endpoints
│   │   ├── parsers/  # OpenQASM parser
│   │   └── storage/  # Database layer
│   └── tests/
├── frontend/         # SvelteKit frontend
│   └── src/
│       ├── routes/   # Pages
│       └── lib/      # Components and utilities
├── docs/             # Documentation
└── compose.yaml      # Podman Compose configuration
```

## Documentation

- [Architecture Overview](docs/ARCHITECTURE.md)
- [Development Guide](docs/DEVELOPMENT.md)
- [API Reference](docs/API.md)
- [Container Deployment](docs/CONTAINER.md)
- [Backend README](backend/README.md)
- [Frontend README](frontend/README.md)

## Tech Stack

### Backend

- Python 3.14
- FastAPI
- ANTLR4
- SQLAlchemy
- Pydantic

### Frontend

- SvelteKit 5
- Svelte 5
- TailwindCSS 4
- DaisyUI
- Svelte Flow
- TanStack Query

## Example Usage

```bash
# Create circuit
curl -X POST http://localhost:8000/v1/circuits/ \
  -H "Content-Type: application/json" \
  -d '{"qasm_source": "OPENQASM 2.0;\nqreg q[2];\nh q[0];\ncx q[0], q[1];"}'

# List circuits
curl http://localhost:8000/v1/circuits/
```

## Development

See [DEVELOPMENT.md](docs/DEVELOPMENT.md) for detailed instructions.

### Backend Tests

```bash
cd backend
uv run pytest tests/ --cov=app
```

### Frontend Type Checking

```bash
cd frontend
npm run check
```

## Nix Development Environment

```bash
nix develop
```

Provides:

- Python 3.14 with uv
- Node.js 24
- ANTLR4
- Pre-commit hooks

## OpenQASM 2.0 Support

Supports standard gates:

- Single-qubit: H, X, Y, Z, S, T
- Two-qubit: CX, CZ, SWAP
- Measurements

## License

See LICENSE file.

## References

- [OpenQASM 2.0 Specification](https://arxiv.org/pdf/1707.03429v2)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SvelteKit Documentation](https://kit.svelte.dev/)
- [Svelte Flow Documentation](https://svelteflow.dev/)
