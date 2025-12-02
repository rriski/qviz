<script lang="ts">
  import { QueryClientProvider } from "@tanstack/svelte-query";
  import "../app.css";
  import { queryClient } from "$lib/queryClient";

  const { children } = $props();
</script>

<QueryClientProvider client={queryClient}>
  {@render children()}
</QueryClientProvider>
