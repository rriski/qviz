<script lang="ts">
  import { createMutation } from "@tanstack/svelte-query";
  import { createCircuitV1CircuitsPostMutation } from "$lib/api/generated/@tanstack/svelte-query.gen";
  import type { CreateCircuitV1CircuitsPostError } from "$lib/api/generated/types.gen";
  import { queryClient } from "$lib/queryClient";

  interface Props {
    onSuccess?: () => void;
  }

  const { onSuccess }: Props = $props();

  const exampleCircuits = {
    bellState: {
      name: "Bell State",
      code: "OPENQASM 2.0;\nqreg q[2];\nh q[0];\ncx q[0], q[1];",
    },
    ghz: {
      name: "GHZ State",
      code: "OPENQASM 2.0;\nqreg q[3];\nh q[0];\ncx q[0], q[1];\ncx q[1], q[2];",
    },
    superposition: {
      name: "Superposition",
      code: "OPENQASM 2.0;\nqreg q[4];\nh q[0];\nh q[1];\nh q[2];\nh q[3];",
    },
    grover: {
      name: "Grover (2-qubit)",
      code: "OPENQASM 2.0;\nqreg q[2];\ncreg c[2];\nh q[0];\nh q[1];\nx q[0];\nx q[1];\nh q[1];\ncx q[0], q[1];\nh q[1];\nx q[0];\nx q[1];\nh q[0];\nh q[1];\nx q[0];\nx q[1];\nh q[1];\ncx q[0], q[1];\nh q[1];\nx q[0];\nx q[1];\nh q[0];\nh q[1];\nmeasure q[0] -> c[0];\nmeasure q[1] -> c[1];",
    },
    deutsch: {
      name: "Deutsch Algorithm",
      code: "OPENQASM 2.0;\nqreg q[2];\ncreg c[1];\nx q[1];\nh q[0];\nh q[1];\ncx q[0], q[1];\nh q[0];\nmeasure q[0] -> c[0];",
    },
  };

  let qasmSource = $state(exampleCircuits.bellState.code);
  let selectedExample = $state<keyof typeof exampleCircuits>("bellState");

  function loadExample(example: keyof typeof exampleCircuits) {
    selectedExample = example;
    qasmSource = exampleCircuits[example].code;
  }

  function getErrorMessage(
    error: CreateCircuitV1CircuitsPostError | null,
  ): string {
    if (!error) {
      return "Failed to upload circuit. Please check your OpenQASM syntax.";
    }
    // Log the full error for debugging
    console.error("Upload error:", error);
    console.error("Upload error type:", typeof error);
    console.error("Upload error keys:", Object.keys(error));
    console.error("Upload error detail:", (error as any)?.detail);

    // Check if it's an ErrorResponse (400 or 500)
    if (
      error &&
      typeof error === "object" &&
      "detail" in error &&
      typeof error.detail === "string"
    ) {
      return error.detail;
    }

    // Check if it's an HttpValidationError (422)
    if (
      error &&
      typeof error === "object" &&
      "detail" in error &&
      Array.isArray(error.detail)
    ) {
      // Format validation errors
      return error.detail.map((e) => `${e.loc.join(".")}: ${e.msg}`).join("\n");
    }

    return "Failed to upload circuit. Please check your OpenQASM syntax.";
  }

  const uploadMutation = createMutation(() => ({
    ...createCircuitV1CircuitsPostMutation(),
    onSuccess: () => {
      queryClient.invalidateQueries({
        queryKey: ["listCircuitsV1CircuitsGet"],
      });
      const modal = document.getElementById(
        "upload_modal",
      ) as HTMLDialogElement;
      modal?.close();
      selectedExample = "bellState";
      qasmSource = exampleCircuits.bellState.code;
      onSuccess?.();
    },
  }));

  async function handleSubmit() {
    uploadMutation.mutate({
      body: { qasm_source: qasmSource },
    });
  }

  function handleCancel() {
    const modal = document.getElementById("upload_modal") as HTMLDialogElement;
    modal?.close();
    uploadMutation.reset();
  }

  function openModal() {
    const modal = document.getElementById("upload_modal") as HTMLDialogElement;
    modal?.showModal();
  }
</script>

<button class="btn btn-primary" onclick={openModal}>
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
      d="M12 4v16m8-8H4"
    />
  </svg>
  Upload Circuit
</button>

<dialog id="upload_modal" class="modal">
  <div class="modal-box w-11/12 max-w-3xl">
    <h3 class="text-lg font-bold">Upload Quantum Circuit</h3>
    <p class="py-2 text-sm opacity-70">
      Enter your OpenQASM 2.0 circuit code below or choose an example
    </p>

    <div class="mb-4">
      <label class="label">
        <span class="label-text font-semibold">Example Circuits</span>
      </label>
      <div class="join join-horizontal flex-wrap gap-2">
        {#each Object.entries(exampleCircuits) as [key, circuit]}
          <button
            type="button"
            class="btn btn-sm join-item"
            class:btn-primary={selectedExample === key}
            onclick={() => loadExample(key as keyof typeof exampleCircuits)}
          >
            {circuit.name}
          </button>
        {/each}
      </div>
    </div>

    <form
      method="dialog"
      onsubmit={(e) => {
        e.preventDefault();
        handleSubmit();
      }}
    >
      <div class="form-control">
        <textarea
          id="qasm-input"
          class="textarea textarea-bordered h-64 font-mono text-sm"
          placeholder="OPENQASM 2.0;&#10;qreg q[2];&#10;h q[0];&#10;cx q[0], q[1];"
          bind:value={qasmSource}
          disabled={uploadMutation.isPending}
        ></textarea>
      </div>

      {#if uploadMutation.isError}
        <div class="alert alert-error mt-4">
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
          <div class="flex flex-col gap-1">
            <span class="font-bold">Upload Failed</span>
            <span class="text-sm font-mono whitespace-pre-wrap"
              >{getErrorMessage(
                uploadMutation.error as CreateCircuitV1CircuitsPostError | null,
              )}</span
            >
          </div>
        </div>
      {/if}

      <div class="modal-action">
        <button
          type="button"
          class="btn"
          onclick={handleCancel}
          disabled={uploadMutation.isPending}
        >
          Cancel
        </button>
        <button
          type="submit"
          class="btn btn-primary"
          disabled={uploadMutation.isPending}
        >
          {#if uploadMutation.isPending}
            <span class="loading loading-spinner"></span>
            Uploading...
          {:else}
            Upload
          {/if}
        </button>
      </div>
    </form>
  </div>
  <form method="dialog" class="modal-backdrop">
    <button>close</button>
  </form>
</dialog>
