// =========================================================
// FUNCIONES Y PROCESOS AUXILIARES (BASE 1)
// =========================================================

// Proceso para Radix Sort adaptado a descendente
SubProceso OperacionRadix(vector Por Referencia, n)
	Definir i, j, k, mayor, expe, numOperaciones, aux, digito Como Entero
	numOperaciones <- 0
	
	// Declaración de estructuras de tamaño n o 10
	Dimension bucket[n]
	Dimension conteo[10] // Para dígitos 0-9 (usaremos índices 1 a 10 en PSeInt)
	
	// Encontrar el mayor número (Base 1)
	mayor <- vector[1]
	Para i <- 2 Hasta n Hacer
		Si vector[i] > mayor Entonces
			mayor <- vector[i]
		FinSi
	FinPara
	
	expe <- 1
	Mientras trunc(mayor/expe) > 0 Hacer
		
		// Inicializar conteo (usando índice 1 a 10 para dígitos 0 a 9)
		Para i <- 1 Hasta 10 Hacer
			conteo[i] <- 0
		FinPara
		
		// 1. Contar dígitos (Base 1)
		Para i <- 1 Hasta n Hacer
			aux <- trunc(vector[i] / expe)
			// digito 0-9, se mapea a índice 1-10
			digito <- (aux mod 10) + 1 
			conteo[digito] <- conteo[digito] + 1
		FinPara
		
		// 2. Suma acumulada INVERSA para Descendente
        // El dígito más alto (índice 10, que es el 9) debe tener la posición inicial.
		conteo[10] <- conteo[10]
		Para i <- 9 Hasta 1 Con Paso -1 Hacer // De índice 9 (dígito 8) a índice 1 (dígito 0)
			conteo[i] <- conteo[i+1] + conteo[i]
		FinPara
		
		// 3. Colocar en bucket (Base 1)
		// Iterar de derecha a izquierda (desde n hasta 1) para estabilidad
		Para i <- n Hasta 1 Con Paso -1 Hacer 
			aux <- trunc(vector[i] / expe)
			digito <- (aux mod 10) + 1 
			
			// Usar el conteo acumulado para determinar la posición y decrementar
			bucket[conteo[digito]] <- vector[i]
			conteo[digito] <- conteo[digito] - 1
			numOperaciones <- numOperaciones + 1
		FinPara
		
		// 4. Copiar desde bucket a vector (Base 1)
		Para i <- 1 Hasta n Hacer
			vector[i] <- bucket[i]
		FinPara
		
		expe <- expe * 10
	FinMientras
	
	// Mostrar resultados
	Escribir "Vector Ordenado Descendente:"
	Para i <- 1 Hasta n Hacer
		Escribir Sin Saltar vector[i], " "
	FinPara
	Escribir ""
	Escribir "Complejidad aproximada: O(k * (n + b))" // k: número de dígitos, b: base (10)
	Escribir "Número de operaciones (simuladas): ", numOperaciones
FinSubProceso

// Proceso para Inserción Directa descendente
SubProceso OperacionInsercion(vector Por Referencia, n)
	Definir i, j, temp, numOperaciones Como Entero
	numOperaciones <- 0
	
	Para i <- 2 Hasta n Hacer // Empieza en el segundo elemento (índice 2)
		temp <- vector[i]
		j <- i - 1
		Mientras j >= 1 Y vector[j] < temp Hacer // Condición Descendente
			vector[j+1] <- vector[j]
			j <- j - 1
			numOperaciones <- numOperaciones + 1
		FinMientras
		vector[j+1] <- temp
		numOperaciones <- numOperaciones + 1
	FinPara
	
	// Mostrar resultados
	Escribir "Vector Ordenado Descendente:"
	Para i <- 1 Hasta n Hacer
		Escribir Sin Saltar vector[i], " "
	FinPara
	Escribir ""
	Escribir "Complejidad aproximada: O(n^2)"
	Escribir "Número de operaciones (simuladas): ", numOperaciones
FinSubProceso

// Proceso para Shell Sort descendente
SubProceso OperacionShell(vector Por Referencia, n)
	Definir salto, i, j, temp, numOperaciones Como Entero
	numOperaciones <- 0
	
	salto <- trunc(n/2)
	Mientras salto > 0 Hacer
		Para i <- salto + 1 Hasta n Hacer // Empieza el sub-arreglo en salto + 1 (Base 1)
			temp <- vector[i]
			j <- i - salto
			
			// Condición Descendente
			Mientras j >= 1 Y vector[j] < temp Hacer 
				vector[j+salto] <- vector[j]
				j <- j - salto
				numOperaciones <- numOperaciones + 1
			FinMientras
			vector[j+salto] <- temp
		FinPara
		salto <- trunc(salto/2)
	FinMientras
	
	// Mostrar resultados
	Escribir "Vector Ordenado Descendente:"
	Para i <- 1 Hasta n Hacer
		Escribir Sin Saltar vector[i], " "
	FinPara
	Escribir ""
	Escribir "Complejidad aproximada: O(n log n)"
	Escribir "Número de operaciones (simuladas): ", numOperaciones
FinSubProceso


// =========================================================
// ALGORITMO PRINCIPAL (BASE 1)
// =========================================================
Algoritmo Problema_6_Corregido
	// Definir todas las variables que se usarán
	Definir n, i, j, opcion Como Entero
	// Definir los vectores aquí
	Definir vectorOrigen Como Entero
	Definir vectorOrdenado Como Entero
	
	// Pedir tamaño del vector
	Escribir "Ingrese la cantidad de numeros:"
	Leer n
	
	// Validar que n sea positivo
	Si n <= 0 Entonces
		Escribir "El tamaño debe ser un numero positivo."
		n <- 10
		Escribir "Se usara n =", n
	FinSi
	
	// Dimensionar los vectores (Base 1)
	Dimension vectorOrigen[n]
	Dimension vectorOrdenado[n]
	
	// Llenar vector origen con aleatorios (Base 1)
	Para i <- 1 Hasta n Hacer
		vectorOrigen[i] <- Aleatorio(1,1000) // Aleatorios entre 1 y 1000
	FinPara
	
	// Mostrar vector origen (Base 1)
	Escribir ""
	Escribir "Vector Origen:"
	Para i <- 1 Hasta n Hacer
		Escribir Sin Saltar vectorOrigen[i], " "
	FinPara
	Escribir ""
	
	// Pedir método de ordenamiento
	Escribir ""
	Escribir "¿Que metodo desea usar?"
	Escribir "1. Radix Sort (Descendente)"
	Escribir "2. Insercion Directa (Descendente)"
	Escribir "3. Shell Sort (Descendente)"
	Leer opcion
	
	// Copiar vector original para no modificarlo (Base 1)
	Para i <- 1 Hasta n Hacer
		vectorOrdenado[i] <- vectorOrigen[i]
	FinPara
	
	// Aplicar el metodo segun la opcion elegida
	Segun opcion Hacer
		Caso 1:
			Escribir ""
			Escribir "Metodo: Radix Sort Descendente"
			OperacionRadix(vectorOrdenado, n)
		Caso 2:
			Escribir ""
			Escribir "Metodo: Insercion Directa Descendente"
			OperacionInsercion(vectorOrdenado, n)
		Caso 3:
			Escribir ""
			Escribir "Metodo: Shell Sort Descendente"
			OperacionShell(vectorOrdenado, n)
		De Otro Modo:
			Escribir "Opcion invalida. Se usara Insercion Directa."
			Escribir ""
			Escribir "Metodo: Insercion Directa Descendente"
			OperacionInsercion(vectorOrdenado, n)
	FinSegun
FinAlgoritmo