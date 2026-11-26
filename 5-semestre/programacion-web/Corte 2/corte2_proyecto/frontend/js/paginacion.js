/**
 * js/paginacion.js
 * Genera el HTML de controles de paginación y maneja eventos.
 * Es completamente independiente del contenido de la tabla.
 */

/**
 * @typedef {Object} ConfigPaginacion
 * @property {number} total       - Total de registros
 * @property {number} pagina      - Página actual (1-based)
 * @property {number} porPagina   - Registros por página
 * @property {number} totalPaginas
 * @property {function(number): void} onChange - Callback al cambiar de página
 */

/**
 * Renderiza los controles de paginación dentro de un elemento.
 * @param {HTMLElement} contenedor
 * @param {ConfigPaginacion} config
 */
export function renderPaginacion(contenedor, { total, pagina, porPagina, totalPaginas, onChange }) {
  const inicio = Math.min((pagina - 1) * porPagina + 1, total);
  const fin    = Math.min(pagina * porPagina, total);

  contenedor.innerHTML = `
    <span class="pagination-info">
      Mostrando <strong>${inicio}–${fin}</strong> de <strong>${total}</strong> registros
    </span>
    <div class="pagination-controls" id="pag-controls"></div>
  `;

  const ctrl = contenedor.querySelector("#pag-controls");
  const botonesVisibles = paginasVisibles(pagina, totalPaginas);

  // Botón «anterior»
  const btnPrev = crearBoton("‹", pagina === 1, () => onChange(pagina - 1));
  ctrl.appendChild(btnPrev);

  botonesVisibles.forEach((item) => {
    if (item === "...") {
      const span = document.createElement("span");
      span.className = "page-btn";
      span.style.cursor = "default";
      span.textContent = "…";
      ctrl.appendChild(span);
    } else {
      const btn = crearBoton(item, false, () => onChange(item));
      if (item === pagina) btn.classList.add("active");
      ctrl.appendChild(btn);
    }
  });

  // Botón «siguiente»
  const btnNext = crearBoton("›", pagina === totalPaginas, () => onChange(pagina + 1));
  ctrl.appendChild(btnNext);
}

/** Calcula qué números/elipsis mostrar */
function paginasVisibles(actual, total) {
  if (total <= 7) return Array.from({ length: total }, (_, i) => i + 1);
  const resultado = [];
  const delta = 2;
  for (let i = 1; i <= total; i++) {
    if (i === 1 || i === total || (i >= actual - delta && i <= actual + delta)) {
      resultado.push(i);
    } else if (resultado[resultado.length - 1] !== "...") {
      resultado.push("...");
    }
  }
  return resultado;
}

function crearBoton(texto, deshabilitado, callback) {
  const btn = document.createElement("button");
  btn.className = "page-btn";
  btn.textContent = texto;
  btn.disabled = deshabilitado;
  btn.addEventListener("click", callback);
  return btn;
}
