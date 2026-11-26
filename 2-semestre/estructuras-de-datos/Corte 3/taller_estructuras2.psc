Proceso Grafo_Proyectos
	
    Dimension actividades[20]
    Dimension matriz[20,20]
    Definir n, opcion Como Entero
    n <- 1
	
    Repetir
        Escribir ""
        Escribir "--- MENÚ GRAFO PROYECTOS ---"
        Escribir "1. Captura de Actividades"
        Escribir "2. Captura de Duración y Relaciones"
        Escribir "3. Mostrar Matriz de Relaciones"
        Escribir "4. Mostrar Conexiones"
        Escribir "5. Notación y Cardinalidad"
		Escribir "6. Recorrido por actividades y ruta minima"
        Escribir "7. Salir"
        Leer opcion
		
        Segun opcion Hacer
            1:
                Capturar_Actividades(actividades, n, matriz)
            2:
                Capturar_Duraciones(actividades, n, matriz)
            3:
                Mostrar_Matriz(actividades, n, matriz)
            4:
                Mostrar_Conexiones(actividades, n, matriz)
            5:
                Mostrar_Notacion_Cardinalidad(actividades, n, matriz)
			6:
				dijkstra(matriz, actividades, n)
        FinSegun
    Hasta Que opcion = 7
	
FinProceso

SubProceso Capturar_Actividades(actividades Por Referencia, n Por Referencia, matriz Por Referencia)
    Definir num Como Entero
    Definir Existe Como Logico
    Definir i Como Entero
    
    Escribir "Ingrese número positivo de la actividad. Ingrese 0 para terminar."
    Repetir
        Escribir "Número: "
        Leer num
        
        Si num > 0 Entonces
            Existe <- Falso
            i <- 1
            Mientras i <= n y Existe = Falso Hacer
                Si actividades[i] = num Entonces
                    Existe <- Verdadero
                FinSi
                i <- i + 1
            FinMientras
            
            Si No Existe Entonces
                actividades[n + 1] <- num
                n <- n + 1
                Escribir "Actividad ", num, " agregada."
            Sino
                Escribir "La actividad ", num, " ya fue registrada."
            FinSi
            
        Sino
            Si num < 0 Entonces
                Escribir "Número inválido. Ingrese solo números positivos."
            FinSi
        FinSi
        
    Hasta Que num = 0
FinSubProceso


Funcion indice <- Buscar_Indice(actividades Por Referencia, n Por Valor , letra Por Valor)
    Definir i Como Entero
    indice <- -1
    Para i <- 1 Hasta n-1
        Si actividades[i] = letra Entonces
            indice <- i
        FinSi
    FinPara
FinFuncion

SubProceso Capturar_Duraciones(actividades Por Referencia, n Por Referencia,matriz Por Referencia)
    Definir origen, destino Como Caracter
    Definir i, j, duracion Como Entero
    Definir terminar Como Logico
	
    terminar <- Falso
	
    Escribir "Ingrese relaciones (origen, destino, duración)."
    Escribir "Escriba FIN como actividad origen para terminar."
    Escribir "Nota: No se permiten relaciones hacia actividades iniciales como A."
	
    Repetir
        Escribir "Actividad origen: "; Leer origen
        origen <- Mayusculas(origen)
		
        Si origen = "FIN" Entonces
            terminar <- Verdadero
        Sino
            Escribir "Actividad destino: "; Leer destino
            destino <- Mayusculas(destino)
			
            Si destino = "A" Entonces
                Escribir "No se permite establecer relaciones hacia actividades iniciales como A."
            Sino
                Escribir "Duración: "; Leer duracion
				
                i <- Buscar_Indice(actividades, n, origen)
                j <- Buscar_Indice(actividades, n, destino)
				
                Si i <> -1 Y j <> -1 Y origen <> destino Entonces
                    Si matriz[i,j] = 0 Entonces
                        matriz[i,j] <- duracion
                        Escribir "Relación registrada correctamente."
                    Sino
                        Escribir "La relación ya existe."
                    FinSi
                Sino
                    Escribir "Actividades inválidas o relación no permitida."
                FinSi
            FinSi
        FinSi
    Hasta Que terminar = Verdadero
