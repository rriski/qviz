<script lang="ts">
  import { createQuery } from "@tanstack/svelte-query";
  import { listCircuitsV1CircuitsGetOptions } from "$lib/api/generated/@tanstack/svelte-query.gen";
  import type { ListCircuitsV1CircuitsGetError } from "$lib/api/generated/types.gen";
  import UploadModal from "$lib/components/UploadModal.svelte";
  import CircuitList from "$lib/components/CircuitList.svelte";

  const circuitsQuery = createQuery(() => listCircuitsV1CircuitsGetOptions());

  const hasCircuits = $derived(
    circuitsQuery.data && circuitsQuery.data.length > 0,
  );

  function handleUploadSuccess() {
    circuitsQuery.refetch();
  }

  function getErrorMessage(error: ListCircuitsV1CircuitsGetError): string {
    // Check if it's an HttpValidationError (422)
    if (
      error &&
      typeof error === "object" &&
      "detail" in error &&
      Array.isArray(error.detail)
    ) {
      return error.detail.map((e) => `${e.loc.join(".")}: ${e.msg}`).join(", ");
    }
    return "Unknown error loading circuits";
  }
</script>

<svelte:head>
  <title>QViz - Quantum Circuit Visualizer</title>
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
    {#if hasCircuits || circuitsQuery.isLoading || circuitsQuery.isError}
      <div class="flex-none">
        <UploadModal onSuccess={handleUploadSuccess} />
      </div>
    {/if}
  </header>

  <main class="container mx-auto px-4 py-8">
    <div class="mb-8">
      <h1 class="text-3xl font-bold mb-2">Quantum Circuits</h1>
      <p class="text-base-content/70">
        Visualize OpenQASM 2.0 quantum circuits
      </p>
    </div>

    {#if circuitsQuery.isLoading}
      <div class="flex justify-center items-center min-h-64">
        <span class="loading loading-spinner loading-lg text-primary"></span>
      </div>
    {:else if circuitsQuery.isError}
      <div class="alert alert-error shadow-lg">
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
            {circuitsQuery.error
              ? getErrorMessage(circuitsQuery.error)
              : "Unknown error"}
          </div>
        </div>
      </div>
    {:else if circuitsQuery.data && circuitsQuery.data.length > 0}
      <CircuitList circuits={circuitsQuery.data} />
    {:else}
      <div class="flex flex-col items-center justify-center min-h-64 py-12">
        <div class="text-center max-w-md">
          <svg
            xmlns="http://www.w3.org/2000/svg"
            class="h-24 w-24 mx-auto mb-4 text-base-content/20"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2"
              d="M9 3v2m6-2v2M9 19v2m6-2v2M5 9H3m2 6H3m18-6h-2m2 6h-2M7 19h10a2 2 0 002-2V7a2 2 0 00-2-2H7a2 2 0 00-2 2v10a2 2 0 002 2zM9 9h6v6H9V9z"
            />
          </svg>
          <h2 class="text-2xl font-bold mb-2">No circuits yet</h2>
          <p class="text-base-content/60 mb-6">
            Upload your first quantum circuit to get started
          </p>
          <UploadModal onSuccess={handleUploadSuccess} />
        </div>
      </div>
    {/if}
  </main>
</div>
