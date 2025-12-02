<script lang="ts">
  import { createQuery } from "@tanstack/svelte-query";
  import { listCircuitsV1CircuitsGetOptions } from "$lib/api/generated/@tanstack/svelte-query.gen";
  import UploadModal from "$lib/components/UploadModal.svelte";
  import CircuitList from "$lib/components/CircuitList.svelte";

  const circuitsQuery = createQuery(() => listCircuitsV1CircuitsGetOptions());

  function handleUploadSuccess() {
    circuitsQuery.refetch();
  }
</script>

<svelte:head>
  <title>QViz - Quantum Circuit Visualizer</title>
</svelte:head>

<div class="min-h-screen bg-base-200">
  <!-- Header -->
  <div class="navbar bg-base-100 shadow-lg">
    <div class="flex-1">
      <a href="/" class="btn btn-ghost text-xl font-bold">
        <span class="text-primary">Q</span>Viz
      </a>
      <span class="text-sm opacity-60 ml-2">Quantum Circuit Visualizer</span>
    </div>
    <div class="flex-none gap-2">
      <UploadModal onSuccess={handleUploadSuccess} />
    </div>
  </div>

  <!-- Main Content -->
  <div class="container mx-auto px-4 py-8">
    <div class="mb-6">
      <h1 class="text-3xl font-bold mb-2">Quantum Circuits</h1>
      <p class="text-base-content/70">
        Explore and visualize your quantum circuits built with OpenQASM 2.0
      </p>
    </div>

    {#if circuitsQuery.isLoading}
      <div class="flex justify-center items-center py-20">
        <span class="loading loading-spinner loading-lg text-primary"></span>
      </div>
    {:else if circuitsQuery.isError}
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
          <h3 class="font-bold">Error loading circuits</h3>
          <div class="text-sm">
            {(circuitsQuery.error as any)?.detail?.[0]?.msg ||
              (circuitsQuery.error as any)?.detail ||
              (circuitsQuery.error as any)?.message ||
              "Unknown error"}
          </div>
        </div>
      </div>
    {:else if circuitsQuery.data}
      <CircuitList circuits={circuitsQuery.data} />
    {/if}
  </div>

  <!-- Footer -->
  <footer class="footer footer-center p-4 bg-base-100 text-base-content mt-10">
    <aside>
      <p class="text-sm opacity-60">
        Built with SvelteKit, Svelte Flow, and DaisyUI
      </p>
    </aside>
  </footer>
</div>
