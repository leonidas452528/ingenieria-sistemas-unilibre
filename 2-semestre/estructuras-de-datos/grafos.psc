//Algoritmo desarrollado por:
//William Andres Ortiz Estrada.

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

SubProceso busqueda_lineal(n Por Valor, nodos Por Referencia)
	contador <- 1
	Mientras contador <= n Hacer
		Escribir "Ingrese el nombre del nodo #", contador, ": "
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
				Escribir "Ya se ha asignado un nodo con ese nombre, por favor asígnele otro nombre: "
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
	
	Escribir "Nodos ingresados: "
	Para i<-1 Hasta n Hacer
		Escribir nodos[i], Sin Saltar " "
	FinPara
	Escribir " "
	
FinSubProceso

SubProceso dfs(matriz_adyacencia Por Referencia, nodo Por Referencia, visitado Por Referencia, n Por Valor)
	visitado[nodo] <- Verdadero
	Para vecino <- 1 Hasta n Hacer
		Si matriz_adyacencia[nodo, vecino] = 1 Y No visitado[vecino] Entonces
			dfs(matriz_adyacencia, vecino, visitado, n)
		FinSi
	FinPara
FinSubProceso

SubProceso es_conexo(matriz_adyacencia Por Referencia, n Por Valor)
	Dimension visitado[n]
	Para i <- 1 Hasta n Hacer
		visitado[i] <- Falso
	FinPara
	
	nodo <- 1
	dfs(matriz_adyacencia, nodo, visitado, n)
	
	todos_visitados <- Verdadero
	Para i <- 1 Hasta n Hacer
		Si No visitado[i] Entonces
			todos_visitados <- Falso
		FinSi
	FinPara
	
	Si todos_visitados = Verdadero Entonces
		Escribir "El grafo es conexo."
	Sino
		Escribir "El grafo no es conexo."
	FinSi
	Escribir "--------------------------------------------------"
FinSubProceso

SubProceso calcular_orden(matriz_adyacencia Por Referencia, nodos Por Referencia, n Por Valor)
	es_dirigido <- Falso
	Escribir "Calculando el orden del grafo..."
	
	Dimensionar matriz_conexiones[n]
	
	Para i <- 1 Hasta n Hacer
		grado_salida <- 0
		grado_entrada <- 0
		
		k <- 0
		
		Para j <- 1 Hasta n Hacer
			// Verifica si hay conexión desde i a j
			Si matriz_adyacencia[i, j] = 1 Entonces
				k <- k + 1
				matriz_conexiones[k] <- nodos[j]
				grado_salida <- grado_salida + 1
				
				// Detectar si es dirigido
				Si matriz_adyacencia[j, i] = 0 Entonces
					es_dirigido <- Verdadero
				FinSi
			FinSi
			
			// Verifica si hay entrada desde j a i (solo si es dirigido)
			Si es_dirigido Y matriz_adyacencia[j, i] = 1 Entonces
				grado_entrada <- grado_entrada + 1
			FinSi
		FinPara
		
		// Mostrar resultados
		Escribir "El nodo ", nodos[i], " tiene conexiones con: "
		Para m <- 1 Hasta k Hacer
			Escribir matriz_conexiones[m], Sin Saltar " "
		FinPara
		Escribir ""
		
		Escribir "El grado de salida del nodo ", nodos[i], " es: ", grado_salida
		Escribir "El grado de entrada del nodo ", nodos[i], " es: ", grado_entrada
		Si es_dirigido Entonces
			grado_total <- grado_entrada + grado_salida
		Sino
			grado_total <- k
		FinSi
		Escribir "El grado total del nodo ", nodos[i], " es: ", grado_total
		Escribir "--------------------------------------------------"
	FinPara
FinSubProceso