FinSubProceso

SubProceso Mostrar_Matriz(actividades Por Referencia, n Por Valor, matriz Por Referencia)
    Definir i, j Como Entero
	
    Escribir ""
    Escribir "    ", Sin Saltar " "
    Para j <- 1 Hasta n
        Escribir Sin Saltar actividades[j], "   "
    FinPara
    Escribir ""
	
    Para i <- 1 Hasta n-1
        Escribir Sin Saltar actividades[i], "    "
        Para j <- 1 Hasta n-1
            Si matriz[i,j] < 10 Entonces
                Escribir Sin Saltar matriz[i,j], "   "
            Sino
                Escribir Sin Saltar matriz[i,j], "  "
            FinSi
        FinPara
        Escribir ""
    FinPara
FinSubProceso

SubProceso Mostrar_Conexiones(actividades Por Referencia, n Por Valor, matriz Por Referencia)
    Definir i, j Como Entero
    Para i <- 1 Hasta n-1
        Escribir actividades[i], " se conecta con: "
        Para j <- 1 Hasta n-1
            Si matriz[i,j] > 0 Entonces
                Escribir "  -> ", actividades[j], " (", matriz[i,j], ")"
            FinSi
        FinPara
    FinPara
FinSubProceso

SubProceso Mostrar_Notacion_Cardinalidad(actividades Por Referencia, n Por Valor, matriz Por Referencia)
    Definir i, j, entrada, salida Como Entero
	
    // Mostrar orden de cada actividad
    Para i <- 1 Hasta n-1
        entrada <- 0
        salida <- 0
        Para j <- 1 Hasta n-1
            Si matriz[j,i] > 0 Entonces
                entrada <- entrada + 1
            FinSi
            Si matriz[i,j] > 0 Entonces
                salida <- salida + 1
            FinSi
        FinPara
        Escribir "Actividad ", actividades[i], ": Orden = ", entrada + salida
    FinPara
	
    // Mostrar notación del grafo: nodos
    Escribir "*** Notación del Grafo G = (N, A) ***"
    Escribir "Nodos Grafo = {";
    Para i <- 1 Hasta n-1
        Escribir Sin Saltar actividades[i]
        Si i < n Entonces
            Escribir Sin Saltar ", "
        FinSi
    FinPara
    Escribir " }"
	
    // Mostrar notación del grafo: aristas con pesos
    Escribir "Aristas Grafo = {";
    Para i <- 1 Hasta n-1
        Para j <- 1 Hasta n-1
            Si matriz[i,j] > 0 Entonces
                Escribir Sin Saltar "(", actividades[i], "->", actividades[j], ": ", matriz[i,j], ")"
                // Agregar separador si no es la última arista
                // (opcional: puedes revisar si hay más aristas adelante para evitar la coma final)
                Escribir Sin Saltar "; "
            FinSi
        FinPara
    FinPara
    Escribir "}"
FinSubProceso

SubProceso dijkstra(matriz Por Referencia, actividades Por Referencia, n Por Valor)
    Definir i, j, nodo_actual, min_distancia, nueva_distancia, origen, destino Como Entero
    Dimensionar distancias[100], visitados[100], predecesores[100]
    
    // Mostrar nodos disponibles
    Escribir "Estaciones disponibles:"
    Para i <- 1 Hasta n-1 Hacer
        Escribir i, ": ", actividades[i]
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
                Si matriz[nodo_actual, j] > 0 Entonces
                    nueva_distancia <- distancias[nodo_actual] + matriz[nodo_actual, j]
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
        Escribir "El nodo destino ", actividades[destino], " es inalcanzable desde ", actividades[origen]
    Sino
        Escribir "La distancia mínima desde ", actividades[origen], " hasta ", actividades[destino], " es: ", distancias[destino]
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
            Escribir actividades[ruta[i]], Sin Saltar " "
            Si i > 1 Entonces
                Escribir " -> ", Sin Saltar " "
            FinSi
        FinPara
        Escribir " "  // salto de línea
    FinSi
FinSubProceso