<script lang="ts">
  import type { QuantumAST } from "$lib/ast";
  import type { PageData } from "./$types";
  import { page } from "$app/state";
  import StaticCircuit from "$lib/components/StaticCircuit.svelte";

  interface Props {
    data: PageData;
  }

  const { data }: Props = $props();

  const circuit = $derived(data.circuit);
  const circuitId = $derived(page.params.id);

  const ast = $derived.by(() => {
    if (circuit?.ast_json) {
      try {
        return JSON.parse(circuit.ast_json) as QuantumAST;
      } catch {
        return null;
      }
    }
    return null;
  });

  function copyToClipboard(text: string) {
    navigator.clipboard.writeText(text);
  }

  function formatDate(dateString: string): string {
    const date = new Date(dateString);
    return date.toLocaleDateString("en-US", {
      year: "numeric",
      month: "long",
      day: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  }

  function getGateCount(ast: QuantumAST | null): number {
    return ast?.gates?.length || 0;
  }

  function getQubitCount(ast: QuantumAST | null): number {
    const qreg = ast?.registers?.find((r) => r.type === "qreg");
    return qreg?.size || 0;
  }
</script>

<svelte:head>
  <title>Circuit {circuitId?.substring(0, 8)} - QViz</title>
</svelte:head>

<div class="grid min-h-screen grid-rows-[auto_1fr_auto] bg-base-200">
  <header class="navbar bg-base-100 shadow-lg">
    <div class="flex-1">
      <a href="/" class="btn btn-ghost text-xl font-bold">
        <span class="text-primary">Q</span>Viz
      </a>
      <span class="hidden text-sm opacity-60 sm:inline ml-2"
        >Quantum Circuit Visualizer</span
      >
    </div>
    <div class="flex-none">
      <a href="/" class="btn btn-ghost">
        <svg
          xmlns="http://www.w3.org/2000/svg"
          class="h-5 w-5"
          fill="none"
          viewBox="0 0 24 24"
          stroke="currentColor"
        >
          <path
            stroke-linecap="round"
            stroke-linejoin="round"
            stroke-width="2"
            d="M10 19l-7-7m0 0l7-7m-7 7h18"
          />
        </svg>
        <span class="hidden sm:inline">Back</span>
      </a>
    </div>
  </header>

  <main class="container mx-auto px-4 py-8">
    {#if !circuit}
      <div class="alert alert-error">
        <svg
          xmlns="http://www.w3.org/2000/svg"
          class="h-6 w-6 shrink-0 stroke-current"
          fill="none"
          viewBox="0 0 24 24"
        >
          <path
            stroke-linecap="round"
            stroke-linejoin="round"
            stroke-width="2"
            d="M10 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2m7-2a9 9 0 11-18 0 9 9 0 0118 0z"
          />
        </svg>
        <div>
          <h3 class="font-bold">Error loading circuit</h3>
          <div class="text-sm">
            {(data.error as any)?.message || "Circuit not found"}
          </div>
        </div>
      </div>
    {:else if ast}
      <div class="card bg-base-100 shadow-xl mb-6">
        <div class="card-body">
          <div class="flex justify-between items-start">
            <div>
              <h1 class="card-title text-2xl mb-2">
                Circuit Details
                <div class="badge badge-primary">{ast.version}</div>
              </h1>
              <p class="text-sm opacity-60 font-mono">{circuit.id}</p>
            </div>
            <div class="stats shadow">
              <div class="stat place-items-center">
                <div class="stat-title">Qubits</div>
                <div class="stat-value text-primary">{getQubitCount(ast)}</div>
              </div>
              <div class="stat place-items-center">
                <div class="stat-title">Gates</div>
                <div class="stat-value text-secondary">{getGateCount(ast)}</div>
              </div>
            </div>
          </div>

          <div class="divider"></div>

          <div class="grid md:grid-cols-2 gap-4">
            <div>
              <p class="text-sm font-semibold mb-1">Created</p>
              <p class="text-sm opacity-70">{formatDate(circuit.created_at)}</p>
            </div>
            <div>
              <p class="text-sm font-semibold mb-1">Last Updated</p>
              <p class="text-sm opacity-70">{formatDate(circuit.updated_at)}</p>
            </div>
          </div>
        </div>
      </div>

      <div class="card bg-base-100 shadow-xl mb-6">
        <div class="card-body">
          <h2 class="card-title mb-4">
            <svg
              xmlns="http://www.w3.org/2000/svg"
              class="h-6 w-6"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path
                stroke-linecap="round"
                stroke-linejoin="round"
                stroke-width="2"
                d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"
              />
            </svg>
            Circuit Diagram
          </h2>
          <StaticCircuit {ast} />
        </div>
      </div>

      <div class="card bg-base-100 shadow-xl">
        <div class="card-body">
          <div class="flex justify-between items-center mb-4">
            <h2 class="card-title">
              <svg
                xmlns="http://www.w3.org/2000/svg"
                class="h-6 w-6"
                fill="none"
                viewBox="0 0 24 24"
                stroke="currentColor"
              >
                <path
                  stroke-linecap="round"
                  stroke-linejoin="round"
                  stroke-width="2"
                  d="M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4"
                />
              </svg>
              OpenQASM 2.0 Source
            </h2>
            <button
              class="btn btn-sm btn-outline"
              onclick={() => copyToClipboard(circuit.qasm_source || "")}
            >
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
                  d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z"
                />
              </svg>
              Copy
            </button>
          </div>
          <div class="bg-base-200 text-base-content">
            <pre class="p-4 font-mono text-sm overflow-x-auto"><code
                >{circuit.qasm_source}</code
              ></pre>
          </div>
        </div>
      </div>
    {/if}
  </main>
</div>