SubProceso caso3(matriz_adyacencia Por Referencia, matriz_ponderada Por Referencia,nodos Por Referencia, n Por Valor)
	Limpiar Pantalla
	Escribir "¿Desea llenar la matriz manualmente (1) o generarla aleatoriamente (2)?"
	Leer seleccion
	
	Si seleccion = 2 Entonces
		// Modo aleatorio
		Para i <- 1 Hasta n Hacer
			Para j <- 1 Hasta n Hacer
				valor <- Aleatorio(0, 1)
				
				Si respuesta = 1 Entonces  // Dirigido
					matriz_adyacencia[i, j] <- valor
					
				Sino  // No dirigido
					Si i <= j Entonces
						matriz_adyacencia[i, j] <- valor
						matriz_adyacencia[j, i] <- valor
					FinSi
				FinSi
			FinPara
		FinPara
		Escribir "Matriz generada aleatoriamente."
		
	Sino
		// Modo manual para que el usuario la llene
		Escribir "Nodos disponibles:"
		Para i <- 1 Hasta n Hacer
			Escribir nodos[i], Sin Saltar " "
		FinPara
		Escribir " "
		
		band <- Verdadero
		Mientras band Hacer
			Escribir "¿Qué tipo de grafo desea generar? (1. Dirigido y no ponderado, 2. No dirigido y no ponderado):"
			Leer respuesta
			
			Si respuesta >= 1 Y respuesta <= 2 Entonces
				band <- Falso
			SiNo
				Escribir "Opción no válida. Por favor, elija 1 o 2."
			FinSi
		FinMientras
		Si respuesta = 1 Entonces
			Escribir " Se esta generando un grafo dirigido. "
		SiNo
			Escribir " Se esta generando un grafo no dirigido. "
		FinSi
		band <- Verdadero
		Mientras band Hacer
			Escribir "Escriba el nombre del nodo de origen (o escriba fin para salir): "
			Leer vincular_nodo
			
			Si vincular_nodo = "fin" Entonces
				band <- Falso
			Sino
				v_encontrado <- 0
				Para i <- 1 Hasta n Hacer
					Si vincular_nodo = nodos[i] Entonces
						v_encontrado <- i
					FinSi
				FinPara
				
				Si v_encontrado = 0 Entonces
					Escribir "El nodo ingresado no existe."
				Sino
					Escribir "Escriba el nombre del nodo destino:"
					Leer nodo_vincular
					e_encontrado <- 0
					
					Para i <- 1 Hasta n Hacer
						Si nodo_vincular = nodos[i] Entonces
							e_encontrado <- i
						FinSi
					FinPara
					
					Si e_encontrado = 0 Entonces
						Escribir "El nodo ingresado no existe."
					Sino
						Si respuesta = 1 Entonces  // grafo dirigido
							Si matriz_adyacencia[v_encontrado, e_encontrado] = 1 Entonces
								Escribir "Ya existe una conexión desde ", nodos[v_encontrado], " hacia ", nodos[e_encontrado]
							Sino
								matriz_adyacencia[v_encontrado, e_encontrado] <- 1
								Escribir "Conexión creada desde ", nodos[v_encontrado], " hacia ", nodos[e_encontrado]
							FinSi
						Sino  // grafo no dirigido
							Si matriz_adyacencia[v_encontrado, e_encontrado] = 1 Y matriz_adyacencia[e_encontrado, v_encontrado] = 1 Entonces
								Escribir "Ya existe una conexión entre ", nodos[v_encontrado], " y ", nodos[e_encontrado]
							Sino
								matriz_adyacencia[v_encontrado, e_encontrado] <- 1
								matriz_adyacencia[e_encontrado, v_encontrado] <- 1
								Escribir "Conexión creada entre ", nodos[v_encontrado], " y ", nodos[e_encontrado]
							FinSi
						FinSi
					FinSi
				FinSi
			FinSi
		FinMientras
	FinSi
	// Análisis del grafo
	Escribir ""
	Escribir "El grado de los grafos es:"
	calcular_orden(matriz_adyacencia, nodos, n)
	es_conexo(matriz_adyacencia, n)
FinSubProceso

