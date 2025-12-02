import { getCircuitV1CircuitsCircuitIdGet } from "$lib/api/generated/sdk.gen";
import type { PageLoad } from "./$types";

export const load: PageLoad = async ({ params }) => {
  try {
    const response = await getCircuitV1CircuitsCircuitIdGet({
      path: { circuit_id: params.id },
    });
    return {
      circuit: response.data,
    };
  } catch (error) {
    console.error("Failed to load circuit:", error);
    return {
      circuit: null,
      error: error,
    };
  }
};
