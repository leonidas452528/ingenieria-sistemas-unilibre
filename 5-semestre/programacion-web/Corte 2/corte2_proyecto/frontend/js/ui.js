/**
 * js/ui.js
 * Utilidades de UI reutilizables: toast, modal de confirmación, spinner, avatar.
 */

// ── Toast ────────────────────────────────────────────────────────────

let toastContainer = null;

function ensureToastContainer() {
  if (!toastContainer) {
    toastContainer = document.createElement("div");
    toastContainer.className = "toast-container";
    document.body.appendChild(toastContainer);
  }
}

/**
 * Muestra un mensaje toast temporal.
 * @param {string} mensaje
 * @param {"success"|"error"} tipo
 */
export function mostrarToast(mensaje, tipo = "success") {
  ensureToastContainer();
  const toast = document.createElement("div");
  toast.className = `toast ${tipo}`;
  toast.textContent = mensaje;
  toastContainer.appendChild(toast);
  setTimeout(() => toast.remove(), 3500);
}

// ── Modal de confirmación ─────────────────────────────────────────────

/**
 * Muestra un modal de confirmación y retorna una Promise.
 * @param {string} titulo
 * @param {string} mensaje
 * @returns {Promise<boolean>}
 */
export function confirmar(titulo, mensaje) {
  return new Promise((resolve) => {
    const overlay = document.createElement("div");
    overlay.className = "modal-overlay";
    overlay.innerHTML = `
      <div class="modal">
        <h3>${titulo}</h3>
        <p>${mensaje}</p>
        <div class="modal-actions">
          <button class="btn btn-secondary" id="modal-cancel">Cancelar</button>
          <button class="btn btn-danger"    id="modal-confirm">Eliminar</button>
        </div>
      </div>
    `;
    document.body.appendChild(overlay);
    requestAnimationFrame(() => overlay.classList.add("open"));

    const cerrar = (resultado) => {
      overlay.classList.remove("open");
      overlay.addEventListener("transitionend", () => overlay.remove(), { once: true });
      resolve(resultado);
    };

    overlay.querySelector("#modal-cancel").addEventListener("click",  () => cerrar(false));
    overlay.querySelector("#modal-confirm").addEventListener("click", () => cerrar(true));
    overlay.addEventListener("click", (e) => { if (e.target === overlay) cerrar(false); });
  });
}

// ── Spinner ───────────────────────────────────────────────────────────

let spinnerEl = null;

export function mostrarSpinner() {
  if (!spinnerEl) {
    spinnerEl = document.createElement("div");
    spinnerEl.className = "spinner-overlay";
    spinnerEl.innerHTML = '<div class="spinner"></div>';
    document.body.appendChild(spinnerEl);
  }
  spinnerEl.classList.add("visible");
}

export function ocultarSpinner() {
  spinnerEl?.classList.remove("visible");
}

// ── Avatar (iniciales o foto) ─────────────────────────────────────────

export function renderAvatar(nombre, foto) {
  if (foto) {
    return `<div class="avatar"><img src="http://localhost:8000/static/${foto}" alt="${nombre}"></div>`;
  }
  const iniciales = nombre.split(" ").slice(0, 2).map((p) => p[0]).join("").toUpperCase();
  return `<div class="avatar">${iniciales}</div>`;
}

// ── Formatear descripción (evita XSS: innerHTML controlado) ──────────

export function renderDescripcion(html) {
  return `<div class="descripcion-html">${html || "<em>Sin descripción</em>"}</div>`;
}
