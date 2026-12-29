import { getJson } from "./api.js";

const stateElement = document.getElementById("state");

async function refreshServiceState() {
  try {
    const health = await getJson("/health");
    if (!health.status || !health.market_data || !health.analysis) {
      throw new Error("Incomplete health response");
    }
    stateElement.dataset.kind = health.status === "ok" ? "ok" : "warn";
    stateElement.textContent = "API: " + health.status
      + " | Veri: " + health.market_data + " | Analiz: " + health.analysis;
  } catch (error) {
    stateElement.dataset.kind = "warn";
    stateElement.textContent = "Yerel servis durumu bilinmiyor";
  } finally {
    window.setTimeout(refreshServiceState, 5000);
  }
}

refreshServiceState();
