# API Reference

Complete REST API documentation for QViz backend.

## Base URL

```text
http://localhost:8000
```

## Authentication

Currently no authentication required.

## Endpoints

### Health Check

```http
GET /health
```

Check if the API is running.

#### Response

```json
{
  "status": "healthy",
  "version": "0.1.0"
}
```

#### Status Codes

- `200 OK` - Service is healthy

---

### Create Circuit

```http
POST /v1/circuits/
```

Create a new quantum circuit from OpenQASM 2.0 source code.

#### Request Body

```json
{
  "qasm_source": "OPENQASM 2.0;\nqreg q[2];\nh q[0];\ncx q[0], q[1];"
}
```

#### Parameters

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `qasm_source` | string | Yes | Valid OpenQASM 2.0 source code |

#### Response

```json
{
  "id": "f56bde4c-ce17-483c-9776-b1a734e3696f",
  "qasm_source": "OPENQASM 2.0;\nqreg q[2];\nh q[0];\ncx q[0], q[1];",
  "ast_json": "{\"version\":\"2.0\",\"registers\":[{\"type\":\"qreg\",\"name\":\"q\",\"size\":2}],\"gates\":[{\"gate\":\"h\",\"arguments\":[{\"register_name\":\"q\",\"index\":0}]},{\"gate\":\"cx\",\"arguments\":[{\"register_name\":\"q\",\"index\":0},{\"register_name\":\"q\",\"index\":1}]}]}",
  "created_at": "2025-12-02T09:54:05",
  "updated_at": "2025-12-02T09:54:05"
}
```

#### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `id` | string (uuid) | Unique circuit identifier |
| `qasm_source` | string | Original OpenQASM source |
| `ast_json` | string | Serialized AST as JSON string |
| `created_at` | string (datetime) | Creation timestamp |
| `updated_at` | string (datetime) | Last update timestamp |

#### Status Codes

- `201 Created` - Circuit created successfully
- `400 Bad Request` - Invalid OpenQASM syntax
- `500 Internal Server Error` - Server error

#### Example

```bash
curl -X POST http://localhost:8000/v1/circuits/ \
  -H "Content-Type: application/json" \
  -d '{
    "qasm_source": "OPENQASM 2.0;\nqreg q[2];\nh q[0];\ncx q[0], q[1];"
  }'
```

---

### Get Circuit by ID

```http
GET /v1/circuits/{circuit_id}
```

Retrieve a specific circuit by its ID.

#### Path Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `circuit_id` | string (uuid) | Circuit identifier |

#### Response

```json
{
  "id": "f56bde4c-ce17-483c-9776-b1a734e3696f",
  "qasm_source": "OPENQASM 2.0;\nqreg q[2];\nh q[0];\ncx q[0], q[1];",
  "ast_json": "{\"version\":\"2.0\",\"registers\":[...],\"gates\":[...]}",
  "created_at": "2025-12-02T09:54:05",
  "updated_at": "2025-12-02T09:54:05"
}
```

#### Status Codes

- `200 OK` - Circuit found
- `404 Not Found` - Circuit not found

#### Example

```bash
curl http://localhost:8000/v1/circuits/f56bde4c-ce17-483c-9776-b1a734e3696f
```

---

### List All Circuits

```http
GET /v1/circuits/
```

List all circuits with pagination. Circuits are ordered by creation date (newest first).

#### Query Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `skip` | integer | 0 | Number of records to skip |
| `limit` | integer | 100 | Maximum number of records to return |

#### Response

```json
[
  {
    "id": "f56bde4c-ce17-483c-9776-b1a734e3696f",
    "qasm_source": "OPENQASM 2.0;\nqreg q[2];\nh q[0];\ncx q[0], q[1];",
    "ast_json": "{\"version\":\"2.0\",\"registers\":[...],\"gates\":[...]}",
    "created_at": "2025-12-02T09:54:05",
    "updated_at": "2025-12-02T09:54:05"
  }
]
```

#### Status Codes

- `200 OK` - Successfully retrieved circuits

#### Examples

```bash
# Get first 10 circuits
curl http://localhost:8000/v1/circuits/?limit=10

# Get next page (skip first 10)
curl http://localhost:8000/v1/circuits/?skip=10&limit=10

# Get all circuits (default limit 100)
curl http://localhost:8000/v1/circuits/
```

---

## OpenAPI Documentation

Interactive API documentation is available at:

```text
http://localhost:8000/docs
```

This provides:

- Interactive API explorer
- Request/response schemas
- Try-it-out functionality
- Full OpenAPI specification

---

