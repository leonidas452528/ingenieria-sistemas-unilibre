// =========================================================
// SUBPROCESOS DE LA COLA (DEFINICIONES FUERA DEL ALGORITMO)
// =========================================================

// Crear: Inicializa la cola vacía
SubProceso Crear(frente Por Referencia, final Por Referencia)
    frente <- 1
    final <- 0
    Escribir "Cola de Cine creada y vacia."
FinSubProceso

// Vacía: Devuelve cierto si la cola está sin personas
SubProceso VerificarVacia(frente, final, estado_vacio Por Referencia)
    estado_vacio <- (frente > final)
    Si estado_vacio Entonces
        Escribir "Estado: La cola SI esta vacia."
    Sino
        Escribir "Estado: La cola NO esta vacia."
    FinSi
FinSubProceso

// Llena: Devuelve cierto si la cola está llena
SubProceso VerificarLlena(final, tam_max, estado_llena Por Referencia)
    estado_llena <- (final = tam_max)
    Si estado_llena Entonces
        Escribir "Estado: La cola SI esta llena (Max: ", tam_max, ")."
    Sino
        Escribir "Estado: La cola NO esta llena."
    FinSi
FinSubProceso

// Tamaño: Muestra el número de personas de la cola
SubProceso Tamano(frente, final)
    Definir tam_cola Como Entero
    Definir esta_vacia Como Logico
    
    VerificarVacia(frente, final, esta_vacia)
    
    Si esta_vacia Entonces
        tam_cola <- 0
    Sino
        tam_cola <- final - frente + 1
    FinSi
    
    Escribir "Tamano de la cola: ", tam_cola
FinSubProceso

// Encolar: Añadir el nombre de una persona al final de la cola
SubProceso Encolar(c Por Referencia, frente Por Referencia, final Por Referencia, tam_max)
    Definir nombre_persona Como Cadena
    Definir esta_llena Como Logico
    
    VerificarLlena(final, tam_max, esta_llena)
    
    Si No esta_llena Entonces
        Escribir Sin Saltar "Ingrese el nombre de la persona: "
        Leer nombre_persona
        
        final <- final + 1
        c[final] <- nombre_persona
        
        Escribir "Persona ", nombre_persona, " encolada correctamente."
    Sino
        Escribir "No se puede encolar. La cola esta llena."
    FinSi
FinSubProceso

// Desencolar: Atender y retirar la primera persona y reacomodar
SubProceso Desencolar(c Por Referencia, frente Por Referencia, final Por Referencia, nombre_retirado Por Referencia)
    Definir i Como Entero
    Definir esta_vacia Como Logico
    
    VerificarVacia(frente, final, esta_vacia)
    
    Si esta_vacia Entonces
        Escribir "Error: La cola esta vacia. No se puede desencolar."
        nombre_retirado <- ""
    Sino
        nombre_retirado <- c[frente]
        Para i <- frente Hasta final - 1 Con Paso 1 Hacer
            c[i] <- c[i + 1]
        FinPara
        final <- final - 1
        Si final = 0 Entonces
            frente <- 1
        FinSi
        Escribir "Persona desencolada: ", nombre_retirado
    FinSi
FinSubProceso

// Mostrar: Muestra los nombres en la cola
SubProceso MostrarL(c, frente, final)
    Definir i Como Entero
    Definir esta_vacia Como Logico
    
    VerificarVacia(frente, final, esta_vacia)
    
    Si No esta_vacia Entonces
        Escribir "--- Personas en la Cola (Frente -> Final) ---"
        Para i <- frente Hasta final Con Paso 1 Hacer
            Escribir "Posicion ", i - frente + 1, ": ", c[i]
        FinPara
    FinSi
FinSubProceso

// Inicializa los asientos del cine (50 reservados aleatorios)
SubProceso InicializarAsientos(m Por Referencia, filas, cols)
    Definir i, j, k, fila_rand, col_rand Como Entero
    
    Para i <- 1 Hasta filas Con Paso 1 Hacer
        Para j <- 1 Hasta cols Con Paso 1 Hacer
            m[i, j] <- "vacio"
        FinPara
    FinPara
    
    k <- 0
    Mientras k < 50 Hacer
        fila_rand <- Aleatorio(1, filas)
        col_rand <- Aleatorio(1, cols)
        Si m[fila_rand, col_rand] = "vacio" Entonces
            m[fila_rand, col_rand] <- "reservado"
            k <- k + 1
        FinSi
    FinMientras
    
    Escribir "Matriz de asientos inicializada. 50 asientos marcados como: ",reservado,"."
