import type { Handle } from "@sveltejs/kit";

export const handle: Handle = async ({ event, resolve }) => {
  const backendUrl = process.env.BACKEND_URL || "http://localhost:8000";

  if (event.url.pathname.startsWith("/v1")) {
    const targetUrl = `${backendUrl}${event.url.pathname}${event.url.search}`;

    const headers = new Headers(event.request.headers);
    headers.delete("host");
    headers.delete("connection");

    try {
      const response = await fetch(targetUrl, {
        method: event.request.method,
        headers,
        body:
          event.request.method !== "GET" && event.request.method !== "HEAD"
            ? await event.request.text()
            : undefined,
      });

      const responseHeaders = new Headers(response.headers);
      responseHeaders.delete("transfer-encoding");

      return new Response(response.body, {
        status: response.status,
        statusText: response.statusText,
        headers: responseHeaders,
      });
    } catch (error) {
      return new Response(
        JSON.stringify({
          detail: `Failed to connect to backend: ${error instanceof Error ? error.message : "Unknown error"}`,
        }),
        {
          status: 502,
          headers: { "Content-Type": "application/json" },
        },
      );
    }
  }

  return resolve(event);
};
