"""SQLAlchemy database models."""

import uuid

from sqlalchemy import Column, DateTime, String, Text
from sqlalchemy.sql import func

from .database import Base


class Circuit(Base):
    """Circuit database model."""

    __tablename__ = "circuits"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    qasm_source = Column(Text, nullable=False)
    ast_json = Column(Text, nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(
        DateTime, server_default=func.now(), onupdate=func.now(), nullable=False
    )

    def __repr__(self) -> str:
        return f"<Circuit(id={self.id}, created_at={self.created_at})>"
