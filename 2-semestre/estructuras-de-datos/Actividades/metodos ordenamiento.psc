Algoritmo Ordenamientos_Completos_Matriz_Unica
    // Definición del tamaño de la matriz (N)
    Definir N Como Entero
    N <- 10
    
    // Matriz Maestra (original) y Matriz Única (de trabajo)
    Dimension matriz_maestra[N]
    Dimension matriz_unica[N]
    
    // Definición de variable para el menu
    Definir opcion Como Entero
	
    // Valores de la matriz maestra: {5, 2, 9, 1, 5, 6, 8, 3, 7, 4}
    matriz_maestra[1] = 5
    matriz_maestra[2] = 2
    matriz_maestra[3] = 9
    matriz_maestra[4] = 1
    matriz_maestra[5] = 5
    matriz_maestra[6] = 6
    matriz_maestra[7] = 8
    matriz_maestra[8] = 3
    matriz_maestra[9] = 7
    matriz_maestra[10] = 4
	
    
    Repetir
        Limpiar Pantalla
        
        // [PASO 1: ANTES DE ORDENAR] Se restaura y muestra la matriz original
        Inicializar_Matriz(matriz_maestra, matriz_unica, N)
        Mostrar_Matriz(matriz_unica, "Matriz Original/Actual: ", N)
        Escribir ""
        
        Escribir "--- MENÚ DE MÉTODOS DE ORDENAMIENTO ---"
        Escribir "1. Ordenamiento Burbuja"
        Escribir "2. Ordenamiento Intercambio Directo"
        Escribir "3. Ordenamiento Seleccion"
        Escribir "4. Ordenamiento Insercion"
        Escribir "5. Ordenamiento Shell Sort"
        Escribir "6. Ordenamiento QuickSort (Recursivo)"
        Escribir "7. Ordenamiento Mezcla/MergeSort (Recursivo)"
        Escribir "0. Salir"
        Escribir "Ingrese su opcion: "
        Leer opciones
        
        Segun opciones Hacer
            1: 
                Ordenar_Burbuja(matriz_unica, N)
                Mostrar_Matriz(matriz_unica, "Ordenada por Burbuja: ", N)
            2: 
                Ordenar_Intercambio(matriz_unica, N)
                Mostrar_Matriz(matriz_unica, "Ordenada por Intercambio: ", N)
            3: 
                Ordenar_Seleccion(matriz_unica, N)
                Mostrar_Matriz(matriz_unica, "Ordenada por Seleccion: ", N)
            4: 
                Ordenar_Insercion(matriz_unica, N)
                Mostrar_Matriz(matriz_unica, "Ordenada por Insercion: ", N)
            5: 
                Ordenar_Shell(matriz_unica, N)
                Mostrar_Matriz(matriz_unica, "Ordenada por Shell: ", N)
            6: 
                Ordenar_QuickSort(matriz_unica, N) // Muestra el conteo dentro del subproceso
                Mostrar_Matriz(matriz_unica, "Ordenada por QuickSort: ", N)
            7: 
                Ordenar_Mezcla(matriz_unica, N) // Muestra el conteo dentro del subproceso
                Mostrar_Matriz(matriz_unica, "Ordenada por MergeSort: ", N)
            0: 
                Escribir "Saliendo del algoritmo. ¡Hasta pronto!"
            De Otro Modo:
                Escribir "Opción no válida. Intente de nuevo."
        FinSegun
        
        Si opciones <> 0 Entonces
            Escribir ""
            Escribir "Presione una tecla para continuar..."
            Esperar Tecla
        FinSi
        
    Mientras Que opciones <> 0
FinAlgoritmo

// =======================================================================================
// --- SUBPROCESOS DE UTILIDAD ---
// =======================================================================================

SubProceso Inicializar_Matriz(origen Por Referencia, destino Por Referencia, N)
    Para i <- 1 Hasta N Con Paso 1 Hacer
        destino[i] <- origen[i]
    FinPara
FinSubProceso

SubProceso Mostrar_Matriz(matriz Por Referencia, mensaje, N)
    Escribir mensaje SIN SALTAR
    Escribir "{" SIN SALTAR
    Para i <- 1 Hasta N Con Paso 1 Hacer
        Escribir matriz[i] SIN SALTAR
        Si i < N Entonces
            Escribir ", " SIN SALTAR
        FinSi
    FinPara
    Escribir "}"
FinSubProceso

// =======================================================================================
// --- MÉTODOS DIRECTOS (1 a 5) CON CONTEO ---
// =======================================================================================

