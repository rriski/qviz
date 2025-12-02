<script lang="ts">
  import { Handle, Position } from "@xyflow/svelte";

  interface Data extends Record<string, unknown> {
    label: string;
  }

  type ControlNode = import("@xyflow/svelte").Node<Data>;
</script>

<div class="relative flex items-center justify-center w-full h-full">
  <div class="absolute h-0.5 w-full bg-base-content -z-10"></div>

  <div class="w-4 h-4 bg-base-content rounded-full shadow-sm"></div>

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
    type="source"
    position={Position.Top}
    id="control-top"
    class="opacity-0! pointer-events-none!"
  />
  <Handle
    type="source"
    position={Position.Bottom}
    id="control-bottom"
    class="opacity-0! pointer-events-none!"
  />
</div>
