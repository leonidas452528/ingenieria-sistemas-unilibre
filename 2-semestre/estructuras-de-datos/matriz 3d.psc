Algoritmo CuboDeRubikEstatico
    
    // Definición de las 6 matrices 3x3, una para cada cara
    Dimension CaraSuperior[3,3], CaraInferior[3,3]
    Dimension CaraFrontal[3,3], CaraTrasera[3,3]
    Dimension CaraDerecha[3,3], CaraIzquierda[3,3]
    Definir i, j Como Entero
    
    // --- 1. Inicialización de las Caras ---
    
    // Cara Superior (Blanco)
    Para i <- 1 Hasta 3 Hacer
        Para j <- 1 Hasta 3 Hacer
            CaraSuperior[i,j] <- "Blanco"
        FinPara
    FinPara
    
    // Cara Inferior (Amarillo)
    Para i <- 1 Hasta 3 Hacer
        Para j <- 1 Hasta 3 Hacer
            CaraInferior[i,j] <- "Amarillo"
        FinPara
    FinPara
	
    // Cara Frontal (Rojo)
    Para i <- 1 Hasta 3 Hacer
        Para j <- 1 Hasta 3 Hacer
            CaraFrontal[i,j] <- "Rojo"
        FinPara
    FinPara
	
    // Cara Trasera (Naranja)
    Para i <- 1 Hasta 3 Hacer
        Para j <- 1 Hasta 3 Hacer
            CaraTrasera[i,j] <- "Naranja"
        FinPara
    FinPara
	
    // Cara Derecha (Verde)
    Para i <- 1 Hasta 3 Hacer
        Para j <- 1 Hasta 3 Hacer
            CaraDerecha[i,j] <- "Verde"
        FinPara
    FinPara
	
    // Cara Izquierda (Azul)
    Para i <- 1 Hasta 3 Hacer
        Para j <- 1 Hasta 3 Hacer
            CaraIzquierda[i,j] <- "Azul"
        FinPara
    FinPara
    
    // --- 2. Mostrar cada Cara por separado ---
    MostrarCara(CaraSuperior, "Superior (Blanco)")
    MostrarCara(CaraInferior, "Inferior (Amarillo)")
    MostrarCara(CaraFrontal, "Frontal (Rojo)")
    MostrarCara(CaraTrasera, "Trasera (Naranja)")
    MostrarCara(CaraDerecha, "Derecha (Verde)")
    MostrarCara(CaraIzquierda, "Izquierda (Azul)")
FinAlgoritmo



SubProceso MostrarCara(Cara Por Referencia, nombre Por Valor)
	Definir i, j Como Entero
	Escribir "--- Cara ", nombre, " ---"
	Para i <- 1 Hasta 3 Hacer
		Para j <- 1 Hasta 3 Hacer
			Escribir Sin Saltar Subcadena(Cara[i,j], 1, 1), " "
		FinPara
		Escribir ""
	FinPara
	Escribir ""
FinSubProceso