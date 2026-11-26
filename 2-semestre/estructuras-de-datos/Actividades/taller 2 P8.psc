Algoritmo Problema_8_Busqueda_Binaria_Base_1
	// Definir variables
	Definir n, i, j, temp, numBuscar, inicio, final, medio, comparaciones Como Entero
	Definir encontrado Como Logico
	
	// Pedir tamaño del vector
	Escribir "Ingrese la cantidad de numeros (n):"
	Leer n
	
	// Validar que n sea positivo
	Si n <= 0 Entonces
		Escribir "El tamaño debe ser un numero positivo."
		n <- 10 // Valor por defecto
		Escribir "Se usara n =", n
	FinSi
	
	// Definir y llenar el vector (Base 1: de 1 hasta n)
	Dimension vector[n]
	Para i <- 1 Hasta n Hacer
		vector[i] <- Aleatorio(1,100)
	FinPara
	
	// Mostrar el vector original (Base 1)
	Escribir ""
	Escribir "Vector generado:"
	Para i <- 1 Hasta n Hacer
		Escribir Sin Saltar vector[i], " "
	FinPara
	Escribir ""
	
	// --- Ordenar el vector de mayor a menor (Descendente) ---
	// Usando Burbuja Simple (Base 1)
	Para i <- 1 Hasta n - 1 Hacer
		Para j <- 1 Hasta n - i Hacer
			// Si el actual es menor que el siguiente, se intercambian (Descendente)
			Si vector[j] < vector[j+1] Entonces
				// Intercambiar
				temp <- vector[j]
				vector[j] <- vector[j+1]
				vector[j+1] <- temp
			FinSi
		FinPara
	FinPara
	
	// Mostrar vector ordenado (Base 1)
	Escribir ""
	Escribir "Vector ordenado de mayor a menor:"
	Para i <- 1 Hasta n Hacer
		Escribir Sin Saltar vector[i], " "
	FinPara
	Escribir ""
	
	// Pedir número a buscar
	Escribir ""
	Escribir "Ingrese el numero que desea buscar:"
	Leer numBuscar
	
	// --- Búsqueda binaria Descendente (Base 1) ---
	inicio <- 1          // Comienza en 1
	final <- n           // Termina en n
	encontrado <- Falso
	comparaciones <- 0
	
	Mientras inicio <= final Y No encontrado Hacer
		medio <- trunc((inicio + final) / 2)
		comparaciones <- comparaciones + 1
		
		Si vector[medio] = numBuscar Entonces
			encontrado <- Verdadero
		Sino
			// Lógica para vector DESCENDENTE:
			// Si el valor medio es MENOR que el buscado, el buscado debe estar a la IZQUIERDA (mayor índice).
			Si vector[medio] < numBuscar Entonces
				final <- medio - 1 // Buscar en la primera mitad (mayores)
			Sino
				inicio <- medio + 1 // Buscar en la segunda mitad (menores)
			FinSi
		FinSi
	FinMientras
	
	// Mostrar resultados
	Escribir ""
	Si encontrado Entonces
		Escribir "¡Valor encontrado!"
		// La posición es la variable 'medio' donde se encontró
		Escribir "El numero ", numBuscar, " se encuentra en la posicion ", medio, " del vector ordenado."
	Sino
		Escribir "Numero no encontrado en el vector."
	FinSi
	
	Escribir "Operaciones de comparacion requeridas: ", comparaciones
FinAlgoritmo