/**
 * js/select.js
 * Select con búsqueda en tiempo real — reemplaza Select2.
 * Funciona sobre un <select> nativo con CSS puro.
 */

/**
 * Convierte un <select> nativo en un componente con búsqueda.
 * @param {HTMLSelectElement} selectEl  - El select a mejorar
 * @param {string} placeholder          - Texto del input de búsqueda
 */
export function selectBuscable(selectEl, placeholder = "Buscar…") {
  const wrapper = document.createElement("div");
  wrapper.className = "custom-select-wrapper";
  wrapper.style.cssText = "position:relative;";

  const display = document.createElement("div");
  display.className = "form-control select-display";
  display.style.cssText = "cursor:pointer;display:flex;align-items:center;justify-content:space-between;user-select:none;";
  display.innerHTML = `<span class="select-text">${selectEl.options[selectEl.selectedIndex]?.text || placeholder}</span><span>▾</span>`;

  const dropdown = document.createElement("div");
  dropdown.style.cssText = `
    position:absolute; top:calc(100% + 4px); left:0; right:0;
    background:#fff; border:1px solid #e2e8f0; border-radius:8px;
    box-shadow:0 4px 16px rgba(0,0,0,.1); z-index:200; display:none;
    max-height:220px; overflow:hidden; flex-direction:column;
  `;

  const searchInput = document.createElement("input");
  searchInput.type = "text";
  searchInput.placeholder = placeholder;
  searchInput.className = "form-control";
  searchInput.style.cssText = "border:0;border-bottom:1px solid #e2e8f0;border-radius:0;";

  const lista = document.createElement("ul");
  lista.style.cssText = "list-style:none;overflow-y:auto;max-height:170px;margin:0;padding:.3rem 0;";

  dropdown.appendChild(searchInput);
  dropdown.appendChild(lista);

  // Insertar en el DOM
  selectEl.parentNode.insertBefore(wrapper, selectEl);
  wrapper.appendChild(display);
  wrapper.appendChild(dropdown);
  selectEl.style.display = "none";
  wrapper.appendChild(selectEl);

  // Renderizar opciones
  function renderOpciones(filtro = "") {
    lista.innerHTML = "";
    const opciones = Array.from(selectEl.options);
    opciones.forEach((opt) => {
      if (filtro && !opt.text.toLowerCase().includes(filtro.toLowerCase())) return;
      const li = document.createElement("li");
      li.textContent = opt.text;
      li.dataset.value = opt.value;
      li.style.cssText = `padding:.45rem 1rem;cursor:pointer;font-size:.9rem;
        ${opt.value === selectEl.value ? "background:#eff6ff;color:#2563eb;font-weight:500;" : ""}`;
      li.addEventListener("mouseenter", () => li.style.background = "#f8fafc");
      li.addEventListener("mouseleave", () => {
        li.style.background = opt.value === selectEl.value ? "#eff6ff" : "";
      });
      li.addEventListener("click", () => {
        selectEl.value = opt.value;
        selectEl.dispatchEvent(new Event("change", { bubbles: true }));
        display.querySelector(".select-text").textContent = opt.text;
        cerrar();
      });
      lista.appendChild(li);
    });
  }

  function abrir() {
    dropdown.style.display = "flex";
    searchInput.value = "";
    renderOpciones();
    searchInput.focus();
  }

  function cerrar() {
    dropdown.style.display = "none";
  }

  display.addEventListener("click", (e) => {
    e.stopPropagation();
    dropdown.style.display === "none" ? abrir() : cerrar();
  });

  searchInput.addEventListener("input", () => renderOpciones(searchInput.value));
  document.addEventListener("click", cerrar);

  // API pública para actualizar opciones dinámicamente
  selectEl._actualizarOpciones = (nuevasOpciones) => {
    selectEl.innerHTML = nuevasOpciones
      .map((o) => `<option value="${o.id}">${o.nombre}</option>`)
      .join("");
    display.querySelector(".select-text").textContent = nuevasOpciones[0]?.nombre || placeholder;
    selectEl.value = nuevasOpciones[0]?.id || "";
  };
}