FinSubProceso

// Asignar: Atiende a cada persona y le asigna un asiento vacío
SubProceso AsignarPuesto(c Por Referencia, frente Por Referencia, final Por Referencia, m Por Referencia, filas, cols)
    Definir nombre_persona Como Cadena
    Definir i, j Como Entero
    Definir encontrado, esta_vacia, asientos_llenos Como Logico
    
    VerificarVacia(frente, final, esta_vacia)
    
    Si esta_vacia Entonces
        Escribir "No hay personas en la cola para asignar asientos."
    Sino
        Escribir "--- INICIO DE ASIGNACION DE PUESTOS ---"
        asientos_llenos <- Falso
        
        Mientras No esta_vacia Y No asientos_llenos Hacer
            nombre_persona <- c[frente]
            encontrado <- Falso
            
            Para i <- 1 Hasta filas Hacer
                Para j <- 1 Hasta cols Hacer
                    Si m[i, j] = "vacio" Entonces
                        m[i, j] <- nombre_persona
                        Escribir "Puesto Asignado a: ", nombre_persona
                        Escribir "Ubicacion: Fila ", i, ", Columna ", j
                        Desencolar(c, frente, final, nombre_persona)
                        encontrado <- Verdadero
                        i <- filas + 1
                        j <- cols + 1
                    FinSi
                FinPara
            FinPara
            
            Si No encontrado Entonces
                Escribir "AVISO: No quedan asientos ",vacio," disponibles. Finalizando asignacion."
                asientos_llenos <- Verdadero
            FinSi
            
            VerificarVacia(frente, final, esta_vacia)
        FinMientras
        
        Escribir "Proceso de asignacion de asientos completado."
    FinSi
FinSubProceso

// =========================================================
// ALGORITMO PRINCIPAL
// =========================================================
Algoritmo Problema_14_Cola_Cine
	// --- CONSTANTES Y ESTRUCTURAS ---
	Definir FILAS_CINE, COLS_CINE, TOTAL_ASIENTOS, TAM_COLA Como Entero
	FILAS_CINE <- 8
	COLS_CINE <- 15
	TOTAL_ASIENTOS <- FILAS_CINE * COLS_CINE
	TAM_COLA <- 120
	
    Dimension cola_nombres[TAM_COLA]
    Dimension matriz_asientos[FILAS_CINE, COLS_CINE]
    
    Definir frente, final, opcion Como Entero
    Definir estado_vacio, estado_llena Como Logico
    Definir nombre_retirado Como Cadena
	
    Crear(frente, final)
    InicializarAsientos(matriz_asientos, FILAS_CINE, COLS_CINE)
    
    Repetir
        Escribir ""
        Escribir "--- Administracion de Cola de Cine ---"
        Escribir "1. Crear cola vacia"
        Escribir "2. Encolar (Anadir persona)"
        Escribir "3. Desencolar (Atender y retirar)"
        Escribir "4. Mostrar personas en la Cola"
        Escribir "5. Mostrar Tamano / Vacia / Llena"
        Escribir "6. Asignar Puestos (Atender toda la cola)"
        Escribir "9. Fin del programa"
        Escribir Sin Saltar "Ingrese su opcion: "
        Leer opcion
        
        Segun opcion Hacer
            1:
                Crear(frente, final)
            2:
                Encolar(cola_nombres, frente, final, TAM_COLA)
            3:
                Desencolar(cola_nombres, frente, final, nombre_retirado)
            4:
                MostrarL(cola_nombres, frente, final)
            5:
                Tamano(frente, final)
                VerificarVacia(frente, final, estado_vacio)
                VerificarLlena(final, TAM_COLA, estado_llena)
            6:
                AsignarPuesto(cola_nombres, frente, final, matriz_asientos, FILAS_CINE, COLS_CINE)
            9:
                Escribir "Fin del programa."
            De Otro Modo:
                Escribir "Opcion no valida. Intente nuevamente."
        FinSegun
    Mientras Que opcion <> 9
FinAlgoritmo
