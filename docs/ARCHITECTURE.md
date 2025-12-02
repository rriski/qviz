# QViz Architecture

System architecture for the Quantum Circuit Visualizer.

## System Overview

```mermaid
graph LR
    Browser --> Frontend
    Frontend --> Backend
    Backend --> SQLite
```

### Components

- Browser: User interface
- Frontend: SvelteKit app (port 3000)
- Backend: FastAPI server (port 8000)
- SQLite: File-based database

## Request Flow

### List Circuits

```mermaid
sequenceDiagram
    Browser->>Frontend: GET /circuits
    Frontend->>Backend: GET /v1/circuits/
    Backend->>SQLite: SELECT * FROM circuits
    SQLite-->>Backend: Circuit[]
    Backend-->>Frontend: Circuit[] + AST JSON
    Frontend-->>Browser: Render list
```

### View Circuit

```mermaid
sequenceDiagram
    Browser->>Frontend: GET /circuits/{id}
    Frontend->>Backend: GET /v1/circuits/{id}
    Backend->>SQLite: SELECT WHERE id = ?
    SQLite-->>Backend: Circuit + AST
    Backend-->>Frontend: Circuit JSON
    Frontend->>Frontend: Parse AST
    Frontend->>Frontend: Convert to nodes/edges
    Frontend-->>Browser: Render diagram
```

### Upload Circuit

```mermaid
sequenceDiagram
    Browser->>Frontend: POST QASM source
    Frontend->>Backend: POST /v1/circuits/
    Backend->>Backend: Parse with ANTLR4

    alt Valid QASM
        Backend->>SQLite: INSERT circuit
        SQLite-->>Backend: ID
        Backend-->>Frontend: 201 Created
        Frontend-->>Browser: Success
    else Invalid QASM
        Backend-->>Frontend: 400 Error
        Frontend-->>Browser: Show error
    end
```

## Backend Structure

```text
backend/app/
├── main.py              # FastAPI app
├── api/
│   ├── routes.py        # Endpoints
│   └── dependencies.py  # DI
├── storage/
│   ├── models.py        # SQLAlchemy models
│   ├── repository.py    # CRUD operations
│   └── schemas.py       # Pydantic schemas
└── parsers/
    └── openqasm2/
        ├── parser.py    # ANTLR4 wrapper
        └── visitor.py   # AST builder
```

**Flow**: `routes.py` → `repository.py` → `models.py` → SQLite

## Frontend Structure

```text
frontend/src/
├── routes/
│   ├── +page.svelte           # List view
│   └── circuits/[id]/
│       └── +page.svelte       # Detail view
├── lib/
│   ├── components/
│   │   ├── CircuitList.svelte
│   │   ├── StaticCircuit.svelte
│   │   └── UploadModal.svelte
│   ├── circuitConverter.ts    # AST → nodes/edges
│   └── api/generated/         # OpenAPI client
└── hooks.server.ts            # API proxy
```

**Flow**: Page → TanStack Query → API Client → Backend

## Circuit Visualization

AST is converted to Svelte Flow nodes:

1. **Qubit labels** - One per qubit (vertical spacing)
2. **Gate nodes** - Single-qubit gates (H, X, Y, Z, S, T)
3. **Control nodes** - Control dots for multi-qubit gates
4. **Target nodes** - Target symbols (⊕)
5. **Edges** - Wire connections between nodes

Layout: Horizontal timeline (left to right), vertical qubit tracks.

## API Contract

### Endpoints

- `POST /v1/circuits/` - Create circuit (201/400)
- `GET /v1/circuits/` - List all circuits (200)
- `GET /v1/circuits/{id}` - Get circuit (200/404)
- `GET /health` - Health check (200)

### Data Flow

```text
QASM Source → Parser → AST → JSON → SQLite
SQLite → JSON → Frontend → Converter → Svelte Flow → Display
```

## Type Safety

OpenAPI spec (`/openapi.json`) is used to generate TypeScript types:

```bash
npm run generate:api
```

Creates:

- Type definitions
- TanStack Query hooks
- SDK functions

All API calls are fully typed from backend to frontend.

## Deployment

### Development

- Backend: `uv run fastapi dev app/main.py`
- Frontend: `npm run dev`
- Vite proxy forwards `/v1` to backend

### Production (Docker)

- Backend container with ANTLR4 + Java
- Frontend container with Node adapter
- Bridge network for inter-service communication
- Named volume for database persistence

## Key Design Decisions

- **Repository pattern** - Separates data access from business logic
- **Type-safe API** - Generated from OpenAPI, no manual typing
- **Static visualization** - Non-interactive display, read-only
- **Server-side proxy** - Frontend proxies `/v1` to backend in production
- **SQLite** - Simple, file-based, sufficient for prototype scale
