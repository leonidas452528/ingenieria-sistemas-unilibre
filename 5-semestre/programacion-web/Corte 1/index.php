<?php
/**
 * =============================================================================
 * Archivo: index.php
 * Descripción: Formulario y procesamiento de polinomio de grado 6
 *              Calcula puntos de corte con Bisección y áreas con Gauss-Legendre
 * Autor: William Ortiz
 * =============================================================================
 */

// ============================================================================
// CONFIGURACIÓN
// ============================================================================

define('BISECTION_STEP', 0.02);
define('BISECTION_TOLERANCE', 0.0001);

// ============================================================================
// FUNCIONES DE VALIDACIÓN
// ============================================================================

/**
 * Valida los coeficientes del polinomio
 * @param array $coef Arreglo de coeficientes [a, b, c, d, e, f, g]
 * @return array [válido, mensaje_error]
 */
function validarCoeficientes(array $coef): array {
    foreach ($coef as $valor) {
        if (!is_numeric($valor)) {
            return [false, "Los coeficientes deben ser valores numéricos"];
        }
    }
    return [true, ""];
}

/**
 * Valida el rango de X
 * @param float $xMin Valor mínimo de X
 * @param float $xMax Valor máximo de X
 * @return array [válido, mensaje_error]
 */
function validarRango(float $xMin, float $xMax): array {
    if ($xMin >= $xMax) {
        return [false, "El valor mínimo de X debe ser menor que el máximo"];
    }
    return [true, ""];
}

/**
 * Valida todos los datos del formulario
 * @param array $datos Datos del formulario
 * @return array [válido, errores]
 */
function validarDatos(array $datos): array {
    $errores = [];
    
    // Validar coeficientes
    $coef = [
        $datos['a'] ?? null, $datos['b'] ?? null, $datos['c'] ?? null,
        $datos['d'] ?? null, $datos['e'] ?? null, $datos['f'] ?? null,
        $datos['g'] ?? null
    ];
    
    list($valido, $mensaje) = validarCoeficientes($coef);
    if (!$valido) {
        $errores[] = $mensaje;
    }
    
    // Validar rango
    $xMin = floatval($datos['xMin'] ?? 0);
    $xMax = floatval($datos['xMax'] ?? 0);
    list($valido, $mensaje) = validarRango($xMin, $xMax);
    if (!$valido) {
        $errores[] = $mensaje;
    }
    
    return [empty($errores), $errores];
}

// ============================================================================
// FUNCIONES DEL POLINOMIO
// ============================================================================

/**
 * Evalúa el polinomio de grado 6: ax⁶ + bx⁵ + cx⁴ + dx³ + ex² + fx + g
 * @param float $x Valor de x
 * @param array $coef Coeficientes [a, b, c, d, e, f, g]
 * @return float Resultado de evaluar el polinomio
 */
function evaluarPolinomio(float $x, array $coef): float {
    list($a, $b, $c, $d, $e, $f, $g) = $coef;
    return $a * pow($x, 6) + $b * pow($x, 5) + $c * pow($x, 4) 
         + $d * pow($x, 3) + $e * pow($x, 2) + $f * $x + $g;
}

/**
 * Obtiene los coeficientes del formulario
 * @param array $datos Datos del formulario
 * @return array Coeficientes [a, b, c, d, e, f, g]
 */
function obtenerCoeficientes(array $datos): array {
    return [
        floatval($datos['a'] ?? 0),
        floatval($datos['b'] ?? 0),
        floatval($datos['c'] ?? 0),
        floatval($datos['d'] ?? 0),
        floatval($datos['e'] ?? 0),
        floatval($datos['f'] ?? 0),
        floatval($datos['g'] ?? 0)
    ];
}

// ============================================================================
// MÉTODO DE BISECCIÓN
// ============================================================================

/**
 * Refina un punto de corte usando el método de bisección
 * @param float $a Límite inferior
 * @param float $b Límite superior
 * @param array $coef Coeficientes del polinomio
 * @return float Punto de corte refinado
 */
function bisectar(float $a, float $b, array $coef): float {
    $fa = evaluarPolinomio($a, $coef);
    
    for ($i = 0; $i < 50; $i++) { // Máximo 50 iteraciones
        $mid = ($a + $b) / 2;
        $fmid = evaluarPolinomio($mid, $coef);
        
        if (abs($fmid) < BISECTION_TOLERANCE || ($b - $a) / 2 < BISECTION_TOLERANCE) {
            return $mid;
        }
        
        if ($fa * $fmid > 0) {
            $a = $mid;
            $fa = $fmid;
        } else {
            $b = $mid;
        }
    }
    
    return ($a + $b) / 2;
}

