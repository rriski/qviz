<script lang="ts">
  import { SvelteFlow, Background } from "@xyflow/svelte";
  import "@xyflow/svelte/dist/style.css";
  import type { QuantumAST } from "$lib/ast";
  import {
    convertASTToFlow,
    getCircuitDimensions,
  } from "$lib/circuitConverter";
  import ControlNode from "./nodes/ControlNode.svelte";
  import GateNode from "./nodes/GateNode.svelte";
  import QubitLabelNode from "./nodes/QubitLabelNode.svelte";
  import TargetNode from "./nodes/TargetNode.svelte";

  interface Props {
    ast: QuantumAST;
  }

  const { ast }: Props = $props();

  const nodeTypes = {
    gate: GateNode,
    control: ControlNode,
    target: TargetNode,
    qubitLabel: QubitLabelNode,
  } as import("@xyflow/svelte").NodeTypes;

  const flowData = $derived.by(() => {
    const { nodes, edges } = convertASTToFlow(ast);
    const { height } = getCircuitDimensions(nodes);
    return { nodes, edges, height };
  });
</script>

<div
  class="static-circuit-container"
  style="width: 100%; height: {flowData.height}px; min-height: 400px;"
>
  <SvelteFlow
    nodes={flowData.nodes}
    edges={flowData.edges}
    {nodeTypes}
    fitView
    proOptions={{ hideAttribution: true }}
    nodesDraggable={false}
    nodesConnectable={false}
    elementsSelectable={false}
    panOnDrag={false}
    panOnScroll={false}
    zoomOnScroll={false}
    zoomOnPinch={false}
    zoomOnDoubleClick={false}
    preventScrolling={false}
    deleteKey={null}
  >
    <Background />
  </SvelteFlow>
</div>

<style>
  .static-circuit-container {
    background: oklch(var(--b1));
    border: 1px solid oklch(var(--bc) / 0.2);
    border-radius: 0.5rem;
    overflow: hidden;
    position: relative;
  }
</style>
