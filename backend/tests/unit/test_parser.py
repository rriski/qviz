"""Unit tests for OpenQASM 2.0 parser."""

import pytest

from app.parsers.openqasm2 import ParseError, parse_qasm


def test_parse_bell_state():
    """Test parsing Bell state circuit - covers basic functionality."""
    qasm = """OPENQASM 2.0;
qreg q[2];
h q[0];
cx q[0], q[1];"""

    ast = parse_qasm(qasm)

    assert ast.version == "2.0"
    assert len(ast.registers) == 1
    assert ast.registers[0].type == "qreg"
    assert ast.registers[0].name == "q"
    assert ast.registers[0].size == 2
    assert len(ast.gates) == 2
    assert ast.gates[0].gate == "h"
    assert ast.gates[1].gate == "cx"
    assert len(ast.gates[1].arguments) == 2


def test_parse_multiple_registers():
    """Test parsing with quantum and classical registers."""
    qasm = """OPENQASM 2.0;
qreg q[2];
creg c[2];
h q[0];"""

    ast = parse_qasm(qasm)

    assert len(ast.registers) == 2
    assert ast.registers[0].type == "qreg"
    assert ast.registers[1].type == "creg"
    assert len(ast.gates) == 1


def test_parse_invalid_syntax():
    """Test that syntax errors are caught."""
    qasm = """OPENQASM 2.0;
qreg q[2]
h q[0];"""

    with pytest.raises(ParseError) as exc_info:
        parse_qasm(qasm)

    assert "Line" in str(exc_info.value)


def test_ast_serialization():
    """Test AST can be serialized to/from JSON for storage."""
    qasm = """OPENQASM 2.0;
qreg q[1];
h q[0];"""

    ast = parse_qasm(qasm)
    json_str = ast.to_json()

    # Deserialize and verify
    ast2 = ast.from_json(json_str)
    assert ast2.version == ast.version
    assert len(ast2.registers) == len(ast.registers)
    assert len(ast2.gates) == len(ast.gates)
    assert ast2.gates[0].gate == ast.gates[0].gate
