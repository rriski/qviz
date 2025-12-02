<script lang="ts">
  import { Handle, Position, type Node, type NodeProps } from "@xyflow/svelte";

  interface Data extends Record<string, unknown> {
    label: string;
  }

  type TargetNode = Node<Data>;

  const { data }: NodeProps<TargetNode> = $props();
</script>

<div class="relative flex items-center justify-center w-full h-full">
  <div class="absolute h-0.5 w-full bg-base-content -z-10"></div>

  <div
    class="w-8 h-8 rounded-full border-2 border-base-content bg-base-100 flex items-center justify-center text-base-content relative shadow-sm"
  >
    <div class="absolute w-full h-0.5 bg-base-content"></div>
    <div class="absolute h-full w-0.5 bg-base-content"></div>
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