// 1. ORDENAMIENTO BURBUJA (Bubble Sort)
SubProceso Ordenar_Burbuja(matriz Por Referencia, N)
    Definir i, j, aux, comparaciones Como Entero
    comparaciones <- 0
    Para i <- 1 Hasta N - 1 Con Paso 1 Hacer
        Para j <- 1 Hasta N - i Con Paso 1 Hacer
            comparaciones <- comparaciones + 1 // Conteo de la comparación
            Si matriz[j] > matriz[j+1] Entonces
                aux <- matriz[j]
                matriz[j] <- matriz[j+1]
                matriz[j+1] <- aux
            FinSi
        FinPara
    FinPara
    Escribir "Total de comparaciones para Burbuja: ", comparaciones
FinSubProceso

// 2. ORDENAMIENTO INTERCAMBIO DIRECTO
SubProceso Ordenar_Intercambio(matriz Por Referencia, N)
    Definir i, j, aux, comparaciones Como Entero
    comparaciones <- 0
    Para i <- 1 Hasta N - 1 Con Paso 1 Hacer
        Para j <- i + 1 Hasta N Con Paso 1 Hacer
            comparaciones <- comparaciones + 1 // Conteo de la comparación
            Si matriz[i] > matriz[j] Entonces
                aux <- matriz[i]
                matriz[i] <- matriz[j]
                matriz[j] <- aux
            FinSi
        FinPara
    FinPara
    Escribir "Total de comparaciones para Intercambio: ", comparaciones
FinSubProceso

// 3. ORDENAMIENTO SELECCIÓN (Selection Sort)
SubProceso Ordenar_Seleccion(matriz Por Referencia, N)
    Definir i, j, min_indice, aux, comparaciones Como Entero
    comparaciones <- 0
    Para i <- 1 Hasta N - 1 Con Paso 1 Hacer
        min_indice <- i
        Para j <- i + 1 Hasta N Con Paso 1 Hacer
            comparaciones <- comparaciones + 1 // Conteo de la comparación
            Si matriz[j] < matriz[min_indice] Entonces
                min_indice <- j
            FinSi
        FinPara
        Si min_indice <> i Entonces
            aux <- matriz[i]
            matriz[i] <- matriz[min_indice]
            matriz[min_indice] <- aux
        FinSi
    FinPara
    Escribir "Total de comparaciones para Selección: ", comparaciones
FinSubProceso

// 4. ORDENAMIENTO INSERCIÓN (Insertion Sort)
SubProceso Ordenar_Insercion(matriz Por Referencia, N)
    Definir i, j, actual, comparaciones Como Entero
    comparaciones <- 0
    Para i <- 2 Hasta N Con Paso 1 Hacer
        actual <- matriz[i]
        j <- i - 1
        // Primera comparación del Mientras (la que podría fallar primero)
        Si j >= 1 Entonces 
            comparaciones <- comparaciones + 1
        FinSi
        Mientras (j >= 1) Y (matriz[j] > actual) Hacer
            matriz[j+1] <- matriz[j]
            j <- j - 1
            // Conteo de la siguiente comparación (si el bucle continúa)
            Si j >= 1 Entonces 
                comparaciones <- comparaciones + 1
            FinSi
        FinMientras
        matriz[j+1] <- actual
    FinPara
    Escribir "Total de comparaciones para Inserción: ", comparaciones
FinSubProceso

// 5. ORDENAMIENTO SHELL SORT
SubProceso Ordenar_Shell(matriz Por Referencia, N)
    Definir salto, i, j, actual, comparaciones Como Entero
    comparaciones <- 0
    salto <- trunc(N / 2) 
    Mientras salto > 0 Hacer
        Para i <- salto + 1 Hasta N Con Paso 1 Hacer
            actual <- matriz[i]
            j <- i - salto
            // Primera comparación del Mientras
            Si j >= 1 Entonces
                comparaciones <- comparaciones + 1
            FinSi
            Mientras (j >= 1) Y (matriz[j] > actual) Hacer
                matriz[j + salto] <- matriz[j]
                j <- j - salto
                // Siguiente comparación
                Si j >= 1 Entonces
                    comparaciones <- comparaciones + 1
                FinSi
            FinMientras
            matriz[j + salto] <- actual
        FinPara
        salto <- trunc(salto / 2) 
    FinMientras
    Escribir "Total de comparaciones para Shell Sort: ", comparaciones
FinSubProceso

// =======================================================================================
// --- 6. ORDENAMIENTO QUICKSORT (Recursivo) CON CONTEO ---
// =======================================================================================

