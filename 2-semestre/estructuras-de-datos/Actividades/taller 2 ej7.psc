Algoritmo Ejercicio7
    // Definir variables
    Definir n, i, j, valor, inicio, final, medio, operaciones, encontrados Como Entero
    Definir matriz Como Entero
    Definir vector Como Entero
    Definir opcion Como Entero
    Definir encontrado Como Logico
    
    // Dimensionar arreglos con tamaño máximo
    Dimension matriz[100, 2]
    Dimension vector[200]  // Máximo 100 filas x 2 columnas
    
    // Inicializar n
    n <- 0
    
    // Menú de opciones
    Repetir
        Escribir "Elija una opción:"
        Escribir "1. Almacenar números aleatorios en una matriz de 2 columnas y n filas."
        Escribir "2. Búsqueda secuencial de un número (solo muestra la primera aparición)."
        Escribir "3. Búsqueda secuencial con reporte de todas las apariciones."
        Escribir "4. Ordenar números y realizar búsqueda binaria."
        Escribir "0. Salir."
        Leer opcion
        
        Segun opcion Hacer
            Caso 1:
                Escribir "Ingrese la cantidad de números (n):"
                Leer n
                
                // Validación de que n sea mayor que 0
                Mientras n <= 0 O n > 100 Hacer
                    Escribir "Por favor ingrese un número positivo (máximo 100)."
                    Leer n
                FinMientras
                
                // Generar números aleatorios y almacenarlos en la matriz
                Para i <- 0 Hasta n-1 Hacer
                    matriz[i, 0] <- Aleatorio(1, 1000)  // Primer columna: número aleatorio
                    matriz[i, 1] <- Aleatorio(1, 1000)  // Segunda columna: número aleatorio
                FinPara
                
                Escribir "Matriz generada: "
                Para i <- 0 Hasta n-1 Hacer
                    Escribir "Fila ", i+1, ": ", matriz[i, 0], ", ", matriz[i, 1]
                FinPara
				
            Caso 2:
                Si n = 0 Entonces
                    Escribir "Primero debe generar la matriz (opción 1)."
                Sino
                    Escribir "Ingrese el número a buscar (entero positivo):"
                    Leer valor
                    
                    // Validación del valor
                    Mientras valor <= 0 Hacer
                        Escribir "Por favor ingrese un número entero positivo."
                        Leer valor
                    FinMientras
                    
                    // Búsqueda secuencial (solo primera aparición)
                    encontrado <- Falso
                    Para i <- 0 Hasta n-1 Hacer
                        Para j <- 0 Hasta 1 Hacer
                            Si matriz[i, j] = valor Entonces
                                Escribir "Número encontrado en la posición: Fila ", i+1, " Columna ", j+1
                                encontrado <- Verdadero
                                i <- n  // Forzar salida del primer bucle
                                j <- 2  // Forzar salida del segundo bucle
                            FinSi
                        FinPara
                    FinPara
                    
                    Si NO encontrado Entonces
                        Escribir "Número no encontrado."
                    FinSi
                FinSi
				
            Caso 3:
                Si n = 0 Entonces
                    Escribir "Primero debe generar la matriz (opción 1)."
                Sino
                    Escribir "Ingrese el número a buscar (entero positivo):"
                    Leer valor
                    
                    // Validación del valor
                    Mientras valor <= 0 Hacer
                        Escribir "Por favor ingrese un número entero positivo."
                        Leer valor
                    FinMientras
                    
                    // Búsqueda secuencial con reporte de todas las apariciones
                    encontrados <- 0
                    Escribir "Posiciones encontradas (fila, columna):"
                    Para i <- 0 Hasta n-1 Hacer
                        Para j <- 0 Hasta 1 Hacer
                            Si matriz[i, j] = valor Entonces
                                Escribir "Fila ", i+1, " Columna ", j+1
                                encontrados <- encontrados + 1
                            FinSi
                        FinPara
                    FinPara
                    
                    Si encontrados = 0 Entonces
                        Escribir "Número no encontrado."
                    Sino
                        Escribir "El número se encontró ", encontrados, " veces."
                    FinSi
                FinSi
				
            Caso 4:
                Si n = 0 Entonces
                    Escribir "Primero debe generar la matriz (opción 1)."
                Sino
                    // Colocar todos los números en un vector
                    Para i <- 0 Hasta n-1 Hacer
                        vector[i] <- matriz[i, 0]
                        vector[n+i] <- matriz[i, 1]
                    FinPara
                    
                    // Ordenar el vector de mayor a menor (Usando el método de selección)
                    Para i <- 0 Hasta 2*n-2 Hacer
                        Para j <- i+1 Hasta 2*n-1 Hacer
                            Si vector[i] < vector[j] Entonces
                                // Intercambiar los valores
                                Definir temp Como Entero
                                temp <- vector[i]
                                vector[i] <- vector[j]
                                vector[j] <- temp
                            FinSi
                        FinPara
                    FinPara
                    
                    Escribir "Vector ordenado de mayor a menor:"
                    Para i <- 0 Hasta 2*n-1 Hacer
                        Escribir Sin Saltar vector[i], " "
                    FinPara
                    Escribir ""
                    
                    // Búsqueda binaria
                    Escribir "Ingrese el número a buscar en el vector ordenado:"
                    Leer valor
                    
                    // Inicializar variables de búsqueda binaria
                    inicio <- 0
                    final <- 2*n-1
                    operaciones <- 0
                    encontrado <- Falso
                    
                    Mientras inicio <= final Y NO encontrado Hacer
                        medio <- trunc((inicio + final) / 2)
                        operaciones <- operaciones + 1
                        
                        Si vector[medio] = valor Entonces
                            encontrado <- Verdadero
                        Sino
                            Si vector[medio] > valor Entonces
                                inicio <- medio + 1  // Para búsqueda descendente
                            Sino
                                final <- medio - 1   // Para búsqueda descendente
                            FinSi
                        FinSi
                    FinMientras
                    
                    Si encontrado Entonces
                        Escribir "Número encontrado en la posición: ", medio+1
                    Sino
                        Escribir "Número no encontrado."
                    FinSi
                    
                    Escribir "Operaciones de comparación realizadas: ", operaciones
                FinSi
				
            Caso 0:
                Escribir "Saliendo del programa..."
				
            De Otro Modo:
                Escribir "Opción no válida. Intente de nuevo."
        FinSegun
    Hasta Que opcion = 0
FinAlgoritmo