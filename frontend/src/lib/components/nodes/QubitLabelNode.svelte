<script lang="ts">
  import { Handle, Position } from "@xyflow/svelte";

  interface Data extends Record<string, unknown> {
    label: string;
  }

  type QubitLabelNode = import("@xyflow/svelte").Node<Data>;

  const { data }: import("@xyflow/svelte").NodeProps<QubitLabelNode> = $props();
</script>

<div class="flex items-center justify-end w-full h-10 pr-4 relative">
  <div
    class="absolute right-0 h-0.5 w-4 bg-base-content top-1/2 -translate-y-1/2"
  ></div>
  <span class="font-mono font-bold text-lg opacity-70">{data.label}</span>
  <Handle
    type="source"
    position={Position.Right}
    id="wire-out"
    class="opacity-0! pointer-events-none!"
  />
</div>