SubProceso dijkstra(matriz_ponderada Por Referencia, nodos Por Referencia, n Por Valor)
    Definir i, j, nodo_actual, min_distancia, nueva_distancia, origen, destino Como Entero
    Dimensionar distancias[100], visitados[100], predecesores[100]
    
    // Mostrar nodos disponibles
    Escribir "Nodos disponibles:"
    Para i <- 1 Hasta n Hacer
        Escribir i, ": ", nodos[i]
    FinPara
    
    // Pedir nodo origen
    Repetir
        Escribir "Ingrese el número del nodo de origen:"
        Leer origen
        Si origen < 1 O origen > n Entonces
            Escribir "Nodo origen inválido. Intente nuevamente."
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
	Definir i, j, peso, tipo_grafo, modo Como Entero
	Definir origen, destino Como Cadena
	Definir pos_origen, pos_destino Como Entero
	Definir band Como Logico
	
	// Elegir modo de llenado
	Escribir "¿Desea llenar la matriz manualmente (1) o generarla aleatoriamente (2)?"
	Leer modo
	
	// Elegir tipo de grafo
	band <- Verdadero
	Mientras band Hacer
		Escribir "¿Qué tipo de grafo ponderado desea generar?"
		Escribir "1. Dirigido y ponderado"
		Escribir "2. No dirigido y ponderado"
		Leer tipo_grafo
		
		Si tipo_grafo = 1 o tipo_grafo = 2 Entonces
			band <- Falso
		Sino
			Escribir "Opción inválida. Intente nuevamente."
		FinSi
	FinMientras
	
	// Inicializar matriz en 0
	Para i <- 1 Hasta n Hacer
		Para j <- 1 Hasta n Hacer
			matriz_ponderada[i,j] <- 0
		FinPara
	FinPara
	
	// ---------------- MODO ALEATORIO ----------------
	Si modo = 2 Entonces
		Para i <- 1 Hasta n Hacer
			Para j <- 1 Hasta n Hacer
				Si i <> j Entonces
					// Evita autoconexiones
					si tipo_grafo = 1 Entonces  // dirigido
						peso <- Aleatorio(0, 10)
						Si peso > 0 Entonces
							matriz_ponderada[i,j] <- peso
						FinSi
					Sino  // no dirigido
						Si i < j Entonces
							peso <- Aleatorio(0, 10)
							Si peso > 0 Entonces
								matriz_ponderada[i,j] <- peso
								matriz_ponderada[j,i] <- peso
							FinSi
						FinSi
					FinSi
				FinSi
			FinPara
		FinPara
		Escribir "Matriz generada aleatoriamente."
		
		// ---------------- MODO MANUAL ----------------
	Sino
		Escribir "Nodos disponibles:"
		Para i <- 1 Hasta n Hacer
			Escribir nodos[i], Sin Saltar " "
		FinPara
		Escribir ""
		
		band <- Verdadero
		Mientras band Hacer
			Escribir "Ingrese el nodo de origen (o fin para terminar):"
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
					Escribir "Nodo de origen no válido."
				Sino
					Escribir "Ingrese el nodo de destino:"
					Leer destino
					
					Para j <- 1 Hasta n Hacer
						Si nodos[j] = destino Entonces
							pos_destino <- j
						FinSi
					FinPara
					
					Si pos_destino = 0 Entonces
						Escribir "Nodo de destino no válido."
					Sino
						Si pos_origen = pos_destino Entonces
							Escribir "No se puede crear una conexión consigo mismo."
						Sino
							Si matriz_ponderada[pos_origen, pos_destino] <> 0 Entonces
								Escribir "Ya existe un peso asignado entre esos nodos."
							Sino
								Escribir "Ingrese el peso de la arista entre ", origen, " y ", destino, ":"
								Leer peso
								
								matriz_ponderada[pos_origen, pos_destino] <- peso
								Si tipo_grafo = 2 Entonces
									matriz_ponderada[pos_destino, pos_origen] <- peso
								FinSi
								Escribir "Conexión creada con peso ", peso
							FinSi
						FinSi
					FinSi
				FinSi
			FinSi
		FinMientras
	FinSi
	
	// Mostrar la matriz
	Escribir "Matriz ponderada resultante:"
	Para i <- 1 Hasta n Hacer
		Para j <- 1 Hasta n Hacer
			Escribir matriz_ponderada[i,j], Sin Saltar " "
		FinPara
		Escribir ""
	FinPara
FinSubProceso


