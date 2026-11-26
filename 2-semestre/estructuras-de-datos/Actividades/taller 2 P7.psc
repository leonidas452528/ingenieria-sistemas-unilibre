Algoritmo Problema_7_Busqueda_Secuencial_Definitiva
	// Definir variables
	Definir n, i, j, numeroBuscar, filaEncontrada, columnaEncontrada, contador Como Entero
	// Definicion de las banderas
	Definir encontrado, bandera_salida Como Logico 
    Definir NUM_COLUMNAS Como Entero; NUM_COLUMNAS <- 2
    
    // Pedir tamaño de la matriz
	Escribir "Ingrese la cantidad de filas (n):"
	Leer n
	
	// Validar que n sea positivo
	Si n <= 0 Entonces
		Escribir "El numero de filas debe ser positivo."
		n <- 5 // Valor por defecto
		Escribir "Se usara n =", n
	FinSi
	
	// Definir dimensiones de las matrices (Base 1)
	Dimension matriz[n, NUM_COLUMNAS]
    Dimension posiciones_encontradas[n * NUM_COLUMNAS, NUM_COLUMNAS] 
	
	// Llenar la matriz con numeros aleatorios (Base 1)
	Para i <- 1 Hasta n Hacer
		Para j <- 1 Hasta NUM_COLUMNAS Hacer 
			matriz[i,j] <- Aleatorio(1,100)
		FinPara
	FinPara
	
	// Mostrar la matriz (Base 1)
	Escribir ""
	Escribir "Matriz generada (" , n , "x" , NUM_COLUMNAS , "):"
	Para i <- 1 Hasta n Hacer
		Para j <- 1 Hasta NUM_COLUMNAS Hacer
			Escribir Sin Saltar matriz[i,j], " "
		FinPara
		Escribir ""
	FinPara
	
	// Pedir numero a buscar
	Escribir ""
	Escribir "Ingrese el numero que desea buscar:"
	Leer numeroBuscar
	
	// =========================================================
	// PROBLEMA 7A: Primera búsqueda y detención (SOLUCION FINAL ROBUSTA)
	// =========================================================
	Escribir "--- 7A: Busqueda de la Primera Ocurrencia (Estructura con Mientras) ---"
	encontrado <- Falso
    bandera_salida <- Falso 
    i <- 1 // Inicializar el contador de filas
	
    // ?? Usamos un ciclo Mientras para controlar la salida principal con la bandera
	Mientras (i <= n) Y (No bandera_salida) Hacer 
        j <- 1 // Inicializar el contador de columnas
        
        Mientras (j <= NUM_COLUMNAS) Y (No bandera_salida) Hacer
            Si matriz[i,j] = numeroBuscar Entonces
                encontrado <- Verdadero
                filaEncontrada <- i
                columnaEncontrada <- j
                // ?? Activamos bandera para salir de ambos Mientras Que
                bandera_salida <- Verdadero
            FinSi
            j <- j + 1 // Avanzamos J
        FinMientras
        i <- i + 1 // Avanzamos I
	FinMientras
	
	// Mostrar resultado de la primera búsqueda
	Si encontrado Entonces
		Escribir "¡Dato encontrado! Primera ubicacion (Fila, Columna): (", filaEncontrada, ", ", columnaEncontrada, ")"
	Sino
		Escribir "El numero no aparece en la matriz."
	FinSi
	
	// =========================================================
	// PROBLEMA 7B: Contar todas las apariciones (Se usa FOR ya que requiere recorrer todo)
	// =========================================================
	Escribir ""
	Escribir "--- 7B: Contar y Mostrar Todas las Ocurrencias ---"
	contador <- 0
	
	Para i <- 1 Hasta n Hacer
		Para j <- 1 Hasta NUM_COLUMNAS Hacer
			Si matriz[i,j] = numeroBuscar Entonces
				contador <- contador + 1
                posiciones_encontradas[contador, 1] <- i 
                posiciones_encontradas[contador, 2] <- j
			FinSi
		FinPara
	FinPara
	
	// Mostrar resultado de la segunda búsqueda
	Si contador > 0 Entonces
		Escribir "¡Dato encontrado! El numero se encontro ", contador, " veces en total."
        Escribir Sin Saltar "Posiciones (Fila, Columna): "
        Para i <- 1 Hasta contador Hacer
            Escribir Sin Saltar "(", posiciones_encontradas[i, 1], ",", posiciones_encontradas[i, 2], ") "
        FinPara
        Escribir "" 
	Sino
		Escribir "El numero no se encontro en la matriz."
	FinSi
FinAlgoritmo