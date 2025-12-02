# Docker Deployment

Guide for running QViz with Docker Compose.

## Quick Start

```bash
podman compose up
```

Visit <http://localhost:3000>

## Services

### Backend Service

- **Port**: 8000
- **Image**: Built from `backend/Containerfile`
- **Dependencies**: Python 3.14, ANTLR4, Java
- **Storage**: Named volume `backend-data`

### Frontend Service

- **Port**: 3000
- **Image**: Built from `frontend/Containerfile`
- **Adapter**: SvelteKit Node adapter
- **Depends on**: Backend (waits for health check)

## Architecture

```text
Browser → Frontend (3000) → Backend (8000) → SQLite
          |
          └─> Proxy /v1 requests to backend
```

The frontend server proxies API requests to the backend via internal Docker network.

## Commands

### Start Services

```bash
# Start all services
podman compose up

# Start in background
podman compose up -d

# Rebuild and start
podman compose up --build

# Force rebuild without cache
podman compose up --build --no-cache
```

### Stop Services

```bash
# Stop services
podman compose down

# Stop and remove volumes
podman compose down -v
```

### View Logs

```bash
# All services
podman compose logs -f

# Specific service
podman compose logs -f backend
podman compose logs -f frontend
```

### Execute Commands

```bash
# Backend shell
podman compose exec backend bash

# Frontend shell
podman compose exec frontend sh

# Run backend tests
podman compose exec backend uv run pytest tests/
```

## Building Images

### Backend Image

```bash
podman build -t qviz-backend -f backend/Containerfile backend/
```

Includes:

- Python 3.14 slim
- Java (for ANTLR4)
- ANTLR4 parser generator
- uv package manager
- Generated OpenQASM parser

### Frontend Image

```bash
podman build -t qviz-frontend -f frontend/Containerfile frontend/
```

Multi-stage build:

1. **Builder**: Install deps, build SvelteKit app
2. **Runtime**: Copy build output, install production deps only

## Environment Variables

### Backend

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///./data/qviz.db` | Database connection string |

### Frontend

| Variable | Default | Description |
|----------|---------|-------------|
| `PORT` | `3000` | Frontend server port |
| `ORIGIN` | `http://localhost:3000` | Allowed origin for CORS |
| `BACKEND_URL` | `http://backend:8000` | Backend API URL (internal) |

## Networking

Services communicate via `qviz-network` bridge network.

Internal hostnames:

- `backend` → Backend service
- `frontend` → Frontend service

## Storage

### Named Volume

```bash
# Inspect volume
podman volume inspect qviz_backend-data

# Backup database
podman compose exec backend tar czf - data/ | tar xzf -

# Remove volume
podman compose down -v
```

## Health Checks

Backend includes health check:

```yaml
healthcheck:
  test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
  interval: 10s
  timeout: 5s
  retries: 3
```

Frontend waits for backend health before starting.

## Troubleshooting

### Backend fails to start

```bash
# Check logs
podman compose logs backend

# Verify ANTLR4 installation
podman compose exec backend antlr4 -version

# Verify parser generated
podman compose exec backend ls -la app/parsers/openqasm2/generated/
```

### Frontend cannot connect to backend

```bash
# Check network
podman network inspect qviz_qviz-network

# Test backend from frontend
podman compose exec frontend curl http://backend:8000/health

# Check backend health
podman compose ps
```

### Database permission issues

```bash
# Reset volume
podman compose down -v
podman compose up

# Fix permissions
podman compose exec backend chown -R root:root data/
```

### Port already in use

```bash
# Change ports in compose.yaml
services:
  backend:
    ports:
      - "8080:8000"  # Use 8080 instead
  frontend:
    ports:
      - "3001:3000"  # Use 3001 instead
```

## Production Considerations

### Use external database

Replace SQLite with PostgreSQL:

```yaml
services:
  backend:
    environment:
      DATABASE_URL: postgresql://user:pass@db:5432/qviz

  db:
    image: postgres:16
    environment:
      POSTGRES_DB: qviz
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
    volumes:
      - postgres-data:/var/lib/postgresql/data
```

### Add reverse proxy

Use Caddy or nginx:

```yaml
services:
  caddy:
    image: caddy:2
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./Caddyfile:/etc/caddy/Caddyfile
      - caddy-data:/data
```

### Enable HTTPS

Update `ORIGIN` for HTTPS:

```yaml
services:
  frontend:
    environment:
      ORIGIN: https://qviz.example.com
```

### Resource limits

```yaml
services:
  backend:
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 512M
```

## Image Sizes

- Backend: ~800 MB (includes Java + Python)
- Frontend: ~200 MB (Node runtime + build output)

## Development vs Production

| Aspect | Development | Production |
|--------|-------------|------------|
| Hot reload | Yes (via Vite) | No |
| Build mode | Dev | Production optimized |
| Source maps | Yes | No |
| Minification | No | Yes |
| Adapter | Vite proxy | Node server with proxy |

For development, use local setup instead:

```bash
# Development (no Docker)
cd backend && uv run fastapi dev app/main.py
cd frontend && npm run dev
```
