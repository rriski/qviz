"""End-to-end test for complete circuit flow."""

from datetime import datetime

from fastapi.testclient import TestClient

BELL_STATE = """OPENQASM 2.0;
qreg q[2];
h q[0];
cx q[0], q[1];"""

INVALID_QASM = """OPENQASM 2.0;
qreg q[2]
h q[0];"""


def test_complete_circuit_lifecycle(client: TestClient):
    """Test complete flow: create -> retrieve -> list."""
    response = client.post("/v1/circuits/", json={"qasm_source": BELL_STATE})

    assert response.status_code == 201
    created = response.json()
    assert "id" in created
    assert created["qasm_source"] == BELL_STATE
    assert "ast_json" in created
    assert "version" in created["ast_json"]
    assert "registers" in created["ast_json"]
    assert "gates" in created["ast_json"]

    circuit_id = created["id"]

    get_response = client.get(f"/v1/circuits/{circuit_id}")
    assert get_response.status_code == 200
    retrieved = get_response.json()
    assert retrieved["id"] == circuit_id
    assert retrieved["qasm_source"] == created["qasm_source"]
    assert retrieved["ast_json"] == created["ast_json"]

    list_response = client.get("/v1/circuits/")
    assert list_response.status_code == 200
    circuits = list_response.json()
    assert len(circuits) >= 1
    assert any(c["id"] == circuit_id for c in circuits)


def test_invalid_qasm_returns_400(client: TestClient):
    """Test that invalid QASM returns 400 error."""
    response = client.post("/v1/circuits/", json={"qasm_source": INVALID_QASM})

    assert response.status_code == 400
    error = response.json()
    assert "detail" in error
    assert "Invalid OpenQASM syntax" in error["detail"]


def test_get_nonexistent_circuit_returns_404(client: TestClient):
    """Test that getting non-existent circuit returns 404."""
    response = client.get("/v1/circuits/nonexistent-id")

    assert response.status_code == 404
    error = response.json()
    assert "detail" in error


def test_pagination(client: TestClient):
    """Test circuit list pagination."""
    for i in range(3):
        client.post(
            "/v1/circuits/", json={"qasm_source": f"OPENQASM 2.0;\nqreg q[{i + 1}];"}
        )

    page1 = client.get("/v1/circuits/?skip=0&limit=2")
    assert page1.status_code == 200
    assert len(page1.json()) == 2

    page2 = client.get("/v1/circuits/?skip=2&limit=2")
    assert page2.status_code == 200
    assert len(page2.json()) >= 1


def test_circuits_ordered_newest_first(client: TestClient):
    """Test that circuits are returned in descending order by creation date."""

    circuit_data = []
    for i in range(3):
        response = client.post(
            "/v1/circuits/", json={"qasm_source": f"OPENQASM 2.0;\nqreg q[{i + 1}];"}
        )
        assert response.status_code == 201
        circuit_data.append(response.json())

    list_response = client.get("/v1/circuits/")
    assert list_response.status_code == 200
    circuits = list_response.json()

    test_circuit_ids = {c["id"] for c in circuit_data}
    returned_circuits = [c for c in circuits if c["id"] in test_circuit_ids]

    assert len(returned_circuits) == 3

    for i in range(len(returned_circuits) - 1):
        current_time = datetime.fromisoformat(returned_circuits[i]["created_at"])
        next_time = datetime.fromisoformat(returned_circuits[i + 1]["created_at"])
        assert current_time >= next_time, "Circuits should be ordered newest first"


def test_delete_circuit(client: TestClient):
    """Test complete delete flow: create -> list -> delete -> verify."""
    # Create multiple circuits
    circuit_ids = []
    for i in range(3):
        response = client.post(
            "/v1/circuits/", json={"qasm_source": f"OPENQASM 2.0;\nqreg q[{i + 1}];"}
        )
        assert response.status_code == 201
        circuit_ids.append(response.json()["id"])

    # Verify all circuits exist
    list_response = client.get("/v1/circuits/")
    assert list_response.status_code == 200
    circuits = list_response.json()
    assert len([c for c in circuits if c["id"] in circuit_ids]) == 3

    # Delete one circuit
    delete_response = client.delete(f"/v1/circuits/{circuit_ids[1]}")
    assert delete_response.status_code == 204

    # Verify circuit is removed from list
    list_response = client.get("/v1/circuits/")
    assert list_response.status_code == 200
    circuits = list_response.json()
    remaining_ids = [c["id"] for c in circuits if c["id"] in circuit_ids]
    assert circuit_ids[1] not in remaining_ids
    assert circuit_ids[0] in remaining_ids
    assert circuit_ids[2] in remaining_ids