Algoritmo principal
	
	Escribir "Bienvenido al programa de grafos."
    Escribir "--------------------------------------------------"
    Escribir "Este programa permite crear grafos dirigidos y no dirigidos, ponderados y no ponderados."
    Escribir "--------------------------------------------------"
    Escribir "Nota: Se recomienda un máximo de 10 nodos para evitar problemas de rendimiento."
    Escribir "--------------------------------------------------"
	
	//Declaracion de variables
	// vector: nodos[], encargado de almacenar los nodos ingresados por el usuario
	//matriz_adyacencia: matriz nxn que almacena las conexiones entre nodos.
	//matriz_ponderada: matriz nxn que almacena el peso que hay en la conexion entre x nodos.
	//n: cantidad de nodos a ingresar
	//band: funciona como un break del bucle mientras.
	Definir matriz_adyacencia, matriz_ponderada,n Como Entero
	n <- 0

	Escribir "Ingrese la cantidad de nodos: "
	Leer n
	
	Dimensionar matriz_adyacencia[n,n], matriz_ponderada[n,n],nodos[n]
	
	band_n <- Verdadero //controlar el ciclo 
	Mientras band_n Hacer
		Si n <= 0 Entonces
			Escribir "La cantidad de nodos debe ser mayor que cero."
			Leer n 
		SiNo
			Si n > 10 Entonces
				Escribir "El número de nodos es demasiado grande. Se recomienda un máximo de 10 nodos."
				Leer n 
			FinSi
		FinSi
		Si n > 0 y n < 11 Entonces
			caso2(n,nodos, matriz_adyacencia, matriz_ponderada)
			band_n <- Falso
		FinSi
	FinMientras

	band <- Verdadero
	Mientras band Hacer // para saber cuantos pacientes se han registrado en cada cola.
		Escribir 'Seleccione una opcion.'
		Escribir ' '
		Escribir ' '
		Escribir '1.Imprimir la matriz de adyacencia y ponderada.'
		Escribir ' '
		Escribir '2.Ingresar nodos.'
		Escribir ' '
		Escribir '3.Asignar Grafo (dirigido/ no dirigido) no ponderados.'
		Escribir ' '
		Escribir '4.Asignar Grafo (dirigido/ no dirigido) ponderados.'
		Escribir ' '
		Escribir '5.Método de Dijkstra.'
		Escribir ' '
		Escribir '6. Salir.'
		Escribir 'Digite una opcion: '
		Leer opc
		
		Según opc Hacer
		1:
			Limpiar Pantalla
			Si n = 0 Entonces
				Escribir 'No hay nodos ingresados. Por favor, ingrese nodos primero.'
			SiNo
				Escribir 'La matriz de adyacencia es: '
				Para i<-1 Hasta n Hacer
					Para j<-1 Hasta n Hacer
						Escribir matriz_adyacencia[i,j], Sin Saltar " "
					FinPara
					Escribir " " 
				FinPara
				
				Escribir 'La matriz ponderada es: '
				Para i<-1 Hasta n Hacer
					Para j<-1 Hasta n Hacer
						Escribir matriz_ponderada[i,j], Sin Saltar " "
					FinPara
					Escribir " " 
				FinPara
				
			FinSi
			Escribir  "------------------------------------------------"
			
		2:
		
			Si n > 0 Entonces
				Escribir "Ya hay nodos ingresados. Si desea ingresar nuevos nodos se sobrescribiran los existentes."
				Escribir "¿Desea continuar? (1.Si / 2. No): "
				Leer respuesta
				band <- Verdadero
				Mientras band
					Si respuesta > 0 y respuesta < 3 Entonces
						Si respuesta = 1 Entonces
							//funcion para limpiar los datos de las matrices
							limpiar_datos(n,nodos,matriz_adyacencia,matriz_ponderada,a)
							n <- 0 // Reinicia el contador de nodos
							Escribir "Se han limpiado los datos de los nodos, matrices y aristas."
						SiNo
							Escribir "No se han realizado cambios en los nodos existentes."
							band <- Falso
							Limpiar Pantalla
						FinSi
						
					Sino
						Escribir "Digite un valor dentro del rango."
						Leer respuesta
					FinSi
				FinMientras
			SiNo
				Escribir "No hay nodos ingresados. Puede proceder a ingresar nuevos nodos."
			FinSi
			
		3:	
			caso3(matriz_adyacencia,matriz_ponderada,nodos,n)
			
		4:
			caso4(matriz_ponderada,nodos,n)
			
		5:
			dijkstra(matriz_ponderada,nodos,n)
			
		6:
			Escribir 'Saliendo del programa'
			band <- Falso
		FinSegún
	FinMientras
FinAlgoritmo
