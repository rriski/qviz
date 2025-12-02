"""Pydantic schemas for request/response validation."""

from datetime import datetime

from pydantic import BaseModel, Field


class ErrorResponse(BaseModel):
    """Schema for error response."""

    detail: str = Field(..., description="Error message")


class CircuitCreate(BaseModel):
    """Schema for creating a new circuit."""

    qasm_source: str = Field(..., min_length=1, description="OpenQASM source code")


class CircuitResponse(BaseModel):
    """Schema for circuit response."""

    id: str
    qasm_source: str
    ast_json: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
