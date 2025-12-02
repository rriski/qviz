# QViz Frontend

Quantum Circuit Visualizer - SvelteKit Frontend

## Quick Start

```bash
npm install
npm run generate:api  # Backend must be running on :8000
npm run dev
```

Visit <http://localhost:5173>

## Development

```bash
# Run dev server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Type checking
npm run check

# Regenerate API client (when backend OpenAPI changes)
npm run generate:api

# Linting and formatting
npx biome check src/
npx biome check --write src/
```

## Project Structure

```txt
src/
├── routes/
│   ├── +layout.svelte           # Root layout with QueryClient
│   ├── +page.svelte             # Circuit list page
│   └── circuits/[id]/
│       ├── +page.svelte         # Circuit detail page
│       └── +page.ts             # Load function
├── lib/
│   ├── components/
│   │   ├── CircuitList.svelte   # Grid of circuit cards
│   │   ├── StaticCircuit.svelte # Non-interactive diagram
│   │   ├── UploadModal.svelte   # QASM upload modal
│   │   └── nodes/               # Custom Svelte Flow nodes
│   │       ├── GateNode.svelte
│   │       ├── ControlNode.svelte
│   │       ├── TargetNode.svelte
│   │       └── QubitLabelNode.svelte
│   ├── api/
│   │   ├── generated/           # Auto-generated from OpenAPI
│   │   └── client.ts
│   ├── circuitConverter.ts      # AST → Svelte Flow converter
│   ├── ast.ts                   # Type definitions
│   └── queryClient.ts           # TanStack Query config
├── app.css                      # Global styles
└── app.html                     # HTML template
```

## Circuit Visualization

The app converts OpenQASM AST to an interactive node-based diagram:

```typescript
// Input AST
{
  "version": "2.0",
  "registers": [{"type": "qreg", "name": "q", "size": 2}],
  "gates": [
    {"gate": "h", "arguments": [{"register_name": "q", "index": 0}]},
    {"gate": "cx", "arguments": [
      {"register_name": "q", "index": 0},
      {"register_name": "q", "index": 1}
    ]}
  ]
}

// Output: Svelte Flow nodes
- Qubit labels (q[0], q[1])
- Gate nodes (H, X, Y, Z, S, T)
- Control nodes (•)
- Target nodes (⊕)
- Edges connecting gates on qubit wires
```

Layout algorithm:

- Qubits arranged vertically (80px spacing)
- Gates arranged horizontally in columns (120px spacing)
- Multi-qubit gates connected with vertical lines

## Configuration

Vite proxy forwards `/v1` requests to backend:

```javascript
// vite.config.js
server: {
  proxy: {
    '/v1': {
      target: 'http://localhost:8000',
      changeOrigin: true
    }
  }
}
```

## Type Safety

API client is auto-generated from backend OpenAPI spec:

```bash
npm run generate:api
```

This creates type-safe query hooks and SDK functions in `src/lib/api/generated/`.

## Tech Stack

- SvelteKit 5
- Svelte 5 (runes mode)
- TailwindCSS 4
- DaisyUI 5
- Svelte Flow
- TanStack Query
- OpenAPI-TS

## References

- [SvelteKit Docs](https://kit.svelte.dev/)
- [Svelte Flow](https://svelteflow.dev/)
- [TanStack Query](https://tanstack.com/query/)
- [DaisyUI](https://daisyui.com/)
