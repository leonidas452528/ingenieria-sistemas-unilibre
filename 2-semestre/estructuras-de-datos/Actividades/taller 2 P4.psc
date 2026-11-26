Algoritmo Problema4
	Definir cartas, orden, cartaTemp Como Cadena
	Definir i, j Como Entero
	
	Dimension cartas[13]
	Dimension orden[13]
	
	// Definir las cartas
	cartas[1] <- "A"
	cartas[2] <- "2"
	cartas[3] <- "3"
	cartas[4] <- "4"
	cartas[5] <- "5"
	cartas[6] <- "6"
	cartas[7] <- "7"
	cartas[8] <- "8"
	cartas[9] <- "9"
	cartas[10] <- "10"
	cartas[11] <- "J"
	cartas[12] <- "Q"
	cartas[13] <- "K"
	
	// Desordenarlas aleatoriamente
	Para i <- 1 Hasta 13 Hacer
		Repetir
			j <- Aleatorio(1,13)
		Hasta Que orden[j] = ""
		orden[j] <- cartas[i]
	FinPara
	
	// Mostrar cartas desordenadas
	Escribir "Cartas en desorden:"
	Para i <- 1 Hasta 13 Hacer
		Escribir Sin Saltar orden[i], " "
	FinPara
	Escribir ""
	
	// Ordenar por inserción directa
	Para i <- 2 Hasta 13 Hacer
		cartaTemp <- orden[i]
		j <- i - 1
		Mientras j >= 1 Y CompararCartas(orden[j], cartaTemp) > 0 Hacer
			orden[j+1] <- orden[j]
			j <- j - 1
		FinMientras
		orden[j+1] <- cartaTemp
	FinPara
	
	// Mostrar cartas ordenadas
	Escribir ""
	Escribir "Cartas ordenadas:"
	Para i <- 1 Hasta 13 Hacer
		Escribir Sin Saltar orden[i], " "
	FinPara
FinAlgoritmo

// Función para comparar las cartas
Funcion resultado <- CompararCartas(carta1, carta2)
	Definir ordenCartas Como Cadena
	Definir pos1, pos2, i Como Entero
	Dimension ordenCartas[13]
	
	// Definir orden correcto
	ordenCartas[1] <- "A"
	ordenCartas[2] <- "2"
	ordenCartas[3] <- "3"
	ordenCartas[4] <- "4"
	ordenCartas[5] <- "5"
	ordenCartas[6] <- "6"
	ordenCartas[7] <- "7"
	ordenCartas[8] <- "8"
	ordenCartas[9] <- "9"
	ordenCartas[10] <- "10"
	ordenCartas[11] <- "J"
	ordenCartas[12] <- "Q"
	ordenCartas[13] <- "K"
	
	// Buscar posiciones
	Para i <- 1 Hasta 13 Hacer
		Si carta1 = ordenCartas[i] Entonces
			pos1 <- i
		FinSi
		Si carta2 = ordenCartas[i] Entonces
			pos2 <- i
		FinSi
	FinPara
	
	// Comparar posiciones
	resultado <- pos1 - pos2
FinFuncion
