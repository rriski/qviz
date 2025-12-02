"""API routes for circuit operations."""

from fastapi import APIRouter, Depends, HTTPException, status

from app.api.dependencies import get_repository
from app.parsers.openqasm2 import ParseError, parse_qasm
from app.storage.repository import CircuitRepository
from app.storage.schemas import CircuitCreate, CircuitResponse, ErrorResponse

router = APIRouter(prefix="/v1/circuits", tags=["circuits"])


@router.post(
    "/",
    response_model=CircuitResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {
            "model": ErrorResponse,
            "description": "Invalid OpenQASM syntax",
        },
        500: {
            "model": ErrorResponse,
            "description": "Server error",
        },
    },
)
def create_circuit(
    circuit_data: CircuitCreate,
    repository: CircuitRepository = Depends(get_repository),
):
    """
    Create a new quantum circuit.

    Parses OpenQASM source code, validates syntax, and stores in database.

    Args:
        circuit_data: Circuit creation data with QASM source
        repository: Circuit repository

    Returns:
        Created circuit with ID and parsed AST

    Raises:
        HTTPException 400: Invalid OpenQASM syntax
        HTTPException 500: Server error
    """
    try:
        # Parse and validate OpenQASM
        ast = parse_qasm(circuit_data.qasm_source)

        # Serialize AST to JSON
        ast_json = ast.to_json()

        # Store in database
        circuit = repository.create(circuit_data, ast_json)

        return CircuitResponse.model_validate(circuit)

    except ParseError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid OpenQASM syntax: {str(e)}",
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Server error: {str(e)}",
        )


@router.get("/{circuit_id}", response_model=CircuitResponse)
def get_circuit(
    circuit_id: str,
    repository: CircuitRepository = Depends(get_repository),
):
    """
    Get circuit by ID.

    Args:
        circuit_id: Circuit UUID
        repository: Circuit repository

    Returns:
        Circuit details with QASM source and AST

    Raises:
        HTTPException 404: Circuit not found
    """
    circuit = repository.get_by_id(circuit_id)

    if circuit is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Circuit {circuit_id} not found",
        )

    return CircuitResponse.model_validate(circuit)


@router.get("/", response_model=list[CircuitResponse])
def list_circuits(
    skip: int = 0,
    limit: int = 100,
    repository: CircuitRepository = Depends(get_repository),
):
    """
    List all circuits with pagination.

    Args:
        skip: Number of records to skip (default: 0)
        limit: Maximum number of records to return (default: 100)
        repository: Circuit repository

    Returns:
        List of circuits
    """
    circuits = repository.list_all(skip=skip, limit=limit)
    return [CircuitResponse.model_validate(c) for c in circuits]


@router.delete("/{circuit_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_circuit(
    circuit_id: str,
    repository: CircuitRepository = Depends(get_repository),
):
    """
    Delete circuit by ID.

    Args:
        circuit_id: Circuit UUID
        repository: Circuit repository

    Returns:
        204 No Content on success

    Raises:
        HTTPException 404: Circuit not found
    """
    deleted = repository.delete(circuit_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Circuit {circuit_id} not found",
        )
