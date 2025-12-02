// API client configuration
import { client } from "./generated/client.gen";

// Configure the base URL for API requests
// In development, this will proxy through Vite to http://localhost:8000
// The generated SDK already includes '/v1' in the paths, so we don't need it here.
client.setConfig({
  baseUrl: import.meta.env.VITE_API_URL || "",
});

export { client };
