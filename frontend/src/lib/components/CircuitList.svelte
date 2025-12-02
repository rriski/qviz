<script lang="ts">
  import type { CircuitResponse } from "$lib/api/generated/types.gen";

  interface Props {
    circuits: CircuitResponse[];
  }

  const { circuits }: Props = $props();

  function formatDate(dateString: string): string {
    const date = new Date(dateString);
    return date.toLocaleDateString("en-US", {
      year: "numeric",
      month: "short",
      day: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  }

  function truncateQASM(qasm: string, maxLength: number = 100): string {
    if (qasm.length <= maxLength) return qasm;
    return `${qasm.substring(0, maxLength)}...`;
  }

  function getGateCount(circuit: CircuitResponse): number {
    try {
      const ast = JSON.parse(circuit.ast_json);
      return ast.gates?.length || 0;
    } catch {
      return 0;
    }
  }

  function getQubitCount(circuit: CircuitResponse): number {
    try {
      const ast = JSON.parse(circuit.ast_json);
      const qreg = ast.registers?.find((r: any) => r.type === "qreg");
      return qreg?.size || 0;
    } catch {
      return 0;
    }
  }
</script>

<div class="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
  {#each circuits as circuit (circuit.id)}
    <a
      href="/circuits/{circuit.id}"
      class="card bg-base-100 shadow-xl hover:shadow-2xl transition-shadow"
    >
      <div class="card-body">
        <h2 class="card-title">
          <span class="font-mono text-sm">
            {circuit.id.substring(0, 8)}...
          </span>
        </h2>

        <div class="stats stats-vertical shadow bg-base-200">
          <div class="stat py-2">
            <div class="stat-title text-xs">Qubits</div>
            <div class="stat-value text-2xl">{getQubitCount(circuit)}</div>
          </div>

          <div class="stat py-2">
            <div class="stat-title text-xs">Gates</div>
            <div class="stat-value text-2xl">{getGateCount(circuit)}</div>
          </div>
        </div>

        <div class="mt-2">
          <p class="text-xs opacity-70 mb-2">QASM Source:</p>
          <pre
            class="text-xs bg-base-200 p-2 rounded overflow-x-auto font-mono">{truncateQASM(
              circuit.qasm_source,
              80,
            )}</pre>
        </div>

        <div class="card-actions justify-between items-center mt-4">
          <div class="text-xs opacity-60">
            {formatDate(circuit.created_at)}
          </div>
          <button class="btn btn-sm btn-primary">
            View
            <svg
              xmlns="http://www.w3.org/2000/svg"
              class="h-4 w-4"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                stroke-width="2"
                d="M9 5l7 7-7 7"
              />
            </svg>
          </button>
        </div>
      </div>
    </a>
  {:else}
    <div class="col-span-full">
      <div class="alert">
        <svg
          xmlns="http://www.w3.org/2000/svg"
          fill="none"
          viewBox="0 0 24 24"
          class="h-6 w-6 shrink-0 stroke-info"
        >
          <path
            stroke-linecap="round"
            stroke-linejoin="round"
            stroke-width="2"
            d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
          />
        </svg>
        <span>
          No circuits found. Upload your first quantum circuit to get started!
        </span>
      </div>
    </div>
  {/each}
</div>
