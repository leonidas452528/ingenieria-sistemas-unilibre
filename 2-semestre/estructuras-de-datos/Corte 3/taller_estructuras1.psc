//Algoritmo desarrollado por:
//William Andres Ortiz Estrada.

//subproceso del caso1 cuando se quiere limpiar los espacios de las matrices y nodos para asignar nuevos nodos y conexiones
SubProceso limpiar_datos(n Por Valor,nodos Por Referencia,matriz_adyacencia Por Referencia, matriz_ponderada Por Referencia, aristas Por Referencia)
	Si n > 0 Entonces
		Para i<- 1 Hasta n Hacer
			Para j<- 1 Hasta n Hacer
				matriz_adyacencia[i,j] <- 0
				matriz_ponderada[i,j] <- 0
			FinPara
		FinPara
	Sino 
		Escribir "Aun no se han ingresado datos."
	FinSi
	
FinSubProceso

//funcion para validar si un nodo ya esta dentro de la matriz "nodos"
SubProceso busqueda_lineal(n Por Valor, nodos Por Referencia)
	contador <- 1
	Mientras contador <= n Hacer
		Escribir "Ingrese el nombre de la estacion #", contador, ": "
		Leer objetivo
		
		repetido <- Verdadero
		
		Mientras repetido = Verdadero Hacer
			repetido <- Falso
			Para k <- 1 Hasta contador  Hacer
				Si objetivo = nodos[k] Entonces
					repetido <- Verdadero
				FinSi
			FinPara
			
			Si repetido = Verdadero Entonces
				Escribir "Ya se ha asignado una estacion con ese nombre, por favor asígnele otro nombre: "
				Leer objetivo
			FinSi
		FinMientras
		
		nodos[contador] <- objetivo
		contador <- contador + 1
	FinMientras
FinSubProceso

//Funcion para llenar los espacios de las matrices
SubProceso llenar_matrices(matriz_ponderada Por Referencia,matriz_adyacencia Por Referencia,nodos Por Referencia,n Por Valor)
	
	Para i<-1 Hasta n Hacer
		Para j<-1 Hasta n Hacer
			matriz_ponderada[i,j] <- 0
			matriz_adyacencia[i,j] <- 0
		FinPara
	FinPara
	
	Para i <- 1 Hasta n Hacer
		nodos[i] <- ""
	FinPara
FinSubProceso

SubProceso caso2(n Por Valor,nodos Por Referencia,matriz_adyacencia Por Referencia, matriz_ponderada Por Referencia)
	Limpiar Pantalla
	Si n > 0 Entonces
		llenar_matrices(matriz_ponderada,matriz_adyacencia,nodos,n)
		busqueda_lineal(n, nodos)
	FinSi
	
	Escribir "Estaciones ingresados: "
	Para i<-1 Hasta n Hacer
		Escribir nodos[i], Sin Saltar " "
	FinPara
	Escribir " "
	
FinSubProceso

SubProceso calcular_orden(matriz_ponderada Por Referencia, nodos Por Referencia, n Por Valor)
    Escribir "Mostrando conexiones con sus pesos:"
	
    Para i <- 1 Hasta n Hacer
        Escribir "Nodo ", nodos[i], " se conecta con:"
        Para j <- 1 Hasta n Hacer
            Si matriz_ponderada[i, j] > 0 Entonces
                Escribir "- ", nodos[j], " con peso ", matriz_ponderada[i, j]
            FinSi
        FinPara
        Escribir "------------------------------------"
    FinPara
FinSubProceso

