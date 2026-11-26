Algoritmo Problema1
	Definir n, i, j, salto, temp Como Entero
	Definir vectorOrigen, matriz Como Entero
	
	// Pedir tamaño del vector
	Escribir "Ingrese la cantidad de números (n): "
	Leer n
	
	Dimension vectorOrigen[n]
	Dimension matriz[2,n]
	
	// Llenar vector con números aleatorios
	Para i <- 1 Hasta n Hacer
		vectorOrigen[i] <- Aleatorio(1,100) // Aleatorios entre 1 y 100
	FinPara
	
	// Mostrar vector original
	Escribir "Vector Origen:"
	Para i <- 1 Hasta n Hacer
		Escribir Sin Saltar vectorOrigen[i], " "
	FinPara
	Escribir ""
	
	// Copiar vector para ordenarlo ascendentemente (Método Shell)
	Para i <- 1 Hasta n Hacer
		matriz[1,i] <- vectorOrigen[i]
		matriz[2,i] <- vectorOrigen[i]
	FinPara
	
	// Método Shell Ascendente
	salto <- trunc(n/2)
	Mientras salto > 0 Hacer
		Para i <- salto+1 Hasta n Hacer
			j <- i - salto
			Mientras j >= 1 Y matriz[1,j] > matriz[1,j+salto] Hacer
				temp <- matriz[1,j]
				matriz[1,j] <- matriz[1,j+salto]
				matriz[1,j+salto] <- temp
				j <- j - salto
			FinMientras
		FinPara
		salto <- trunc(salto/2)
	FinMientras
	
	// Método Shell Descendente
	salto <- trunc(n/2)
	Mientras salto > 0 Hacer
		Para i <- salto+1 Hasta n Hacer
			j <- i - salto
			Mientras j >= 1 Y matriz[2,j] < matriz[2,j+salto] Hacer
				temp <- matriz[2,j]
				matriz[2,j] <- matriz[2,j+salto]
				matriz[2,j+salto] <- temp
				j <- j - salto
			FinMientras
		FinPara
		salto <- trunc(salto/2)
	FinMientras
	
	// Mostrar matriz resultante
	Escribir "Matriz Resultante:"
	Para i <- 1 Hasta 2 Hacer
		Para j <- 1 Hasta n Hacer
			Escribir Sin Saltar matriz[i,j], " "
		FinPara
		Escribir ""
	FinPara
FinAlgoritmo
