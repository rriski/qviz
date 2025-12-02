"""Abstract Syntax Tree models for quantum circuits."""

from typing import Literal

from pydantic import BaseModel, Field


class QuantumRegister(BaseModel):
    """Quantum or classical register declaration."""

    type: Literal["qreg", "creg"]
    name: str
    size: int


class QuantumArgument(BaseModel):
    """Quantum gate argument (register with index)."""

    register_name: str
    index: int


class GateApplication(BaseModel):
    """Gate application to quantum arguments."""

    gate: str
    arguments: list[QuantumArgument]


class Measurement(BaseModel):
    """Measurement operation."""

    qubit: QuantumArgument
    classical_bit: QuantumArgument


class Program(BaseModel):
    """Complete quantum circuit program."""

    version: str
    registers: list[QuantumRegister] = Field(default_factory=list)
    gates: list[GateApplication] = Field(default_factory=list)
    measurements: list[Measurement] = Field(default_factory=list)

    def to_json(self) -> str:
        """Serialize to JSON for storage."""
        return self.model_dump_json()

    @classmethod
    def from_json(cls, json_str: str) -> "Program":
        """Deserialize from JSON."""
        return cls.model_validate_json(json_str)
