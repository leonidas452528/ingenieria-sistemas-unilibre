Algoritmo GrafosSITP
    Definir ciudades Como Caracter
    Definir conexiones Como Entero
    Definir op Como Entero
    Definir ciudad Como Caracter
    Definir encontrado Como Logico
    Definir i, j, PosicionInicio, PosicionDestino, minimo, minDistancia, numCiudades Como Entero
    Definir ciudadInicio, ciudadDestino Como Caracter
    Definir valorConexion Como Real
    Dimension distancias[12] 
    Dimension predecesores[12] 
    Dimension ciudades[12]
    Dimension conexiones[12,12]
    Dimension valoresConexiones[12,12]
    Para i=1 Hasta 12 Con Paso 1 Hacer
        Para j=1 Hasta 12 Con Paso 1 Hacer
            conexiones[i,j] <- 0
            valoresConexiones[i,j] <- 0.0 
        FinPara
    FinPara
    Repetir
        Escribir ""
        Escribir "1. Captura de Ciudades"
        Escribir "2. Captura de Conexiones"
        Escribir "3. Grafo de Conexiones"
        Escribir "4. Búsqueda de Ciudades"
        Escribir "5. Recorrido por Ciudades"
        Escribir "6. Salir"
        Leer op
        Segun op Hacer
            Caso 1:
                Escribir "Ingrese el número de ciudades que desea capturar (entre 1 y 12):"
                Leer numCiudades
                Si numCiudades < 1 O numCiudades > 12 Entonces
                    Escribir "Número de ciudades inválido. Debe estar entre 1 y 12."
                Sino
                    Para i=1 Hasta numCiudades Con Paso 1 Hacer
                        Escribir "Ingrese la ciudad ", i, ":"
                        Leer ciudad
                        encontrado = Falso
                        Para j=1 Hasta i-1 Con Paso 1 Hacer
                            Si ciudades[j] = ciudad Entonces
                                encontrado = Verdadero
                            FinSi
                        FinPara
                        Si encontrado = Falso Entonces
                            ciudades[i] = ciudad
                        Sino
                            Escribir "La ciudad ", ciudad, " ya existe en el vector."
                        FinSi
                    FinPara
                FinSi
            Caso 2:
                Si numCiudades < 1 Entonces
                    Escribir "Primero debe capturar las ciudades."
                Sino
                    Repetir
                        Escribir "Ingrese la ciudad que desea conectar (o / para terminar):"
                        Leer ciudadInicio
                        Si ciudadInicio = "/" Entonces
						Finsi 
                        encontrado = Falso
                        Para i=1 Hasta numCiudades Con Paso 1 Hacer
                            Si ciudades[i] = ciudadInicio Entonces
                                PosicionInicio = i
                                encontrado = Verdadero
                                Escribir "Ingrese la ciudad con la que desea conectar a ", ciudadInicio, ":"
                                Leer ciudadDestino
                                encontradoDestino = Falso
                                Para j=1 Hasta numCiudades Con Paso 1 Hacer
                                    Si ciudades[j] = ciudadDestino Entonces
                                        PosicionDestino = j
                                        encontradoDestino = Verdadero
                                        Escribir "Ingrese el valor de la conexión entre ", ciudadInicio, " y ", ciudadDestino, ":"
                                        Leer valorConexion
                                        conexiones[PosicionInicio, PosicionDestino] <- 1 
                                        conexiones[PosicionDestino, PosicionInicio] <- 1
                                        valoresConexiones[PosicionInicio, PosicionDestino] <- valorConexion
                                        Escribir "Conexión establecida entre ", ciudadInicio, " y ", ciudadDestino, " con valor ", valorConexion
                                    Fin Si
                                Fin Para
                                Si encontradoDestino = Falso Entonces
                                    Escribir "La ciudad ", ciudadDestino, " no se encuentra en el grafo."
                                Fin Si
                            Fin Si
                        Fin Para
                        Si encontrado = Falso Entonces
                            Escribir "La ciudad ", ciudadInicio, " no se encuentra en el grafo."
                        Fin Si
                    Hasta Que ciudadInicio = "/"
                FinSi
            Caso 3:
                Si numCiudades < 1 Entonces
                    Escribir "Primero debe capturar las ciudades."
                Sino
                    Escribir "El grafo de conexiones es:"
                    Escribir Sin Saltar "  " 
                    Para i <- 1 Hasta numCiudades Hacer
                        Escribir Sin Saltar ciudades[i], " "
                    Fin Para
                    Escribir ""
                    Para i <- 1 Hasta numCiudades Hacer
                        Escribir Sin Saltar ciudades[i], " "
                        Para j <- 1 Hasta numCiudades Hacer
                            Escribir Sin Saltar valoresConexiones[i,j], " "
                        Fin Para
                        Escribir ""
                    Fin Para
                Fin Si
            Caso 4:
                Si numCiudades < 1 Entonces
                    Escribir "Primero debe capturar las ciudades."
                Sino
                    Escribir "Ingrese la ciudad que desea buscar:"
                    Leer ciudad
                    encontrado = Falso
                    Para i=1 Hasta numCiudades Con Paso 1 Hacer
                        Si ciudades[i] = ciudad Entonces
                            encontrado = Verdadero
                            Escribir "La ciudad ", ciudad, " se encuentra en la posición ", i
                            Escribir "Las ciudades con las que tiene conexión directa son:"
                            Para j=1 Hasta numCiudades Con Paso 1 Hacer
                                Si conexiones[i,j] = 1 Entonces
                                    Escribir ciudades[j], " con valor de conexión ", valoresConexiones[i,j]
                                Fin Si
                            Fin Para
                        Fin Si
                    Fin Para
                    Si No encontrado Entonces
                        Escribir "La ciudad ", ciudad, " no se encuentra en el grafo."
                    Fin Si
                Fin Si
            Caso 5:
                Si numCiudades < 1 Entonces
                    Escribir "Primero debe capturar las ciudades."
                Sino
                    Escribir "Ingrese la ciudad de inicio para el recorrido: "
                    Leer ciudadInicio
                    Escribir "Ingrese la ciudad de destino para el recorrido: "
                    Leer ciudadDestino
                    PosicionInicio <- -1
                    PosicionDestino <- -1
                    Para i <- 1 Hasta numCiudades Hacer
                        Si ciudades[i] = ciudadInicio Entonces
                            PosicionInicio <- i
                        Fin Si
                        Si ciudades[i] = ciudadDestino Entonces
                            PosicionDestino <- i
                        Fin Si
                    Fin Para
                    Si PosicionInicio = -1 O PosicionDestino = -1 Entonces
                        Escribir "Ciudades no encontradas en el vector."
                    SiNo
                        Para i <- 1 Hasta numCiudades Hacer
                            distancias[i] <- 9999999
                            predecesores[i] <- -1
                        Fin Para
                        distancias[PosicionInicio] <- 0
                        Para contador <- 1 Hasta numCiudades Hacer
                            minimo <- 9999999
                            Para i <- 1 Hasta numCiudades Hacer
                                Si (distancias[i] <= minimo) Entonces
                                    minimo <- distancias[i]
                                    minDistancia <- i
                                Fin Si
                            Fin Para
                            Para j <- 1 Hasta numCiudades Hacer
                                Si (conexiones[minDistancia, j] > 0) Entonces
                                    Si (distancias[minDistancia] + valoresConexiones[minDistancia, j] < distancias[j]) Entonces
                                        distancias[j] <- distancias[minDistancia] + valoresConexiones[minDistancia, j]
                                        predecesores[j] <- minDistancia
                                    Fin Si
                                Fin Si
                            Fin Para
                        Fin Para
                        Escribir "El recorrido más corto desde ", ciudadInicio, " hasta ", ciudadDestino, " es:"
                        Si predecesores[PosicionDestino] <> -1 Entonces
                            Si PosicionInicio = PosicionDestino Entonces
                                Escribir ciudades[PosicionInicio]
                            SiNo
                                Si predecesores[PosicionDestino] <> -1 Entonces
                                    Escribir ciudades[PosicionDestino], " -> "
                                    Mientras predecesores[PosicionDestino] <> -1 Hacer
                                        Escribir ciudades[predecesores[PosicionDestino]], ">>>>> ",ciudades[PosicionDestino], "  "
                                        PosicionDestino <- predecesores[PosicionDestino]
                                    Fin Mientras
                                    Escribir ciudades[PosicionInicio]
                                Sino
                                    Escribir "No hay un camino válido entre las ciudades."
                                Fin Si
                            Fin Si
                        Sino
                            Escribir "No hay un camino válido entre las ciudades."
                        Fin Si
                    Fin Si
                Fin Si
            Caso 6:
                Escribir "Saliendo del programa."
            De Otro Modo:
                Escribir "Opción inválida. Por favor, intente de nuevo."
        Fin Segun
    Hasta Que op = 6
Fin Algoritmo

//Juan Alejandro Narvaez