#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$(dirname "$SCRIPT_DIR")"
GRAMMAR_FILE="$BACKEND_DIR/app/parsers/openqasm2/grammar/OpenQASM2.g4"
OUTPUT_DIR="$BACKEND_DIR/app/parsers/openqasm2/generated"

echo "🔧 Generating ANTLR4 parser for OpenQASM 2.0..."
mkdir -p "$OUTPUT_DIR"

antlr4 -Dlanguage=Python3 \
    -o "$OUTPUT_DIR" \
    -visitor \
    -no-listener \
    "$GRAMMAR_FILE"

echo "✓ Parser generated successfully"
ls -1 "$OUTPUT_DIR"/*.py
