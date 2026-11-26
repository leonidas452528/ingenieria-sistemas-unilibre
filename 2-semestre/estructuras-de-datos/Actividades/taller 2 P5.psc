// =========================================================
// DEFINICION DEL PROCESO: Ordenamiento por Selección
// Este bloque debe estar FUERA del Algoritmo principal.
// =========================================================
SubProceso OrdenamientoSeleccion(cod Por Referencia, ape Por Referencia, dim_n, criterio)
    Definir i, j, min_idx Como Entero
    Definir aux_cod Como Entero
    Definir aux_ape Como Cadena
    
    Para i <- 1 Hasta dim_n - 1 Con Paso 1 Hacer
        min_idx <- i
        
        Para j <- i + 1 Hasta dim_n Con Paso 1 Hacer
            Si criterio = 1 Entonces // Criterio 1: Código (Ascendente)
                Si cod[j] < cod[min_idx] Entonces
                    min_idx <- j
                FinSi
            Sino 
				Si criterio = 2 Entonces // Criterio 2: Apellido (Alfabético Ascendente)
					Si ape[j] < ape[min_idx] Entonces
						min_idx <- j
					FinSi
				FinSi
			FinSi
			
		FinPara
			
		// Intercambio si se encontró un nuevo mínimo
		Si min_idx <> i Entonces
			// 1. Intercambio de Código
			aux_cod <- cod[i]
			cod[i] <- cod[min_idx]
			cod[min_idx] <- aux_cod
				
			// 2. Intercambio de Apellido
			aux_ape <- ape[i]
			ape[i] <- ape[min_idx]
			ape[min_idx] <- aux_ape
		FinSi
	FinPara
FinSubProceso
// =========================================================
// ALGORITMO PRINCIPAL
// =========================================================
Algoritmo Problema_5_Seleccion_Doble_Criterio
    // Definición de variables
    Definir n, i, opcion Como Entero
    
    Escribir "Ingrese el numero de estudiantes (n):"
    Leer n
    
    // Declaración de dimensiones por separado
    Dimension codigo[n] // Columna 1: Código (Entero)
    Dimension apellido[n] // Columna 2: Apellido (Cadena)
    
    // --- Llenar los vectores ---
    Escribir "--- Ingrese los datos de los estudiantes (Codigos Aleatorios) ---"
    Para i <- 1 Hasta n Con Paso 1 Hacer
        codigo[i] <- Aleatorio(1000, 9999) 
        Escribir "Codigo [", i, "]: ", codigo[i]
        Escribir Sin Saltar "Apellido [", i, "]: "
        Leer apellido[i]
    FinPara
    
    // --- Menú de Opciones y Llamada al Proceso ---
    Escribir ""
    Escribir "--- Opciones de Ordenamiento ---"
    Escribir "1. Ordenar por Codigo (Ascendente)"
    Escribir "2. Ordenar por Apellido (Alfabetico Ascendente)"
    Escribir "Ingrese su opcion:"
    Leer opcion
    
    Segun opcion Hacer
        1:
            // Llamada al Proceso (Criterio 1: Código)
            OrdenamientoSeleccion(codigo, apellido, n, 1) 
            Escribir "Ordenamiento realizado por Codigo."
        2:
            // Llamada al Proceso (Criterio 2: Apellido)
            OrdenamientoSeleccion(codigo, apellido, n, 2) 
            Escribir "Ordenamiento realizado por Apellido."
        De Otro Modo:
            Escribir "Opcion no valida. No se realizara el ordenamiento."
    FinSegun
    
    // --- Mostrar Matriz Resultante ---
    Escribir ""
    Escribir "--- Matriz Resultante Ordenada ---"
    Escribir "Codigo | Apellido"
    Escribir "--------------------"
    Para i <- 1 Hasta n Con Paso 1 Hacer
        Escribir codigo[i], " | ", apellido[i]
    FinPara
    
FinAlgoritmo