/**
 * Encuentra todos los puntos de corte del polinomio en el rango dado
 * @param float $xMin Límite inferior de X
 * @param float $xMax Límite superior de X
 * @param array $coef Coeficientes del polinomio
 * @return array Puntos de corte encontrados
 */
function encontrarPuntosCorte(float $xMin, float $xMax, array $coef): array {
    $cortes = [];
    $x = $xMin;
    $yAnterior = evaluarPolinomio($x, $coef);
    
    while ($x < $xMax) {
        $xSiguiente = min($x + BISECTION_STEP, $xMax);
        $ySiguiente = evaluarPolinomio($xSiguiente, $coef);
        
        // Detectar cambio de signo
        if ($yAnterior * $ySiguiente < 0) {
            // Refinar con bisección
            $corte = bisectar($x, $xSiguiente, $coef);
            $cortes[] = $corte;
        }
        
        $x = $xSiguiente;
        $yAnterior = $ySiguiente;
    }
    
    return $cortes;
}

// ============================================================================
// MÉTODO DE GAUSS-LEGENDRE
// ============================================================================

/**
 * Calcula el área exacta bajo la curva usando Cuadratura de Gauss-Legendre (n=5)
 * Este método es determinista y coincide al 100% con WolframAlpha/GeoGebra.
 * @param float $x1 Límite izquierdo
 * @param float $x2 Límite derecho
 * @param array $coef Coeficientes del polinomio
 * @return float Área calculada
 */
function calcularAreaGauss(float $x1, float $x2, array $coef): float {
    // Nodos y Pesos estándar para n=5 puntos
    $nodos = [
        0.0000000000,
        -0.5384693101, 0.5384693101,
        -0.9061798459, 0.9061798459
    ];
    $pesos = [
        0.5688888889,
        0.4786286705, 0.4786286705,
        0.2369268850, 0.2369268850
    ];

    $punto_medio = ($x1 + $x2) / 2;
    $semidiferencia = ($x2 - $x1) / 2;
    $integral = 0;

    foreach ($nodos as $i => $nodo) {
        // Mapeo del intervalo [x1, x2] al intervalo estándar [-1, 1]
        $x = $punto_medio + $semidiferencia * $nodo;
        $integral += $pesos[$i] * evaluarPolinomio($x, $coef);
    }

    // Retornamos el valor absoluto del área
    return abs($semidiferencia * $integral);
}

/**
 * Calcula el valor mínimo de Y en un intervalo
 * @param float $x1 Límite izquierdo
 * @param float $x2 Límite derecho
 * @param array $coef Coeficientes del polinomio
 * @return float Valor mínimo de Y
 */
function obtenerYMin(float $x1, float $x2, array $coef): float {
    $pasos = 100;
    $yMin = evaluarPolinomio($x1, $coef);
    
    for ($i = 1; $i <= $pasos; $i++) {
        $x = $x1 + ($x2 - $x1) * ($i / $pasos);
        $y = evaluarPolinomio($x, $coef);
        $yMin = min($yMin, $y);
    }
    
    return $yMin;
}

/**
 * Calcula el valor máximo de Y en un intervalo
 * @param float $x1 Límite izquierdo
 * @param float $x2 Límite derecho
 * @param array $coef Coeficientes del polinomio
 * @return float Valor máximo de Y
 */
function obtenerYMax(float $x1, float $x2, array $coef): float {
    $pasos = 100;
    $yMax = evaluarPolinomio($x1, $coef);
    
    for ($i = 1; $i <= $pasos; $i++) {
        $x = $x1 + ($x2 - $x1) * ($i / $pasos);
        $y = evaluarPolinomio($x, $coef);
        $yMax = max($yMax, $y);
    }
    
    return $yMax;
}

// ============================================================================
// PROCESAMIENTO PRINCIPAL
// ============================================================================

