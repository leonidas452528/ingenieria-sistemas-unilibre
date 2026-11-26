Proceso ArbolBinario_Quicksort
    Definir vector, n, opcion, valores, i, max_numeros Como Entero
    Dimension vector[1025]
    n <- 0
    max_numeros <- 1025
    
    // Inicializar árbol
    Para i <- 1 Hasta 1025 Hacer
        vector[i] <- 0
    FinPara
    
    Repetir
        Escribir ""
        Escribir "---- MENÚ PRINCIPAL ----"
        Escribir "1. Capturar números"
        Escribir "2. Visualizar árbol"
        Escribir "3. Recorrer árbol (BFS/Preorden/Postorden)"
        Escribir "4. Ordenar números (Inorden + Quicksort)"
        Escribir "5. Buscar número"
        Escribir "6. Configurar límite máximo (Actual: ", max_numeros, ")"
        Escribir "0. Salir"
        Escribir "------------------------"
        Escribir "Seleccione una opción (0-6): "
        Leer opcion
        
        Segun opcion Hacer
            1:
                Si n < max_numeros Entonces
                    // Se pasa 'n' y 'max_numeros' por referencia para que los cambios se reflejen
                    CapturarNumeros(vector, n, max_numeros)
                Sino
                    Escribir "¡Ya se alcanzó el límite máximo!"
                FinSi
            2:
                Si n > 0 Entonces
                    VisualizarArbol(vector,n) // El vector se pasa por valor ya que no se modifica
                Sino
                    Escribir "Debe capturar números primero."
                FinSi
            3:
                Si n > 0 Entonces
                    Escribir "1. BFS", " 2. Preorden", " 3. Postorden", " 4. Todos"
                    Leer valores
                    Segun valores Hacer
                        1:
                            RecorridoBFS(vector)
                        2:
                            RecorridoPreorden(vector, 1)
                            Escribir ""
                        3:
                            RecorridoPostorden(vector, 1 )
                            Escribir ""
                        4:
                            RecorridoBFS(vector)
                            RecorridoPreorden(vector , 1 )
                            Escribir ""
                            RecorridoPostorden(vector, 1 )
                            Escribir ""
                        De Otro Modo:
                            Escribir "Opción inválida"
                    FinSegun
                Sino
                    Escribir "Debe capturar números primero."
                FinSi
            4:
                Si n > 0 Entonces
                    Definir lista, m, j Como Entero
                    Dimension lista[1025]
                    m <- 0
                    // 'lista' y 'm' se pasan por referencia para almacenar los números del árbol
                    InordenGuardar(vector, 1, lista , m)
                    Si m > 0 Entonces
                        OrdenarQuicksort(lista , 1 , m )
                        Para j <- 1 Hasta m Hacer
                            Escribir "Posición ", j, ": ", lista[j]
                        FinPara
                    Sino
                        Escribir "No hay números para ordenar."
                    FinSi
                Sino
                    Escribir "Debe capturar números primero."
                FinSi
            5:
                Si n > 0 Entonces
                    Escribir "Ingrese número a buscar:"
                    Leer valor
                    BuscarNumeroBFS(vector , valores)
                Sino
                    Escribir "Debe capturar números primero."
                FinSi
            6:
                Escribir "Nuevo límite (1-1025): "
                Leer valores
                Si valor >= n Y valores <= 1025 Entonces
                    max_numeros <- valores
                Sino
                    Escribir "Límite inválido o menor que el actual."
                FinSi
            0:
                Escribir "Saliendo..."
            De Otro Modo:
                Escribir "Opción inválida"
        FinSegun
    Hasta Que opcion = 0
FinProceso

SubProceso CapturarNumeros(vector Por Referencia, n Por Referencia, max_numeros Por Referencia)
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
                Si vector[i] = num Entonces
                    Existe <- Verdadero
                FinSi
                i <- i + 1
            FinMientras
            
            Si No Existe Entonces
                vector[n + 1] <- num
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

SubProceso VisualizarArbol(vector Por Referencia, n Por Valor)
    Definir nivel, inicio, limite, i, elementosNivel, maxNivel, espaciosIniciales, espaciosEntreNodos Como Entero
    
    // Calcular máximo nivel necesario para n nodos
    maxNivel <- 1
    Mientras 2^maxNivel - 1 < n Hacer
        maxNivel <- maxNivel + 1
    FinMientras
    
    nivel <- 1
    inicio <- 1
    
    Mientras nivel <= maxNivel Y inicio <= n Hacer
        elementosNivel <- 2^(nivel - 1)
        limite <- inicio + elementosNivel - 1
        Si limite > n Entonces
            limite <- n
        FinSi
        
        // Calcular espacios para centrar el nivel
        // Espacios iniciales: dependiendo del nivel (más niveles, menos espacios)
        espaciosIniciales <- 2^(maxNivel - nivel) - 1
        espaciosEntreNodos <- 2^(maxNivel - nivel + 1) - 1
        
        // Imprimir espacios iniciales
        Para i <- 1 Hasta espaciosIniciales Hacer
            Escribir Sin Saltar "  "
        FinPara
        
        // Imprimir nodos del nivel
        Para i <- inicio Hasta limite Hacer
            Si vector[i] <> 0 Entonces
                Escribir Sin Saltar vector[i]
            Sino
                Escribir Sin Saltar "_"
            FinSi
            
            // Imprimir espacios entre nodos excepto al final
            Si i < limite Entonces
                Para j <- 1 Hasta espaciosEntreNodos Hacer
                    Escribir Sin Saltar "  "
                FinPara
            FinSi
        FinPara
        
        Escribir "" // Salto de línea
        
        inicio <- limite + 1
        nivel <- nivel + 1
    FinMientras