// Función principal: Inicializa el contador y llama a la recursión
SubProceso Ordenar_QuickSort(matriz Por Referencia, N)
    Definir comparaciones Como Entero
    comparaciones <- 0
    QuickSort_Rec(matriz, 1, N, comparaciones)
    Escribir "Total de comparaciones para QuickSort: ", comparaciones
FinSubProceso

// Función auxiliar recursiva (Usa la función Particion)
SubProceso QuickSort_Rec(A Por Referencia, p_inicio, p_final, comparaciones Por Referencia)
    Definir pivote_indice Como Entero // Define la variable local para guardar el resultado
    
    Si p_inicio < p_final Entonces
        // Llama a la función y asigna el valor de retorno a la variable pivote_indice
        pivote_indice <- Particion(A, p_inicio, p_final, comparaciones) 
        QuickSort_Rec(A, p_inicio, pivote_indice - 1, comparaciones) 
        QuickSort_Rec(A, pivote_indice + 1, p_final, comparaciones)   
    FinSi
FinSubProceso

// Función auxiliar de partición: Se declara la variable de retorno 'pivote_indice'
Funcion pivote_indice <- Particion(A Por Referencia, p_inicio, p_final, comparaciones Por Referencia)
    Definir pivote_valor, i, j, aux Como Entero
    
    pivote_valor <- A[p_final] 
    i <- p_inicio - 1 
    
    Para j <- p_inicio Hasta p_final - 1 Con Paso 1 Hacer
        comparaciones <- comparaciones + 1 
        Si A[j] <= pivote_valor Entonces
            i <- i + 1
            aux <- A[i]
            A[i] <- A[j]
            A[j] <- aux
        FinSi
    FinPara
    
    aux <- A[i + 1]
    A[i + 1] <- A[p_final]
    A[p_final] <- aux
    
    // Asigna el valor de retorno a la variable declarada en el encabezado
    pivote_indice <- i + 1 
FinFuncion
// =======================================================================================
// --- 7. ORDENAMIENTO MEZCLA / MERGESORT (Recursivo) CON CONTEO ---
// =======================================================================================

// Función principal: Inicializa el contador y llama a la recursión
SubProceso Ordenar_Mezcla(matriz Por Referencia, N)
    Definir comparaciones Como Entero
    comparaciones <- 0
    Mergesort_Rec(matriz, 1, N, N, comparaciones)
    Escribir "Total de comparaciones para MergeSort: ", comparaciones
FinSubProceso

// Función auxiliar recursiva (División)
SubProceso Mergesort_Rec(A Por Referencia, inicio, p_final, N_max, comparaciones Por Referencia)
    Definir medio Como Entero
    
    Si inicio < p_final Entonces
        medio <- trunc((inicio + p_final) / 2)
        Mergesort_Rec(A, inicio, medio, N_max, comparaciones)
        Mergesort_Rec(A, medio + 1, p_final, N_max, comparaciones)
        Merge(A, inicio, medio, p_final, N_max, comparaciones)
    FinSi
FinSubProceso

// Subproceso auxiliar que mezcla dos sub-arreglos ordenados (Fusión y Conteo)
SubProceso Merge(A Por Referencia, inicio, mitad, p_final, N_max, comparaciones Por Referencia)
    Dimension temp[N_max]
    
    Definir i, j, k Como Entero
    i <- inicio 
    j <- mitad + 1 
    k <- 1 
    
    // 1. Mezclar y comparar elementos
    Mientras i <= mitad Y j <= p_final Hacer
        comparaciones <- comparaciones + 1 // Conteo de la comparación
        Si A[i] <= A[j] Entonces
            temp[k] <- A[i]
            i <- i + 1
        SiNo
            temp[k] <- A[j]
            j <- j + 1
        FinSi
        k <- k + 1
    FinMientras
    
    // 2. Copiar los elementos restantes (no hay comparaciones aquí)
    Mientras i <= mitad Hacer
        temp[k] <- A[i]
        i <- i + 1
        k <- k + 1
    FinMientras
    
    // 3. Copiar los elementos restantes (no hay comparaciones aquí)
    Mientras j <= p_final Hacer
        temp[k] <- A[j]
        j <- j + 1
        k <- k + 1
    FinMientras
    
    // 4. Copiar los elementos ordenados de vuelta al arreglo original
    Para k <- 1 Hasta (p_final - inicio + 1) Hacer
        A[inicio + k - 1] <- temp[k] 
    FinPara
FinSubProceso