// =========================================================
// SUBPROCESOS DE LA COLA DE IMPRESIÓN (DEFINICIONES FUERA DEL ALGORITMO)
// =========================================================

// Subproceso para verificar si la cola está vacía (Calcula e imprime el estado)
SubProceso VerificarVacia(frente, final, estado_vacio Por Referencia)
    estado_vacio <- (frente > final)
    
    Si estado_vacio Entonces
        Escribir "La cola de trabajos SI esta vacia."
    Sino
        Escribir "La cola de trabajos NO esta vacia."
    FinSi
FinSubProceso

// Subproceso para verificar si la cola está llena (Calcula e imprime el estado)
SubProceso VerificarLlena(final, tam_max, estado_llena Por Referencia)
    estado_llena <- (final = tam_max)
    
    Si estado_llena Entonces
        Escribir "La cola de trabajos SI esta llena (Max: ", tam_max, ")."
    Sino
        Escribir "La cola de trabajos NO esta llena."
    FinSi
FinSubProceso

// 1º opción: Adicionar un trabajo a la cola (Encolar)
SubProceso AdicionarTrabajo(c Por Referencia, frente Por Referencia, final Por Referencia, tam_max)
    Definir nombre_archivo Como Cadena
    Definir esta_llena Como Logico
    
    VerificarLlena(final, tam_max, esta_llena)
    
    Si No esta_llena Entonces
        Escribir Sin Saltar "Ingrese el nombre del archivo a imprimir: "
        Leer nombre_archivo
        
        final <- final + 1
        c[final] <- nombre_archivo
        
        Escribir "Archivo ", nombre_archivo, " anadido a la cola correctamente."
    Sino
        Escribir "No se puede anadir. La cola esta llena."
    FinSi
FinSubProceso

// 2a opción: Imprimir un trabajo de la cola (Desencolar y Reacomodar)
SubProceso ImprimirTrabajo(c Por Referencia, frente Por Referencia, final Por Referencia)
    Definir i Como Entero
    Definir archivo_impreso Como Cadena
    Definir esta_vacia Como Logico
    
    VerificarVacia(frente, final, esta_vacia)
    
    Si esta_vacia Entonces
        Escribir "Error: No hay trabajos pendientes para imprimir."
    Sino
        archivo_impreso <- c[frente]
        
        Escribir "--- Imprimiendo Trabajo ---"
        Escribir "Archivo Impreso (Atendido): ", archivo_impreso
        
        // Reacomodar la cola desplazando a la izquierda
        Para i <- frente Hasta final - 1 Con Paso 1 Hacer
            c[i] <- c[i + 1]
        FinPara
        
        final <- final - 1
        
        // Si se vacía la cola, reiniciar el frente
        Si final = 0 Entonces
            frente <- 1
        FinSi
        
        Escribir "Trabajo eliminado de la cola correctamente."
    FinSi
FinSubProceso

// 3a opción: Mostrar los trabajos que quedan en la cola
SubProceso MostrarTrabajos(c, frente, final)
    Definir i, pos_relativa Como Entero
    Definir esta_vacia Como Logico
    
    VerificarVacia(frente, final, esta_vacia)
    
    Si No esta_vacia Entonces
        Escribir "--- Trabajos Pendientes en la Cola (Orden de llegada) ---"
        Para i <- frente Hasta final Con Paso 1 Hacer
            pos_relativa <- i - frente + 1
            Escribir "Trabajo ", pos_relativa, ": ", c[i]
        FinPara
    FinSi
FinSubProceso

// =========================================================
// ALGORITMO PRINCIPAL
// =========================================================
Algoritmo Problema_13_Cola_Impresion
    Definir TAM_MAX Como Entero; TAM_MAX <- 50 
    
    Dimension ColaImpresion[TAM_MAX]
    Definir frente, final, opcion Como Entero 
    Definir estado_vacio, estado_llena Como Logico 
    
    frente <- 1
    final <- 0
    
    Repetir
        Escribir ""
        Escribir "--- Cola de Impresion por Vector ---"
        Escribir "1. Adicionar un trabajo a la cola (Encolar)"
        Escribir "2. Imprimir un trabajo (Desencolar)"
        Escribir "3. Mostrar los trabajos pendientes"
        Escribir "4. Verificar estado (Vacia/Llena)"
        Escribir "0. Salir"
        Escribir Sin Saltar "Ingrese su opcion: "
        Leer opcion
        
        Segun opcion Hacer
            1:
                AdicionarTrabajo(ColaImpresion, frente, final, TAM_MAX)
            2:
                ImprimirTrabajo(ColaImpresion, frente, final)
            3:
                MostrarTrabajos(ColaImpresion, frente, final)
            4:
                Escribir "--- Verificacion de Estado ---"
                VerificarVacia(frente, final, estado_vacio)
                VerificarLlena(final, TAM_MAX, estado_llena)
            0:
                Escribir "Fin del programa."
            De Otro Modo:
                Escribir "Opcion no valida. Intente de nuevo."
        FinSegun
        
    Mientras Que opcion <> 0
FinAlgoritmo
