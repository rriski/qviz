"""High-level OpenQASM 2.0 parser interface."""

from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener

from app.parsers.models.ast import Program
from app.parsers.openqasm2.generated.OpenQASM2Lexer import OpenQASM2Lexer
from app.parsers.openqasm2.generated.OpenQASM2Parser import OpenQASM2Parser
from app.parsers.openqasm2.visitor import ASTBuilder


class ParseError(Exception):
    """Exception raised for parsing errors."""

    pass


class SyntaxErrorListener(ErrorListener):
    """Custom error listener to collect syntax errors."""

    def __init__(self):
        super().__init__()
        self.errors: list[str] = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        """Collect syntax error information."""
        self.errors.append(f"Line {line}:{column} - {msg}")


def parse_qasm(qasm_source: str) -> Program:
    """
    Parse OpenQASM 2.0 source code into typed AST.

    Args:
        qasm_source: OpenQASM 2.0 source code as string

    Returns:
        Program AST with typed nodes

    Raises:
        ParseError: If syntax errors are found in the source
    """
    # Create input stream and lexer
    input_stream = InputStream(qasm_source)
    lexer = OpenQASM2Lexer(input_stream)

    # Create token stream and parser
    token_stream = CommonTokenStream(lexer)
    parser = OpenQASM2Parser(token_stream)

    # Add custom error listener
    error_listener = SyntaxErrorListener()
    parser.removeErrorListeners()
    parser.addErrorListener(error_listener)

    # Parse the input
    tree = parser.mainprogram()

    # Check for syntax errors
    if error_listener.errors:
        raise ParseError("\n".join(error_listener.errors))

    # Build typed AST using visitor
    builder = ASTBuilder()
    ast = builder.visitMainprogram(tree)

    return ast
