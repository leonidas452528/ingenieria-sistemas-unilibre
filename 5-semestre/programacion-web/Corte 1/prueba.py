import random
import math

# ============================================================================
# CONFIGURACIÓN
# ============================================================================

BISECTION_STEP = 0.02
BISECTION_TOLERANCE = 0.0001


# ============================================================================
# FUNCIONES DEL POLINOMIO
# ============================================================================

def evaluar_polinomio(x, coef):
    """
    Evalúa el polinomio de grado 6: ax⁶ + bx⁵ + cx⁴ + dx³ + ex² + fx + g
    """
    a, b, c, d, e, f, g = coef
    resultado = (a * (x**6)) + (b * (x**5)) + (c * (x**4)) + (d * (x**3)) + (e * (x**2)) + (f * x) + g
    return resultado

# ============================================================================
# MÉTODO DE BISECCIÓN
# ============================================================================

def bisectar(a, b, coef):
    """
    Refina un punto de corte usando el método de bisección
    """
    fa = evaluar_polinomio(a, coef)
    
    i = 0
    while i < 50: # Máximo 50 iteraciones
        mid = (a + b) / 2
        fmid = evaluar_polinomio(mid, coef)
        
        if abs(fmid) < BISECTION_TOLERANCE or (b - a) / 2 < BISECTION_TOLERANCE:
            return mid
        
        if fa * fmid > 0:
            a = mid
            fa = fmid
        else:
            b = mid
        i += 1
    
    return (a + b) / 2

def encontrar_puntos_corte(x_min, x_max, coef):
    """
    Encuentra todos los puntos de corte del polinomio en el rango dado
    """
    cortes = []
    x = x_min
    y_anterior = evaluar_polinomio(x, coef)
    
    while x < x_max:
        x_siguiente = min(x + BISECTION_STEP, x_max)
        y_siguiente = evaluar_polinomio(x_siguiente, coef)
        
        # Detectar cambio de signo
        if y_anterior * y_siguiente < 0:
            # Refinar con bisección
            corte = bisectar(x, x_siguiente, coef)
            cortes.append(corte)
        
        x = x_siguiente
        y_anterior = y_siguiente
    
    return cortes

# ============================================================================
# MÉTODO DE GAUSS-LEGENDRE
# ============================================================================

def calcular_area_gauss(x1, x2, coef):
    """
    Calcula el área bajo la curva usando Cuadratura de Gauss-Legendre (n=5).
    Este método es determinista y muy preciso para polinomios.
    """
    # Nodos y Pesos estándar para n=5 puntos
    nodos = [
        0.0000000000,
        -0.5384693101, 0.5384693101,
        -0.9061798459, 0.9061798459
    ]
    pesos = [
        0.5688888889,
        0.4786286705, 0.4786286705,
        0.2369268850, 0.2369268850
    ]

    punto_medio = (x1 + x2) / 2
    semidiferencia = (x2 - x1) / 2
    integral = 0.0

    i = 0
    while i < len(nodos):
        # Mapeo del intervalo [x1, x2] al intervalo estándar [-1, 1]
        x = punto_medio + semidiferencia * nodos[i]
        integral += pesos[i] * evaluar_polinomio(x, coef)
        i += 1

    # La fórmula de Gauss-Legendre devuelve el área firmada. 
    # La versión PHP usaba abs(), así que aquí también para consistencia.
    return abs(semidiferencia * integral)



def obtener_y_min(x1, x2, coef):
    """
    Calcula el valor mínimo de Y en un intervalo
    """
    pasos = 100
    y_min_val = evaluar_polinomio(x1, coef)
    
    i = 1
    while i <= pasos:
        x = x1 + (x2 - x1) * (i / pasos)
        y = evaluar_polinomio(x, coef)
        if y < y_min_val:
            y_min_val = y
        i += 1
    
    return y_min_val


def obtener_y_max(x1, x2, coef):
    """
    Calcula el valor máximo de Y en un intervalo
    """
    pasos = 100
    y_max_val = evaluar_polinomio(x1, coef)
    
    i = 1
    while i <= pasos:
        x = x1 + (x2 - x1) * (i / pasos)
        y = evaluar_polinomio(x, coef)
        if y > y_max_val:
            y_max_val = y
        i += 1
        
    return y_max_val

# ============================================================================
# PROCESAMIENTO PRINCIPAL
# ============================================================================

def obtener_datos_por_defecto():
    """
    Devuelve los coeficientes y el rango de X por defecto para la ejecución no interactiva.
    """
    print("=======================================================")
    print("Cálculo de Polinomio de Grado 6 (Usando valores por defecto)")
    print("=======================================================")
    
    # Coeficientes por defecto
    coef = [1, 0, -5, 0, 4, 0, -4]
    
    # Rango X por defecto
    x_min = -3.0
    x_max = 3.0
    
    print("Coeficientes (a-g):", coef)
    print("Rango X:", [x_min, x_max])
    
    return coef, x_min, x_max

def main():
    """
    Función principal del programa
    """
    # Autor: William Ortiz y Valentina Narváez
    
    coef, x_min, x_max = obtener_datos_por_defecto()
    
    # Encontrar puntos de corte
    puntos_corte = encontrar_puntos_corte(x_min, x_max, coef)
    total_cortes = len(puntos_corte)
    
    print("\n=======================================================")
    print("      Estudiantes: William Ortiz y Valentina Narváez")
    print("=======================================================")
    
    print("\nResultados del Análisis")
    print("-------------------------------------------------------")
    
    print(f"{'Descripción':<40} {'Valor'}")
    print("-------------------------------------------------------")
    
    print(f"{'Número de puntos de corte':<40} {total_cortes}")

    # Mostrar cada punto de corte
    if total_cortes > 0:
        i = 0
        while i < total_cortes:
            desc = f"Punto de corte {i + 1}"
            valor = f"{puntos_corte[i]:.4f}"
            print(f"{desc:<40} {valor}")
            i += 1

    # Calcular y mostrar áreas SOLO entre puntos de corte
    if total_cortes > 1:
        i = 0
        while i < total_cortes - 1:
            x1 = puntos_corte[i]
            x2 = puntos_corte[i + 1]
            area = calcular_area_gauss(x1, x2, coef)
            desc = f"Área entre punto de Corte {i + 1} y {i + 2}"
            valor = f"{area:.4f}"
            print(f"{desc:<40} {valor}")
            i += 1

    # Valores globales del rango
    y_min_global = obtener_y_min(x_min, x_max, coef)
    y_max_global = obtener_y_max(x_min, x_max, coef)
    
    print(f"{'Valor Mínimo Y en rango':<40} {y_min_global:.4f}")
    print(f"{'Valor Máximo Y en rango':<40} {y_max_global:.4f}")
    print("-------------------------------------------------------")
        
if __name__ == "__main__":
    main()