## Data Models

### CircuitCreate

Request model for creating a circuit.

```json
{
  "qasm_source": "string"
}
```

### CircuitResponse

Response model for circuit operations.

```json
{
  "id": "string (uuid)",
  "qasm_source": "string",
  "ast_json": "string",
  "created_at": "string (datetime)",
  "updated_at": "string (datetime)"
}
```

### AST Structure

The `ast_json` field contains a serialized JSON object with this structure:

```json
{
  "version": "2.0",
  "registers": [
    {
      "type": "qreg",
      "name": "q",
      "size": 2
    }
  ],
  "gates": [
    {
      "gate": "h",
      "arguments": [
        {
          "register_name": "q",
          "index": 0
        }
      ]
    },
    {
      "gate": "cx",
      "arguments": [
        {
          "register_name": "q",
          "index": 0
        },
        {
          "register_name": "q",
          "index": 1
        }
      ]
    }
  ]
}
```

#### AST Fields

| Field | Type | Description |
|-------|------|-------------|
| `version` | string | OpenQASM version (always "2.0") |
| `registers` | array | List of quantum/classical registers |
| `gates` | array | List of gate operations |

#### Register Fields

| Field | Type | Description |
|-------|------|-------------|
| `type` | string | Register type ("qreg" or "creg") |
| `name` | string | Register name |
| `size` | integer | Number of qubits/bits |

#### Gate Fields

| Field | Type | Description |
|-------|------|-------------|
| `gate` | string | Gate name (h, x, y, z, s, t, cx, cz, etc.) |
| `arguments` | array | List of gate arguments (qubits) |

#### Gate Argument Fields

| Field | Type | Description |
|-------|------|-------------|
| `register_name` | string | Name of the register |
| `index` | integer | Qubit index in register |

---

## Error Responses

### 400 Bad Request

Invalid request, typically malformed OpenQASM syntax.

```json
{
  "detail": "Invalid OpenQASM syntax: mismatched input 'h' expecting SEMICOLON"
}
```

### 404 Not Found

Requested resource not found.

```json
{
  "detail": "Circuit f56bde4c-ce17-483c-9776-b1a734e3696f not found"
}
```

### 500 Internal Server Error

Server error.

```json
{
  "detail": "Server error: <error message>"
}
```

---

## Supported Gates

The parser supports all standard OpenQASM 2.0 gates:

### Single-Qubit Gates

- `h` - Hadamard
- `x` - Pauli-X (NOT)
- `y` - Pauli-Y
- `z` - Pauli-Z
- `s` - Phase gate
- `t` - T gate
- `sdg` - S dagger
- `tdg` - T dagger

### Two-Qubit Gates

- `cx` - Controlled-X (CNOT)
- `cz` - Controlled-Z
- `cy` - Controlled-Y
- `swap` - SWAP

### Measurement

- `measure` - Measurement operation

---

## Rate Limiting

Currently no rate limiting implemented.

---

## Versioning

API version is included in the URL path: `/v1/circuits/`

Breaking changes will increment the version number.

---

## CORS

CORS is enabled for all origins in development mode.

---

## Content Type

All requests and responses use `application/json`.

---

## Example Workflows

### Create and Retrieve Circuit

```bash
# 1. Create circuit
CIRCUIT_ID=$(curl -s -X POST http://localhost:8000/v1/circuits/ \
  -H "Content-Type: application/json" \
  -d '{"qasm_source": "OPENQASM 2.0;\nqreg q[2];\nh q[0];\ncx q[0], q[1];"}' \
  | jq -r '.id')

# 2. Retrieve circuit
curl http://localhost:8000/v1/circuits/$CIRCUIT_ID | jq
```

### Upload Multiple Circuits

```bash
# GHZ State
curl -X POST http://localhost:8000/v1/circuits/ \
  -H "Content-Type: application/json" \
  -d '{"qasm_source": "OPENQASM 2.0;\nqreg q[3];\nh q[0];\ncx q[0], q[1];\ncx q[0], q[2];"}'

# Teleportation
curl -X POST http://localhost:8000/v1/circuits/ \
  -H "Content-Type: application/json" \
  -d '{"qasm_source": "OPENQASM 2.0;\nqreg q[3];\ncreg c[2];\nh q[1];\ncx q[1], q[2];\ncx q[0], q[1];\nh q[0];\nmeasure q[0] -> c[0];\nmeasure q[1] -> c[1];"}'
```

### List Recent Circuits

```bash
# Get 5 most recent circuits
curl "http://localhost:8000/v1/circuits/?limit=5" | jq
```
