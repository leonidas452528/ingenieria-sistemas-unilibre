// =========================================================
// SUBPROCESOS DE LA LISTA (DEFINICIONES FUERA DEL ALGORITMO)
// =========================================================

// Subproceso para verificar si la lista está vacía (Calcula e imprime el estado)
SubProceso VerificarVacia(tam, estado_vacio Por Referencia)
    estado_vacio <- (tam = 0)
    
    Escribir "--- Verificando estado de la lista ---"
    Si estado_vacio Entonces
        Escribir "La lista SI esta vacia."
    Sino
        Escribir "La lista NO esta vacia. Contiene ", tam, " elemento(s)."
    FinSi
FinSubProceso

// Opción 1: Subproceso para añadir una marca (al final)
SubProceso AnadirMarca(l Por Referencia, tam Por Referencia, tam_max)
    Definir nueva_marca Como Cadena
    Si tam < tam_max Entonces
        Escribir Sin Saltar "Ingrese la marca de vehiculo a anadir: "
        Leer nueva_marca
        tam <- tam + 1
        l[tam] <- nueva_marca 
        Escribir "Marca: ", nueva_marca, " anadida a la lista."
    Sino
        Escribir "Error: La lista (vector) esta llena (Max: ", tam_max, ")."
    FinSi
FinSubProceso

// Opción 3: Subproceso para mostrar las marcas de la lista
SubProceso MostrarMarcas(l, tam)
    Definir i Como Entero
    Definir esta_vacia Como Logico
    
    VerificarVacia(tam, esta_vacia)
    
    Si No esta_vacia Entonces
        Escribir "--- Marcas en la Lista (Orden de insercion) ---"
        Para i <- 1 Hasta tam Con Paso 1 Hacer
            Escribir i, ". ", l[i]
        FinPara
    FinSi
FinSubProceso

// Opción 4: Subproceso para eliminar una marca de la lista
SubProceso EliminarMarca(l Por Referencia, tam Por Referencia)
    Definir marca_str Como Cadena
    Definir i, j, encontrado Como Entero
    Definir esta_vacia Como Logico
    
    VerificarVacia(tam, esta_vacia)
    
    Si esta_vacia Entonces
        Escribir "Error: La lista esta vacia. No se puede eliminar."
    Sino
        Escribir Sin Saltar "Ingrese la marca de vehiculo a eliminar (elimina todas las coincidencias): "
        Leer marca_str
        encontrado <- 0 
        i <- 1 
        
        Mientras i <= tam Hacer
            Si l[i] = marca_str Entonces
                encontrado <- encontrado + 1
                // Desplazar el resto de elementos
                Para j <- i Hasta tam - 1 Con Paso 1 Hacer
                    l[j] <- l[j + 1]
                FinPara
                tam <- tam - 1 
            Sino
                i <- i + 1 
            FinSi
        FinMientras
        
        Si encontrado > 0 Entonces
            Escribir encontrado, " ocurrencia(s) de la marca ", marca_str, "eliminada(s)."
        Sino
            Escribir "La marca ", marca_str, "no se encontro en la lista."
        FinSi
    FinSi
FinSubProceso

// Opción 5: Subproceso para mostrar las marcas repetidas
SubProceso MostrarRepetidas(l, tam)
    Definir i, j, contador Como Entero
    Definir contado Como Logico
    Definir esta_vacia, hubo_repetidas Como Logico
    
    VerificarVacia(tam, esta_vacia)
    
    Si esta_vacia Entonces
        Escribir "Error: La lista esta vacia. No hay repetidas para mostrar."
    Sino
        Dimension contado[tam]
        Para i <- 1 Hasta tam Con Paso 1 Hacer
            contado[i] <- Falso
        FinPara
        
        Escribir "--- Marcas Repetidas ---"
        hubo_repetidas <- Falso
        
        Para i <- 1 Hasta tam Con Paso 1 Hacer
            Si contado[i] = Falso Entonces 
                contador <- 1
                Para j <- i + 1 Hasta tam Con Paso 1 Hacer
                    Si l[i] = l[j] Entonces
                        contador <- contador + 1
                        contado[j] <- Verdadero 
                    FinSi
                FinPara
                
                Si contador > 1 Entonces
                    Escribir "Marca: ", l[i], " (", contador, " veces)"
                    hubo_repetidas <- Verdadero
                FinSi
                contado[i] <- Verdadero
            FinSi
        FinPara
        
        Si No hubo_repetidas Entonces
            Escribir "No se encontraron marcas repetidas."
        FinSi
    FinSi
FinSubProceso

// =========================================================
// ALGORITMO PRINCIPAL
// =========================================================
Algoritmo Problema_12_Lista_Vehiculos
    Definir TAM_MAX Como Entero; TAM_MAX <- 50 
    Definir lista_marcas Como Cadena 
    Definir tam_actual, opcion Como Entero 
    Definir estado_actual_lista Como Logico 
	
    Dimension lista_marcas[TAM_MAX]
    tam_actual <- 0
    
    Repetir
        Escribir ""
        Escribir "--- Lista Simplemente Encadenada (Menu) ---"
        Escribir "1. Anadir una marca a la lista"
        Escribir "2. Ver si la lista esta vacia (VerificarVacia)"
        Escribir "3. Mostrar las marcas de la lista"
        Escribir "4. Eliminar una marca de la lista"
        Escribir "5. Mostrar las marcas repetidas en la lista"
        Escribir "9. Fin del programa"
        Escribir Sin Saltar "Ingrese su opcion: "
        Leer opcion
        
        Segun opcion Hacer
            1:
                AnadirMarca(lista_marcas, tam_actual, TAM_MAX)
            2:
                VerificarVacia(tam_actual, estado_actual_lista)
            3:
                MostrarMarcas(lista_marcas, tam_actual)
            4:
                EliminarMarca(lista_marcas, tam_actual)
            5:
                MostrarRepetidas(lista_marcas, tam_actual)
            9:
                Escribir "Fin del programa."
            De Otro Modo:
                Escribir "Opcion no valida. Intente de nuevo."
        FinSegun
    Mientras Que opcion <> 9
FinAlgoritmo
