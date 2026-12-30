// ================================================
// APP.JS — Lógica global do frontend
// ================================================

const API = "http://localhost:8000/api";

// ——— UTILITÁRIOS ————————————————————————————————
async function fetchJSON(url, options = {}) {
  const res = await fetch(url, options);
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

function formatTime(isoString) {
  if (!isoString) return "";
  return new Date(isoString).toLocaleTimeString("pt-BR");
}

// ——— NAVEGAÇÃO ATIVA ————————————————————————————
function markActiveNav() {
  const path = window.location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll(".nav-link").forEach(link => {
    if (link.getAttribute("href") === path) {
      link.classList.add("active");
    }
  });
}

// ——— BARRA DE STATUS GLOBAL ————————————————————
async function loadStatusBar() {
  const bar = document.getElementById("status-bar");
  if (!bar) return;
  try {
    const progress = await fetchJSON(`${API}/progress`);
    bar.innerHTML = `
      <span class="status-item">
        <span class="status-dot"></span>
        SISTEMA ONLINE
      </span>
      <span class="status-item">
        SUSPEITOS INTERROGADOS: ${progress.suspects_interrogated_count}/${progress.total_suspects}
      </span>
      <span class="status-item">
        EVIDÊNCIAS CONSULTADAS: ${progress.viewed_evidence_count}/${progress.total_evidence}
      </span>
      <span class="status-item">
        PERGUNTAS FEITAS: ${progress.total_questions}
      </span>
    `;
  } catch {
    bar.innerHTML = `<span class="status-item"><span class="status-dot" style="background:var(--red)"></span> SERVIDOR OFFLINE</span>`;
  }
}

// ——— SUSPECTS STORE (cache simples) ————————————
let _suspects = null;
async function getSuspects() {
  if (_suspects) return _suspects;
  _suspects = await fetchJSON(`${API}/suspects`);
  return _suspects;
}

// ——— EVIDENCE STORE ————————————————————————————
let _evidence = null;
async function getEvidence() {
  if (_evidence) return _evidence;
  _evidence = await fetchJSON(`${API}/evidence`);
  return _evidence;
}

// ——— INIT ———————————————————————————————————————
document.addEventListener("DOMContentLoaded", () => {
  markActiveNav();
  loadStatusBar();
});
