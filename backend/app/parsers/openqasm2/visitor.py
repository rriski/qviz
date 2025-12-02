"""ANTLR visitor to build typed AST from parse tree."""

from app.parsers.models.ast import (
    GateApplication,
    Measurement,
    Program,
    QuantumArgument,
    QuantumRegister,
)
from app.parsers.openqasm2.generated.OpenQASM2Parser import OpenQASM2Parser
from app.parsers.openqasm2.generated.OpenQASM2Visitor import OpenQASM2Visitor


class ASTBuilder(OpenQASM2Visitor):
    """Visitor to build typed AST from ANTLR parse tree."""

    def visitMainprogram(self, ctx: OpenQASM2Parser.MainprogramContext) -> Program:
        """Visit main program and build Program AST."""
        version = ctx.REAL().getText()
        program_ctx = ctx.program()

        registers = []
        gates = []
        measurements = []

        # Collect all statements
        statements = self._collect_statements(program_ctx)

        for stmt in statements:
            if stmt.decl():
                # Register declaration
                reg = self.visitDecl(stmt.decl())
                if reg:
                    registers.append(reg)
            elif stmt.qop():
                # Quantum operation (gate application or measurement)
                result = self.visitQop(stmt.qop())
                if isinstance(result, GateApplication):
                    gates.append(result)
                elif isinstance(result, Measurement):
                    measurements.append(result)

        return Program(
            version=version, registers=registers, gates=gates, measurements=measurements
        )

    def _collect_statements(self, program_ctx: OpenQASM2Parser.ProgramContext) -> list:
        """Recursively collect all statements from nested program contexts."""
        statements = []

        if not program_ctx:
            return statements

        # The grammar defines program as recursive: program -> program statement | statement
        # Walk up the chain to collect all statements
        if program_ctx.program():
            statements.extend(self._collect_statements(program_ctx.program()))

        if program_ctx.statement():
            statements.append(program_ctx.statement())

        return statements

    def visitDecl(self, ctx: OpenQASM2Parser.DeclContext) -> QuantumRegister | None:
        """Visit register declaration."""
        if not ctx:
            return None

        # Get register type (qreg or creg)
        if ctx.QREG():
            reg_type = "qreg"
        elif ctx.CREG():
            reg_type = "creg"
        else:
            return None

        # Get register name
        name = ctx.id_().ID().getText()

        # Get register size
        size = int(ctx.nninteger().NNINTEGER().getText())

        return QuantumRegister(type=reg_type, name=name, size=size)

    def visitQop(
        self, ctx: OpenQASM2Parser.QopContext
    ) -> GateApplication | Measurement | None:
        """Visit quantum operation."""
        if not ctx:
            return None

        # Check if it's a uop (gate application)
        if ctx.uop():
            return self.visitUop(ctx.uop())

        # Check if it's a measurement
        if ctx.MEASURE():
            return self.visitMeasurement(ctx)

        # TODO: Handle reset operations in future
        return None

    def visitMeasurement(self, ctx: OpenQASM2Parser.QopContext) -> Measurement | None:
        """Visit measurement operation."""
        if not ctx or not ctx.MEASURE():
            return None

        # Get the two arguments (qubit and classical bit)
        arguments = ctx.argument()
        if len(arguments) != 2:
            return None

        qubit = self.visitArgument(arguments[0])
        classical_bit = self.visitArgument(arguments[1])

        if not qubit or not classical_bit:
            return None

        return Measurement(qubit=qubit, classical_bit=classical_bit)

    def visitArgument(
        self, ctx: OpenQASM2Parser.ArgumentContext
    ) -> QuantumArgument | None:
        """Visit argument (register with index)."""
        if not ctx or not ctx.id_():
            return None

        reg_name = ctx.id_().ID().getText()

        if ctx.LBRACKET() and ctx.nninteger() and ctx.RBRACKET():
            index = int(ctx.nninteger().NNINTEGER().getText())
            return QuantumArgument(register_name=reg_name, index=index)

        return None

    def visitUop(self, ctx: OpenQASM2Parser.UopContext) -> GateApplication | None:
        """Visit unitary operation (gate application)."""
        if not ctx:
            return None

        # Get gate name
        gate_name = None
        if ctx.U():
            gate_name = "U"
        elif ctx.CX():
            gate_name = "CX"
        elif ctx.id_():
            gate_name = ctx.id_().ID().getText()

        if not gate_name:
            return None

        # Get arguments
        arguments = []
        if ctx.anylist():
            arguments = self.visitAnylist(ctx.anylist())

        return GateApplication(gate=gate_name, arguments=arguments)

    def visitAnylist(
        self, ctx: OpenQASM2Parser.AnylistContext
    ) -> list[QuantumArgument]:
        """Visit argument list."""
        if not ctx:
            return []

        if ctx.idlist():
            return self.visitIdlist(ctx.idlist())
        elif ctx.mixedlist():
            return self.visitMixedlist(ctx.mixedlist())

        return []

    def visitIdlist(self, ctx: OpenQASM2Parser.IdlistContext) -> list[QuantumArgument]:
        """Visit identifier list (currently not used for indexed arguments)."""
        # In our simplified case, we don't handle bare identifiers
        # Gates always use indexed notation like q[0]
        return []

    def visitMixedlist(
        self, ctx: OpenQASM2Parser.MixedlistContext
    ) -> list[QuantumArgument]:
        """Visit mixed list (identifiers with indices)."""
        arguments = []

        if not ctx:
            return arguments

        # Recursively collect arguments from nested mixedlist
        if ctx.mixedlist():
            arguments.extend(self.visitMixedlist(ctx.mixedlist()))

        # Collect arguments from idlist if present
        if ctx.idlist():
            # This handles cases like: idlist, id[index]
            pass

        # Get the indexed argument: id[index]
        if ctx.id_() and ctx.LBRACKET() and ctx.nninteger() and ctx.RBRACKET():
            reg_name = ctx.id_().ID().getText()
            index = int(ctx.nninteger().NNINTEGER().getText())
            arguments.append(QuantumArgument(register_name=reg_name, index=index))

        return arguments