SubProceso dijkstra(matriz_ponderada Por Referencia, nodos Por Referencia, n Por Valor)
    Definir i, j, nodo_actual, min_distancia, nueva_distancia, origen, destino Como Entero
    Dimensionar distancias[100], visitados[100], predecesores[100]
    
    // Mostrar nodos disponibles
    Escribir "Estaciones disponibles:"
    Para i <- 1 Hasta n Hacer
        Escribir i, ": ", nodos[i]
    FinPara
    
    // Pedir nodo origen
    Repetir
        Escribir "Ingrese el número de la estacion de origen:"
        Leer origen
        Si origen < 1 O origen > n Entonces
            Escribir "Estacion origen inválido. Intente nuevamente."
        FinSi
    Hasta Que origen >= 1 Y origen <= n
    
    // Pedir nodo destino
    Repetir
        Escribir "Ingrese el número del nodo destino:"
        Leer destino
        Si destino < 1 O destino > n Entonces
            Escribir "Nodo destino inválido. Intente nuevamente."
        FinSi
    Hasta Que destino >= 1 Y destino <= n
    
    Para i <- 1 Hasta n Hacer
        distancias[i] <- 999999  // infinito simulado
        visitados[i] <- Falso
        predecesores[i] <- 0
    FinPara
    
    distancias[origen] <- 0
    
    i <- 1
    terminar <- Falso
    
    Mientras i <= n Y No terminar Hacer
        min_distancia <- 999999
        nodo_actual <- -1
        
        // Encontrar nodo no visitado con menor distancia
        Para j <- 1 Hasta n Hacer
            Si No visitados[j] Y distancias[j] < min_distancia Entonces
                min_distancia <- distancias[j]
                nodo_actual <- j
            FinSi
        FinPara
        
        Si nodo_actual = -1 Entonces
            terminar <- Verdadero
        FinSi
        
        Si No terminar Entonces
            visitados[nodo_actual] <- Verdadero
            
            // Actualizar distancias y predecesores
            Para j <- 1 Hasta n Hacer
                Si matriz_ponderada[nodo_actual, j] > 0 Entonces
                    nueva_distancia <- distancias[nodo_actual] + matriz_ponderada[nodo_actual, j]
                    Si nueva_distancia < distancias[j] Entonces
                        distancias[j] <- nueva_distancia
                        predecesores[j] <- nodo_actual
                    FinSi
                FinSi
            FinPara
        FinSi
        
        i <- i + 1
    FinMientras
    
    // Mostrar resultado
    Si distancias[destino] = 999999 Entonces
        Escribir "El nodo destino ", nodos[destino], " es inalcanzable desde ", nodos[origen]
    Sino
        Escribir "La distancia mínima desde ", nodos[origen], " hasta ", nodos[destino], " es: ", distancias[destino]
        // Reconstruir ruta desde destino a origen
        Dimension ruta[100]
        contador <- 0
        actual <- destino
        Mientras actual <> 0 Hacer
            contador <- contador + 1
            ruta[contador] <- actual
            actual <- predecesores[actual]
        FinMientras
        
        Escribir "Ruta mínima:"
        Para i <- contador Hasta 1 Con Paso -1 Hacer
            Escribir nodos[ruta[i]], Sin Saltar " "
            Si i > 1 Entonces
                Escribir " -> ", Sin Saltar " "
            FinSi
        FinPara
        Escribir " "  // salto de línea
    FinSi
FinSubProceso

SubProceso caso4(matriz_ponderada Por Referencia, nodos Por Referencia, n Por Valor)
	Definir i, j, peso Como Entero
	Definir origen, destino Como Cadena
	Definir pos_origen, pos_destino Como Entero
	Definir band Como Logico
	
	// Inicializar matriz en 0
	Para i <- 1 Hasta n Hacer
		Para j <- 1 Hasta n Hacer
			matriz_ponderada[i,j] <- 0
		FinPara
	FinPara
	
	Si n > 0 Entonces
		Escribir "Estaciones disponibles:"
		Para i <- 1 Hasta n Hacer
			Escribir nodos[i], Sin Saltar " "
		FinPara
		Escribir ""
		
		band <- Verdadero
		Mientras band Hacer
			Escribir "Ingrese la estacion de origen (o fin para terminar):"
			Leer origen
			
			Si origen = "fin" Entonces
				band <- Falso
			Sino
				pos_origen <- 0
				pos_destino <- 0
				
				Para i <- 1 Hasta n Hacer
					Si nodos[i] = origen Entonces
						pos_origen <- i
					FinSi
				FinPara
				
				Si pos_origen = 0 Entonces
					Escribir "Estacion de origen no válido."
				Sino
					Escribir "Ingrese la estacion de destino:"
					Leer destino
					
					Para j <- 1 Hasta n Hacer
						Si nodos[j] = destino Entonces
							pos_destino <- j
						FinSi
					FinPara
					
					Si pos_destino = 0 Entonces
						Escribir "Estacion de destino no válido."
					Sino
						Si pos_origen = pos_destino Entonces
							Escribir "No se puede crear una conexión consigo mismo."
						Sino
							Si matriz_ponderada[pos_origen, pos_destino] <> 0 Entonces
								Escribir "Ya existe una distancia asignada entre las dos estaciones."
							Sino
								Escribir "Ingrese la distancia entre la estacion ", origen, " y ", destino, ":"
								Leer peso
				
								matriz_ponderada[pos_origen, pos_destino] <- peso
								matriz_ponderada[pos_destino, pos_origen] <- peso
								
								Escribir "Distancia asignada correctamente.", peso
							FinSi
						FinSi
					FinSi
				FinSi
			FinSi
		FinMientras
	FinSi