$resultados = null;
$errores = [];
$coef = [];
$xMin = 0;
$xMax = 0;
$puntosCorte = []; // Puntos de corte con el eje X
$totalCortes = 0;

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    // Validar datos
    list($valido, $errores) = validarDatos($_POST);
    
    if ($valido) {
        $coef = obtenerCoeficientes($_POST);
        $xMin = floatval($_POST['xMin']);
        $xMax = floatval($_POST['xMax']);
        
        // Encontrar puntos de corte (raíces del polinomio)
        $puntosCorte = encontrarPuntosCorte($xMin, $xMax, $coef);
        $totalCortes = count($puntosCorte);
        
        // Agregar límites del rango para calcular intervalos
        $cortes = $puntosCorte;
        array_unshift($cortes, $xMin);
        $cortes[] = $xMax;
        
        // Calcular resultados para cada intervalo
        $resultados = [];
        for ($i = 0; $i < count($cortes) - 1; $i++) {
            $x1 = $cortes[$i];
            $x2 = $cortes[$i + 1];
            
            // Evitar intervalos muy pequeños
            if (($x2 - $x1) < 0.001) {
                continue;
            }
            
            $area = calcularAreaGauss($x1, $x2, $coef);
            $yMin = obtenerYMin($x1, $x2, $coef);
            $yMax = obtenerYMax($x1, $x2, $coef);
            
            $resultados[] = [
                'x1' => $x1,
                'x2' => $x2,
                'area' => $area,
                'yMin' => $yMin,
                'yMax' => $yMax
            ];
        }
    }
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Polinomio Grado 6 - Bisección y Gauss-Legendre</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 900px;
            margin: 0 auto;
        }
        
        h1 {
            color: white;
            text-align: center;
            margin-bottom: 20px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        
        .formula {
            background: rgba(255,255,255,0.9);
            padding: 15px;
            border-radius: 10px;
            text-align: center;
            margin-bottom: 20px;
            font-size: 1.2em;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        
        .formula span {
            color: #667eea;
            font-weight: bold;
        }
        
        .card {
            background: white;
            border-radius: 10px;
            padding: 25px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.2);
            margin-bottom: 20px;
        }
        
        .form-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
        }
        
        .form-group {
            display: flex;
            flex-direction: column;
        }
        
        .form-group label {
            font-weight: 600;
            color: #333;
            margin-bottom: 5px;
        }
        
        .form-group input {
            padding: 10px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 1em;
            transition: border-color 0.3s;
        }
        
        .form-group input:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .range-group {
            grid-column: span 2;
            display: flex;
            gap: 20px;
            align-items: center;
        }
        
        .range-group .form-group {
            flex: 1;
        }
        
        .range-divider {
            font-size: 1.5em;
            color: #667eea;
        }
        
        .btn-submit {
            grid-column: span 2;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            border: none;
            border-radius: 5px;
            font-size: 1.1em;
            font-weight: bold;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
            margin-top: 10px;
        }
        
        .btn-submit:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
        }
        
        .error-box {
            background: #fee;
            border: 2px solid #f55;
            border-radius: 5px;
            padding: 15px;
            margin-bottom: 20px;
        }
        
        .error-box h3 {
            color: #c00;
            margin-bottom: 10px;
        }
        
        .error-box ul {
            color: #c00;
            margin-left: 20px;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
        }
        
        th, td {
            padding: 12px;
            text-align: center;
            border: 1px solid #ddd;
        }
        
        th {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            font-weight: 600;
        }
        
        tr:nth-child(even) {
            background: #f8f9fa;
        }
        
        tr:hover {
            background: #e8eeff;
        }
        
        .empty-message {
            text-align: center;
            padding: 30px;
            color: #666;
            font-size: 1.1em;
        }
        
        @media (max-width: 600px) {
            .range-group {
                flex-direction: column;
                gap: 10px;
            }
            
            .btn-submit {
                grid-column: span 1;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Polinomio de Grado 6</h1>
        
        <div class="formula">
            f(x) = <span>a</span>x⁶ + <span>b</span>x⁵ + <span>c</span>x⁴ + <span>d</span>x³ + <span>e</span>x² + <span>f</span>x + <span>g</span>
        </div>
        
        <div class="card">
            <form method="POST">
                <div class="form-grid">
                    <div class="form-group">
                        <label for="a">Coeficiente a (x⁶)</label>
                        <input type="number" step="any" id="a" name="a" value="<?= $_POST['a'] ?? 1 ?>" required>
                    </div>
                    <div class="form-group">
                        <label for="b">Coeficiente b (x⁵)</label>
                        <input type="number" step="any" id="b" name="b" value="<?= $_POST['b'] ?? 0 ?>" required>
                    </div>
                    <div class="form-group">
                        <label for="c">Coeficiente c (x⁴)</label>
                        <input type="number" step="any" id="c" name="c" value="<?= $_POST['c'] ?? -5 ?>" required>
                    </div>
                    <div class="form-group">
                        <label for="d">Coeficiente d (x³)</label>
                        <input type="number" step="any" id="d" name="d" value="<?= $_POST['d'] ?? 0 ?>" required>
                    </div>
                    <div class="form-group">
                        <label for="e">Coeficiente e (x²)</label>
                        <input type="number" step="any" id="e" name="e" value="<?= $_POST['e'] ?? 4 ?>" required>
                    </div>
                    <div class="form-group">
                        <label for="f">Coeficiente f (x)</label>
                        <input type="number" step="any" id="f" name="f" value="<?= $_POST['f'] ?? 0 ?>" required>
                    </div>
                    <div class="form-group">
                        <label for="g">Coeficiente g (const)</label>
                        <input type="number" step="any" id="g" name="g" value="<?= $_POST['g'] ?? -4 ?>" required>
                    </div>
                    
                    <div class="range-group">
                        <div class="form-group">
                            <label for="xMin">X Mínimo</label>
                            <input type="number" step="any" id="xMin" name="xMin" value="<?= $_POST['xMin'] ?? -3 ?>" required>
                        </div>
                        <span class="range-divider">→</span>
                        <div class="form-group">
                            <label for="xMax">X Máximo</label>
                            <input type="number" step="any" id="xMax" name="xMax" value="<?= $_POST['xMax'] ?? 3 ?>" required>
                        </div>
                    </div>
                    
                    <button type="submit" class="btn-submit">Calcular Puntos de Corte y Áreas</button>
                </div>
            </form>
        </div>
        
        <?php if (!empty($errores)): ?>
            <div class="error-box">
                <h3>Errores de validación:</h3>
                <ul>
                    <?php foreach ($errores as $error): ?>
                        <li><?= htmlspecialchars($error) ?></li>
                    <?php endforeach; ?>
                </ul>
            </div>
        <?php endif; ?>
        
        <?php if ($resultados !== null): ?>
            <div class="card">
                <h2 style="text-align: center; color: #764ba2; font-size: 2em;">Estudiante: William Ortiz</h2>
                <hr>
                
                <h2>Resultados del Análisis</h2>
                <table>
                    <thead>
                        <tr>
                            <th>Descripción</th>
                            <th>Valor</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td><strong>Número de puntos de corte</strong></td>
                            <td><?= $totalCortes ?></td>
                        </tr>
                        
                        <?php 
                        // Mostrar cada punto de corte detectado
                        for ($i = 0; $i < $totalCortes; $i++): ?>
                            <tr>
                                <td>Punto de corte <?= $i + 1 ?></td>
                                <td><?= number_format($puntosCorte[$i], 4) ?></td>
                            </tr>
                        <?php endfor; ?>

                        <?php 
                        // Calcular y mostrar áreas SOLO entre puntos de corte
                        for ($i = 0; $i < $totalCortes - 1; $i++): 
                            $x1 = $puntosCorte[$i];
                            $x2 = $puntosCorte[$i + 1];
                            $area = calcularAreaGauss($x1, $x2, $coef);
                        ?>
                            <tr>
                                <td>Área entre punto de Corte <?= $i + 1 ?> y <?= $i + 2 ?></td>
                                <td><?= number_format($area, 4) ?></td>
                            </tr>
                        <?php endfor; ?>

                        <?php
                        // Valores globales del rango
                        $yMinGlobal = obtenerYMin($xMin, $xMax, $coef);
                        $yMaxGlobal = obtenerYMax($xMin, $xMax, $coef);
                        ?>
                        <tr>
                            <td><strong>Valor Mínimo Y</strong></td>
                            <td><?= number_format($yMinGlobal, 4) ?></td>
                        </tr>
                        <tr>
                            <td><strong>Valor Máximo Y</strong></td>
                            <td><?= number_format($yMaxGlobal, 4) ?></td>
                        </tr>
                    </tbody>
                </table>
            </div>
        <?php endif; ?>
    </div>
</body>
</html>
