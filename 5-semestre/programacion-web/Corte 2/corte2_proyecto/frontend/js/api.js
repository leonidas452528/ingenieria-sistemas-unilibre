/**
 * js/api.js
 * Capa de comunicación con el backend FastAPI.
 * Todas las peticiones HTTP van aquí — sin lógica de UI.
 */

const API_BASE = "http://localhost:8000/api";

/**
 * Petición genérica con manejo de errores centralizado.
 * @param {string} endpoint
 * @param {RequestInit} opciones
 * @returns {Promise<any>}
 */
async function peticion(endpoint, opciones = {}) {
  const url = `${API_BASE}${endpoint}`;
  const respuesta = await fetch(url, {
    headers: { "Content-Type": "application/json", ...opciones.headers },
    ...opciones,
  });
  const datos = await respuesta.json().catch(() => ({}));
  if (!respuesta.ok) {
    const mensaje = datos.detail || `Error ${respuesta.status}`;
    throw new Error(typeof mensaje === "string" ? mensaje : JSON.stringify(mensaje));
  }
  return datos;
}

// ── Estudiantes ──────────────────────────────────────────────────────

export async function listarEstudiantes({ pagina = 1, porPagina = 10, busqueda = "", orden = "id", direccion = "ASC" } = {}) {
  const params = new URLSearchParams({ pagina, por_pagina: porPagina, orden, direccion });
  if (busqueda) params.set("busqueda", busqueda);
  return peticion(`/estudiantes?${params}`);
}

export async function obtenerEstudiante(id) {
  return peticion(`/estudiantes/${id}`);
}

export async function crearEstudiante(datos) {
  return peticion("/estudiantes", {
    method: "POST",
    body: JSON.stringify(datos),
  });
}

export async function actualizarEstudiante(id, datos) {
  return peticion(`/estudiantes/${id}`, {
    method: "PUT",
    body: JSON.stringify(datos),
  });
}

export async function eliminarEstudiante(id) {
  return peticion(`/estudiantes/${id}`, { method: "DELETE" });
}

export async function eliminarFoto(id) {
  return peticion(`/estudiantes/${id}/foto`, { method: "DELETE" });
}

export async function subirFoto(id, archivo) {
  const form = new FormData();
  form.append("foto", archivo);
  const respuesta = await fetch(`${API_BASE}/estudiantes/${id}/foto`, {
    method: "POST",
    body: form,
  });
  const datos = await respuesta.json().catch(() => ({}));
  if (!respuesta.ok) throw new Error(datos.detail || "Error al subir foto");
  return datos;
}

// ── Geografía ────────────────────────────────────────────────────────

export async function listarPaises() {
  return peticion("/geo/paises");
}

export async function listarCiudades(paisId) {
  return peticion(`/geo/ciudades/${paisId}`);
}
