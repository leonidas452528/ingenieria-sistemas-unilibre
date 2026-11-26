// Función para mostrar la matriz con encabezados
Algoritmo  Principal
	// *** Programa Principal ***
	Dimension matrizPasajeros[4, 6]
	Dimension aerolineas[4], ciudades[6]
	Definir nFilas, nColumnas, i, j Como Entero
	
	nFilas <- 4
	nColumnas <- 6
	
	// Inicializar los nombres de las aerolíneas y las ciudades
	aerolineas[1] <- "Avianca"
	aerolineas[2] <- "Latam"
	aerolineas[3] <- "Satena"
	aerolineas[4] <- "Wingo"
	
	ciudades[1] <- "Bogotá"
	ciudades[2] <- "Cali"
	ciudades[3] <- "Medellín"
	ciudades[4] <- "Pereira"
	ciudades[5] <- "Armenia"
	ciudades[6] <- "Santa Marta"
	
	// Llenar la matriz con la cantidad aleatoria de pasajeros
	Para i <- 1 Hasta 4 Hacer
		Para j <- 1 Hasta 6 Hacer
			matrizPasajeros[i, j] <- Aleatorio(100, 500) // Aleatorio entre 100 y 500 pasajeros
		Fin Para
	Fin Para
	
	// Mostrar la matriz original
	Escribir "Matriz Original de Pasajeros:"
	MostrarMatriz(matrizPasajeros, aerolineas, ciudades, nFilas, nColumnas)
	
	// Ordenar la matriz por número de pasajeros (descendente)
	BurbujaOptimizada(matrizPasajeros, aerolineas, nFilas, nColumnas)
	
	// Mostrar el listado ordenado
	Escribir ""
	Escribir "Listado Ordenado por Total de Pasajeros (Descendente):"
	MostrarMatriz(matrizPasajeros, aerolineas, ciudades, nFilas, nColumnas)
	
FinAlgoritmo



// ==============================================================================
// FUNCIÓN AUXILIAR: Genera una cadena de espacios para mejorar la alineación.
// ==============================================================================
Funcion resultado <- Espacios(cantidad)
    Definir i Como Entero
    Definir cadena Como Cadena
    cadena <- ""
    Para i <- 1 Hasta cantidad Hacer
        cadena <- cadena + " "
    Fin Para
    resultado <- cadena
Fin Funcion


// ==============================================================================
// FUNCIÓN PRINCIPAL: Muestra la matriz con encabezados alineados y calcula el total.
// ==============================================================================
Funcion MostrarMatriz(matriz, aerolineas, ciudades, nFilas, nColumnas)
	Definir i, j, totalFila Como Entero
    
    // Configuración de espaciado:
    // 18 es el espacio fijo para la columna "Aerolínea"
    // 10 es el espacio fijo para las columnas de ciudades/datos
    Definir ESPACIO_AEROLINEA Como Entero
    Definir ESPACIO_DATO Como Entero
    ESPACIO_AEROLINEA <- 18
    ESPACIO_DATO <- 10
	
    Escribir "----------------------------------------------------------------------------------------------------"
    
	// 1. IMPRIMIR ENCABEZADOS ALINEADOS
	Escribir Sin Saltar "Aerolínea", Espacios(ESPACIO_AEROLINEA - Longitud("Aerolínea"))
    
	Para j <- 1 Hasta nColumnas Hacer
        // Asegura que cada nombre de ciudad tenga un espacio total de ESPACIO_DATO
		Escribir Sin Saltar ciudades[j], Espacios(ESPACIO_DATO - Longitud(ciudades[j])) 
	Fin Para
	Escribir "TOTAL" // Título de la columna de totales
    Escribir "----------------------------------------------------------------------------------------------------"
    
	// 2. IMPRIMIR DATOS, CALCULAR Y MOSTRAR TOTALES DE CADA FILA
	Para i <- 1 Hasta nFilas Hacer
        totalFila <- 0 // Inicializa el total para la fila actual
        
		Escribir Sin Saltar aerolineas[i] // Muestra el nombre de la aerolínea
        
        // Simula el espacio fijo para alinear los datos después del nombre de la aerolínea
        Escribir Sin Saltar Espacios(ESPACIO_AEROLINEA - Longitud(aerolineas[i]))
		
		Para j <- 1 Hasta nColumnas Hacer
            totalFila <- totalFila + matriz[i, j] // Acumula el total
            
            // Convierte el número a texto para calcular su longitud y alinear
            Escribir Sin Saltar matriz[i, j], Espacios(ESPACIO_DATO - Longitud(ConvertirATexto(matriz[i, j])))
		Fin Para
        
        // Muestra el Total de la fila
		Escribir totalFila
	Fin Para
    Escribir "----------------------------------------------------------------------------------------------------"
Fin Funcion
	
    // Función para ordenar la matriz por burbuja optimizada
Funcion BurbujaOptimizada(matriz, aerolineas, nFilas, nColumnas)
	Definir i, j, k, tempPasajeros Como Entero
	Definir tempAerolinea Como Cadena
	Definir intercambio Como Logico
	Dimension totalFila[nFilas]
        
	// Calcular el total de pasajeros por fila
	Para i <- 1 Hasta nFilas Hacer
		totalFila[i] <- 0
		Para k <- 1 Hasta nColumnas Hacer
			totalFila[i] <- totalFila[i] + matriz[i, k]
		Fin Para
	Fin Para
        
    Para i <- 1 Hasta nFilas - 1 Hacer
        intercambio <- Falso
        Para j <- 1 Hasta nFilas - i Hacer
			Si totalFila[j] < totalFila[j + 1] Entonces
				// Intercambiar la fila completa de la matriz
				Para k <- 1 Hasta nColumnas Hacer
                    tempPasajeros <- matriz[j, k]
					matriz[j, k] <- matriz[j + 1, k]
					matriz[j + 1, k] <- tempPasajeros
				Fin Para
                    // Intercambiar también el nombre de la aerolínea
                    tempAerolinea <- aerolineas[j]
                    aerolineas[j] <- aerolineas[j + 1]
                    aerolineas[j + 1] <- tempAerolinea
                    
                    // Intercambiar el total de la fila
                    tempPasajeros <- totalFila[j]
                    totalFila[j] <- totalFila[j + 1]
                    totalFila[j + 1] <- tempPasajeros
                    
                    intercambio <- Verdadero
			Fin Si
            Fin Para
            Si No intercambio Entonces
               //aqui simulamos un break
			Fin Si
		Fin Para
		Fin Funcion
		
