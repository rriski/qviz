<script lang="ts">
  import { Handle, Position, type Node, type NodeProps } from "@xyflow/svelte";

  interface Data extends Record<string, unknown> {
    label: string;
    gate: string;
  }

  type GateNode = Node<Data>;

  const { data }: NodeProps<GateNode> = $props();

  const getGateColor = (gate: string) => {
    const g = gate.toLowerCase();
    if (g === "h") return "bg-info text-info-content border-info";
    if (["x", "y", "z", "s", "t", "rx", "ry", "rz"].includes(g))
      return "bg-success text-success-content border-success";
    if (["cx", "cz", "swap"].includes(g))
      return "bg-primary text-primary-content border-primary";
    if (g === "measure" || g === "m")
      return "bg-warning text-warning-content border-warning";
    return "bg-neutral text-neutral-content border-neutral";
  };

  const colorClass = $derived(getGateColor(data.gate));
</script>

<div class="relative flex items-center justify-center w-full h-full">
  <div class="absolute h-0.5 w-full bg-base-content -z-10"></div>

  <div
    class={`w-10 h-10 flex items-center justify-center rounded shadow-sm font-mono font-bold text-sm border ${colorClass}`}
  >
    {data.label}
  </div>

  <Handle
    type="target"
    position={Position.Left}
    id="wire-in"
    class="opacity-0! pointer-events-none!"
  />
  <Handle
    type="source"
    position={Position.Right}
    id="wire-out"
    class="opacity-0! pointer-events-none!"
  />
  <Handle
    type="target"
    position={Position.Top}
    id="control-top"
    class="opacity-0! pointer-events-none!"
  />
  <Handle
    type="target"
    position={Position.Bottom}
    id="control-bottom"
    class="opacity-0! pointer-events-none!"
  />
</div>
