// ================================================================
// 1. PRIMOS ENTRE 1,000,000 Y 2,000,000
//    Algoritmo: Criba de Eratóstenes SEGMENTADA
//
//    El patrón clave: para saber si un número N es compuesto,
//    solo hace falta haber encontrado un primo p <= √N.
//    √2,000,000 ≈ 1,414 — solo necesitamos primos menores a 1,414
//    para "tachar" todos los compuestos del rango completo.
// ================================================================

function contarPrimos() {
  const INICIO = 1_000_000;
  const FIN    = 2_000_000;
  const raiz   = Math.ceil(Math.sqrt(FIN)); // ≈ 1,414

  // --- Paso 1: criba pequeña hasta √FIN (solo ~1,414 números) ---
  const cribaBase = new Uint8Array(raiz + 1).fill(1);
  cribaBase[0] = cribaBase[1] = 0;

  const primosBase = [];
  for (let i = 2; i <= raiz; i++) {
    if (cribaBase[i]) {
      primosBase.push(i);
      // El patrón se repite cada p pasos a partir de i²
      for (let j = i * i; j <= raiz; j += i) cribaBase[j] = 0;
    }
  }
  // primosBase tiene solo 231 primos — con esos 231 podemos cribar 1 millón de candidatos

  // --- Paso 2: criba segmentada sobre [INICIO, FIN] ---
  // Usamos un array del TAMAÑO del rango (1,000,001 celdas), no hasta 2M completo
  const segmento = new Uint8Array(FIN - INICIO + 1).fill(1);

  for (const p of primosBase) {
    // Primer múltiplo de p que cae dentro del rango
    let primerMultiplo = Math.ceil(INICIO / p) * p;
    if (primerMultiplo === p) primerMultiplo += p; // no tachar el primo en sí

    // El patrón: tachamos cada p-ésimo número dentro del rango
    for (let j = primerMultiplo; j <= FIN; j += p) {
      segmento[j - INICIO] = 0;
    }
  }

  // Contar los que siguen siendo 1 (primos)
  let cuenta = 0;
  for (let i = 0; i < segmento.length; i++) {
    if (segmento[i]) cuenta++;
  }
  return cuenta;
}


// ================================================================
// 2. PALÍNDROMOS CON AL MENOS 7 CIFRAS ENTRE 1,000,000 Y 10,000,000
//    Algoritmo: Conteo por estructura combinatoria, SIN iterar números
//
//    El patrón clave: los dígitos de la mitad izquierda determinan
//    completamente el palíndromo. Solo contamos las combinaciones
//    válidas de esa mitad.
// ================================================================

function contarPalindromos() {
  // --- Palíndromos de 7 dígitos: d1 d2 d3 d4 d3 d2 d1 ---
  //
  //  La "semilla" son los primeros 4 dígitos: d1d2d3d4 (1000 a 9999)
  //  d1 ∈ [1..9]  → 9 opciones   (no puede empezar en 0)
  //  d2 ∈ [0..9]  → 10 opciones
  //  d3 ∈ [0..9]  → 10 opciones
  //  d4 ∈ [0..9]  → 10 opciones
  //
  //  Total = 9 × 10 × 10 × 10 = 9,000
  //  Rango: [1,000,001 ... 9,999,999] ⊆ [1M, 10M] ✓ (todos caen en rango)
  const palindromos7 = 9 * 10 * 10 * 10; // 9,000

  // --- Palíndromos de 8 dígitos: d1 d2 d3 d4 d4 d3 d2 d1 ---
  //
  //  El MENOR posible: semilla 1000 → 1 0 0 0 0 0 0 1 = 10,000,001
  //  10,000,001 > 10,000,000  →  NINGUNO cae en el rango
  const palindromos8enRango = 0;

  return palindromos7 + palindromos8enRango;
}


// --- Verificación visual: genera los primeros N palíndromos de 7 dígitos ---
function generarEjemplosPalindromos7(n = 5) {
  const ejemplos = [];
  for (let semilla = 1000; semilla < 1000 + n; semilla++) {
    const s = String(semilla);
    // "1234" → "1234" + "321" = "1234321"
    const palindromo = s + s.slice(0, 3).split('').reverse().join('');
    ejemplos.push(Number(palindromo));
  }
  return ejemplos;
}


// ================================================================
// RESULTADOS
// ================================================================
console.log("=== Primos ===");
console.time("tiempo primos");
const totalPrimos = contarPrimos();
console.timeEnd("tiempo primos");
console.log(`Primos entre 1,000,000 y 2,000,000: ${totalPrimos.toLocaleString()}`);
// Esperado: 70,435

console.log("\n=== Palíndromos ===");
const totalPalindromos = contarPalindromos();
console.log(`Palíndromos (≥7 cifras) entre 1,000,000 y 10,000,000: ${totalPalindromos.toLocaleString()}`);
// Esperado: 9,000

console.log("\nEjemplos de palíndromos de 7 dígitos (primeros 5):");
console.log(generarEjemplosPalindromos7(5));
// [1000001, 1001001, 1002001, 1003001, 1004001]

console.log("\nEjemplos de palíndromos de 7 dígitos (últimos 5):");
console.log(generarEjemplosPalindromos7Ultimos(5));

function generarEjemplosPalindromos7Ultimos(n) {
  const ejemplos = [];
  for (let semilla = 10000 - n; semilla < 10000; semilla++) {
    const s = String(semilla);
    const palindromo = s + s.slice(0, 3).split('').reverse().join('');
    ejemplos.push(Number(palindromo));
  }
  return ejemplos;
}
// [9995999, 9996999, 9997999, 9998999, 9999999]
