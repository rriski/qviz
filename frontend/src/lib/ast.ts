import type { Edge, Node } from "@xyflow/svelte";

// AST types
export interface QuantumAST {
  version: string;
  registers: Register[];
  gates: Gate[];
}

export interface Register {
  type: "qreg" | "creg";
  name: string;
  size: number;
}

export interface Gate {
  gate: string;
  arguments: GateArgument[];
}

export interface GateArgument {
  register_name: string;
  index: number;
}

// Svelte Flow types
export type QuantumNodeData = {
  label: string;
  gate: string;
  qubits: number[];
};

export type QuantumNode = Node<QuantumNodeData>;

export type QuantumEdge = Edge;
