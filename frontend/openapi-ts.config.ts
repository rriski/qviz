import { defineConfig } from "@hey-api/openapi-ts";

export default defineConfig({
  client: "@hey-api/client-fetch",
  input: "http://localhost:8000/openapi.json",
  output: {
    path: "./src/lib/api/generated",
    format: "prettier",
    lint: "eslint",
  },
  plugins: [
    "@hey-api/typescript",
    "@hey-api/client-fetch",
    {
      name: "@tanstack/svelte-query",
      infiniteQueryOptions: true,
      mutationOptions: true,
      queryOptions: true,
    },
  ],
});
