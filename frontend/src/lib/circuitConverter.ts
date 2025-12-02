import type { QuantumAST, QuantumEdge, QuantumNode } from "./ast";

const HORIZONTAL_SPACING = 120;
const VERTICAL_SPACING = 80;

export function convertASTToFlow(ast: QuantumAST): {
  nodes: QuantumNode[];
  edges: QuantumEdge[];
} {
  const nodes: QuantumNode[] = [];
  const edges: QuantumEdge[] = [];

  const qreg = ast.registers.find((r) => r.type === "qreg");
  if (!qreg) {
    return { nodes, edges };
  }

  const numQubits = qreg.size;
  const lastNodeOnQubit: { [qubit: number]: string } = {};
  let gateColumn = 0;

  for (let i = 0; i < numQubits; i++) {
    const qubitLabelId = `qubit-${i}`;
    nodes.push({
      id: qubitLabelId,
      type: "qubitLabel",
      position: { x: 0, y: i * VERTICAL_SPACING },
      data: { label: `q[${i}]`, gate: "label", qubits: [i] },
    });
    lastNodeOnQubit[i] = qubitLabelId;
  }

  ast.gates.forEach((gate, gateIndex) => {
    gateColumn++;
    const xPos = 80 + gateColumn * HORIZONTAL_SPACING;
    const qubits = gate.arguments.map((arg) => arg.index);
    const gateId = `gate-${gateIndex}`;

    if (gate.gate === "cx" || gate.gate === "cz") {
      const control = qubits[0];
      const target = qubits[1];
      const isControlAbove = control < target;
      const controlVerticalHandle = isControlAbove
        ? "control-bottom"
        : "control-top";
      const targetVerticalHandle = isControlAbove
        ? "control-top"
        : "control-bottom";

      const controlNodeId = `${gateId}-control`;
      nodes.push({
        id: controlNodeId,
        type: "control",
        position: { x: xPos - 8, y: control * VERTICAL_SPACING + 12 },
        data: { label: "•", gate: gate.gate, qubits: [control, target] },
      });

      const targetNodeId = `${gateId}-target`;
      const targetType = gate.gate === "cx" ? "target" : "gate";
      const targetLabel = gate.gate === "cx" ? "⊕" : "Z";

      nodes.push({
        id: targetNodeId,
        type: targetType,
        position: {
          x: xPos - (targetType === "gate" ? 20 : 16),
          y: target * VERTICAL_SPACING + (targetType === "gate" ? 0 : 4),
        },
        data: {
          label: targetLabel,
          gate: gate.gate,
          qubits: [control, target],
        },
      });

      edges.push({
        id: `${controlNodeId}-${targetNodeId}`,
        source: controlNodeId,
        target: targetNodeId,
        sourceHandle: controlVerticalHandle,
        targetHandle: targetVerticalHandle,
        type: "straight",
      });

      if (lastNodeOnQubit[control]) {
        edges.push({
          id: `${lastNodeOnQubit[control]}-${controlNodeId}`,
          source: lastNodeOnQubit[control],
          target: controlNodeId,
          sourceHandle: "wire-out",
          targetHandle: "wire-in",
          type: "straight",
        });
      }
      if (lastNodeOnQubit[target]) {
        edges.push({
          id: `${lastNodeOnQubit[target]}-${targetNodeId}`,
          source: lastNodeOnQubit[target],
          target: targetNodeId,
          sourceHandle: "wire-out",
          targetHandle: "wire-in",
          type: "straight",
        });
      }

      lastNodeOnQubit[control] = controlNodeId;
      lastNodeOnQubit[target] = targetNodeId;
    } else {
      const qubit = qubits[0];
      const nodeId = gateId;

      nodes.push({
        id: nodeId,
        type: "gate",
        position: { x: xPos - 20, y: qubit * VERTICAL_SPACING },
        data: {
          label: gate.gate.toUpperCase(),
          gate: gate.gate,
          qubits: [qubit],
        },
      });

      if (lastNodeOnQubit[qubit]) {
        edges.push({
          id: `${lastNodeOnQubit[qubit]}-${nodeId}`,
          source: lastNodeOnQubit[qubit],
          target: nodeId,
          sourceHandle: "wire-out",
          targetHandle: "wire-in",
          type: "straight",
        });
      }

      lastNodeOnQubit[qubit] = nodeId;
    }
  });

  if (ast.measurements) {
    ast.measurements.forEach((measurement, measurementIndex) => {
      gateColumn++;
      const xPos = 80 + gateColumn * HORIZONTAL_SPACING;
      const qubit = measurement.qubit.index;
      const nodeId = `measurement-${measurementIndex}`;

      nodes.push({
        id: nodeId,
        type: "gate",
        position: { x: xPos - 20, y: qubit * VERTICAL_SPACING },
        data: {
          label: "M",
          gate: "measure",
          qubits: [qubit],
        },
      });

      if (lastNodeOnQubit[qubit]) {
        edges.push({
          id: `${lastNodeOnQubit[qubit]}-${nodeId}`,
          source: lastNodeOnQubit[qubit],
          target: nodeId,
          sourceHandle: "wire-out",
          targetHandle: "wire-in",
          type: "straight",
        });
      }

      lastNodeOnQubit[qubit] = nodeId;
    });
  }

  return { nodes, edges };
}

export function getCircuitDimensions(nodes: QuantumNode[]): {
  width: number;
  height: number;
} {
  if (nodes.length === 0) return { width: 800, height: 600 };

  let maxX = 0;
  let maxY = 0;

  nodes.forEach((node) => {
    const x = node.position.x + (node.width || 0);
    const y = node.position.y + (node.height || 0);
    if (x > maxX) maxX = x;
    if (y > maxY) maxY = y;
  });

  return { width: maxX + 50, height: maxY + 50 };
}