FinSubProceso

SubProceso RecorridoBFS(vector Por Referencia)
    Dimension cola[1025]
    Definir frente, finCola, actual Como Entero
    frente <- 1
    finCola <- 1
    cola[1] <- 1 // Se añade la raíz a la cola
    
    Escribir "Recorrido BFS:"
    Mientras frente <= finCola Hacer
        actual <- cola[frente]
        frente <- frente + 1 // Desencolar
        
        Si actual <= 1025 Y vector[actual] <> 0 Entonces
            Escribir Sin Saltar vector[actual], " " // Imprimir el nodo
            
            // Añadir hijos a la cola
            Si actual*2 <= 1025 Entonces
                finCola <- finCola + 1
                cola[finCola] <- actual*2
            FinSi
            Si actual*2+1 <= 1025 Entonces
                finCola <- finCola + 1
                cola[finCola] <- actual*2+1
            FinSi
        FinSi
    FinMientras
    Escribir ""
FinSubProceso

SubProceso RecorridoPreorden(vector Por Referencia, pos Por Valor)
    Si pos <= 1025 Y vector[pos] <> 0 Entonces
        Escribir Sin Saltar vector[pos], " " // Visita la raíz
        RecorridoPreorden(vector , pos*2 ) // Recorre subárbol izquierdo
        RecorridoPreorden(vector , pos*2+1) // Recorre subárbol derecho
    FinSi
FinSubProceso

SubProceso RecorridoPostorden(vector Por Referencia, pos Por Valor)
    Si pos <= 1025 Y vector[pos] <> 0 Entonces
        RecorridoPostorden(vector, pos*2 ) // Recorre subárbol izquierdo
        RecorridoPostorden(vector ,pos*2+1) // Recorre subárbol derecho
        Escribir Sin Saltar vector[pos], " " // Visita la raíz
    FinSi
FinSubProceso

SubProceso InordenGuardar(vector Por Referencia, pos Por Valor, lista Por Referencia, m Por Referencia)
    Si pos <= 1025 Y vector[pos] <> 0 Entonces
        InordenGuardar(vector , pos*2 , lista , m )
        m <- m + 1
        lista[m] <- vector[pos]
        InordenGuardar(vector, pos*2+1, lista, m)
    FinSi
FinSubProceso

SubProceso OrdenarQuicksort(A Por Referencia, izq Por Valor, der Por Valor)
    // Solo procede si hay al menos dos elementos para ordenar
    Si izq < der Entonces 
        Definir i, j, pivote, aux Como Entero
        i <- izq // Puntero izquierdo
        j <- der // Puntero derecho
        pivote <- A[Trunc((izq + der) / 2)] // Selecciona el pivote (elemento central)
        
        Repetir
            Mientras A[i] < pivote Hacer
                i <- i + 1
            FinMientras
            Mientras A[j] > pivote Hacer
                j <- j - 1
            FinMientras
            
            Si i <= j Entonces
                // Intercambiar A[i] y A[j]
                aux <- A[i]
                A[i] <- A[j]
                A[j] <- aux
                i <- i + 1
                j <- j - 1
            FinSi
        Hasta Que i > j
		
        // Llamadas recursivas a las dos mitades
        OrdenarQuicksort(A, izq, j)
        OrdenarQuicksort(A, i, der)
    FinSi
FinSubProceso

SubProceso BuscarNumeroBFS(vector Por Referencia, valores Por Valor)
    Dimension cola[1025]
    Definir frente, finCola, actual, encontrado Como Entero
    frente <- 1
    finCola <- 1
    cola[1] <- 1 // Inicia la búsqueda desde la raíz
    encontrado <- 0
    
    Mientras frente <= finCola Hacer
        actual <- cola[frente]
        frente <- frente + 1
        
        Si actual <= 1025 Y vector[actual] <> 0 Entonces
            Si vector[actual] = valores Entonces
                Escribir "Encontrado en posición ", actual
                encontrado <- 1
                frente <- finCola + 1 // Fuerza la salida del bucle
            FinSi
            
            // Añadir hijos a la cola
            Si actual*2 <= 1025 Entonces
                finCola <- finCola + 1
                cola[finCola] <- actual*2
            FinSi
            Si actual*2+1 <= 1025 Entonces
                finCola <- finCola + 1
                cola[finCola] <- actual*2+1
            FinSi
        FinSi
    FinMientras
    
    Si encontrado = 0 Entonces
        Escribir "Número no encontrado"
    FinSi
FinSubProceso