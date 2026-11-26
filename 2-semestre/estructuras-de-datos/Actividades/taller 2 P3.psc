Algoritmo Problema3
	Definir n, i, j, temp Como Entero
	Definir matriz Como Entero
	Definir k, minIndice Como Entero
	
	// Pedir tamaño de la matriz
	Escribir "Ingrese el tamaño de la matriz cuadrada (n): "
	Leer n
	
	Dimension matriz[n,n]
	
	// Llenar matriz con números aleatorios
	Para i <- 1 Hasta n Hacer
		Para j <- 1 Hasta n Hacer
			matriz[i,j] <- Aleatorio(1,100) // números aleatorios de 1 a 100
		FinPara
	FinPara
	
	// Mostrar matriz original
	Escribir "Matriz Original:"
	Para i <- 1 Hasta n Hacer
		Para j <- 1 Hasta n Hacer
			Escribir Sin Saltar matriz[i,j], " "
		FinPara
		Escribir ""
	FinPara
	
	// Ordenar la diagonal principal (intercambio directo / selección directa)
	Para i <- 1 Hasta n-1 Hacer
		minIndice <- i
		Para j <- i+1 Hasta n Hacer
			Si matriz[j,j] < matriz[minIndice,minIndice] Entonces
				minIndice <- j
			FinSi
		FinPara
		// Intercambiar si es necesario
		Si minIndice <> i Entonces
			temp <- matriz[i,i]
			matriz[i,i] <- matriz[minIndice,minIndice]
			matriz[minIndice,minIndice] <- temp
		FinSi
	FinPara
	
	// Mostrar matriz con diagonal ordenada
	Escribir ""
	Escribir "Matriz con Diagonal Ordenada:"
	Para i <- 1 Hasta n Hacer
		Para j <- 1 Hasta n Hacer
			Escribir Sin Saltar matriz[i,j], " "
		FinPara
		Escribir ""
	FinPara
FinAlgoritmo
