export async function getJson(path, timeoutMs = 4000) {
  if (!path.startsWith("/") || path.startsWith("//")) {
    throw new Error("Invalid local API path");
  }
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const response = await fetch(path, {
      cache: "no-store",
      signal: controller.signal,
      headers: { Accept: "application/json" },
    });
    const payload = await response.json();
    if (!response.ok) {
      const error = new Error(payload.message || "API request failed");
      error.code = payload.error || "http_error";
      error.requestId = payload.request_id || null;
      throw error;
    }
    return payload;
  } finally {
    clearTimeout(timer);
  }
}
