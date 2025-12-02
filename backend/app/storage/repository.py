"""Repository pattern for circuit database operations."""

from typing import Optional

from sqlalchemy.orm import Session

from .models import Circuit
from .schemas import CircuitCreate


class CircuitRepository:
    """Repository for Circuit database operations."""

    def __init__(self, session: Session):
        """
        Initialize repository with database session.

        Args:
            session: SQLAlchemy session
        """
        self.session = session

    def create(self, circuit_data: CircuitCreate, ast_json: str) -> Circuit:
        """
        Create new circuit in database.

        Args:
            circuit_data: Circuit creation data
            ast_json: Serialized AST as JSON string

        Returns:
            Created circuit instance
        """
        circuit = Circuit(qasm_source=circuit_data.qasm_source, ast_json=ast_json)
        self.session.add(circuit)
        self.session.commit()
        self.session.refresh(circuit)
        return circuit

    def get_by_id(self, circuit_id: str) -> Optional[Circuit]:
        """
        Get circuit by ID.

        Args:
            circuit_id: Circuit UUID

        Returns:
            Circuit instance or None if not found
        """
        return self.session.query(Circuit).filter(Circuit.id == circuit_id).first()

    def list_all(self, skip: int = 0, limit: int = 100) -> list[Circuit]:
        """
        List all circuits with pagination, ordered by creation date (newest first).

        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return

        Returns:
            List of circuit instances ordered by created_at descending
        """
        return (
            self.session.query(Circuit)
            .order_by(Circuit.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def delete(self, circuit_id: str) -> bool:
        """
        Delete circuit by ID.

        Args:
            circuit_id: Circuit UUID

        Returns:
            True if deleted, False if not found
        """
        circuit = self.get_by_id(circuit_id)
        if circuit:
            self.session.delete(circuit)
            self.session.commit()
            return True
        return False