FinSubProceso

Algoritmo taller_punto1
	
	Escribir "Bienvenido al taller punto 1 de estructuras de datos."
	Escribir "Presentado por: Jhoan Alexis Espinoza y William Ortiz."
    Escribir "--------------------------------------------------" 
	//Declaracion de variables
	// vector: nodos[], encargado de almacenar los nodos ingresados por el usuario
	//matriz_adyacencia: matriz nxn que almacena las conexiones entre nodos.
	//matriz_ponderada: matriz nxn que almacena el peso que hay en la conexion entre x nodos.
	//n: cantidad de nodos a ingresar
	//band: funciona como un break del bucle mientras.
	Definir matriz_adyacencia, matriz_ponderada Como Entero
	
	Dimensionar matriz_adyacencia[50,50], matriz_ponderada[50,50],nodos[50]
	//dado que en pseint no se pseint no se puede redimensionar las matrices se va a usar un espacio de 50 para fines de que el Algoritmo pueda funcionar de manera efectiva.
	//la variable n va ser el limitador para los espacios que vaya a usar el usuario.
	
	n <- 0 //la variable n va ser el limitador para los espacios que vaya a usar el usuario.
	band <- Verdadero
	Mientras band Hacer // para saber cuantos pacientes se han registrado en cada cola.
		Escribir 'Seleccione una opcion.'
		Escribir ' '
		Escribir ' '
		Escribir '1.Captura de estaciones.'
		Escribir ' '
		Escribir '2.Captura de conexiones y distancias. '
		Escribir ' '
		Escribir '3.Matriz de adyacencias. '
		Escribir ' '
		Escribir '4.Conexion por lista de conexiones. '
		Escribir ' '
		Escribir '5.Recorrido por Estaciones y Ruta Mínima.'
		Escribir ' '
		Escribir '6. Salir.'
		Escribir 'Digite una opcion: '
		Leer opc
		Según opc Hacer
		1:
			Si n > 0 Entonces
				Escribir "Ya hay estaciones ingresadas. Si desea ingresar nuevas estaciones se sobrescribiran los existentes."
				Escribir "¿Desea continuar? (1.Si / 2. No): "
				Leer respuesta
				band <- Verdadero
				Mientras band
					Si respuesta > 0 y respuesta < 3 Entonces
						Si respuesta = 1 Entonces
							//funcion para limpiar los datos de las matrices
							limpiar_datos(n,nodos,matriz_adyacencia,matriz_ponderada,a)
							n <- 0 // Reinicia el contador de nodos
							Escribir "Se han limpiado los datos."
						SiNo
							Escribir "No se han realizado cambios."
							band <- Falso
							Limpiar Pantalla
						FinSi
						
					Sino
						Escribir "Digite un valor dentro del rango."
						Leer respuesta
					FinSi
				FinMientras
			SiNo
				Escribir "No hay estaciones ingresadas. Puede proceder."
				Escribir "Ingrese la cantidad de estaciones a registrar: "
				Leer n
				band_n <- Verdadero //controlar el ciclo 
				Mientras band_n Hacer
					Si n <= 0 Entonces
						Escribir "La cantidad debe ser mayor que cero."
						Leer n 
					SiNo
						caso2(n,nodos, matriz_adyacencia, matriz_ponderada)
						band_n <- Falso
					FinSi
				FinMientras
			FinSi
			
		2:
			caso4(matriz_ponderada,nodos,n)
			
		3:	
			Escribir "Matriz de conexiones de estaciones: "
			Para i<-1 Hasta n Hacer
				Para j<-1 Hasta n Hacer
					Escribir matriz_ponderada[i,j], Sin Saltar " "
				FinPara
				Escribir " " 
			FinPara
			
		4:
			Escribir "Grafo conexiones"
			// Análisis del grafo
			Escribir ""
			Escribir "El grado de los grafos es:"
			calcular_orden(matriz_ponderada, nodos, n)
			
		5:
			dijkstra(matriz_ponderada,nodos,n)
		6:
			Escribir 'Saliendo del programa'
			band <- Falso
		FinSegún
	FinMientras
FinAlgoritmo