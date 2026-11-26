// =========================================================
// FUNCIONES Y SUBPROCESOS DE COLA (DEFINICIONES FUERA DEL ALGORITMO)
// La cola se simula con vector y reacomodo (desplazamiento).
// =========================================================

// Funcion: Verifica si la cola esta vacia (frente > final) [Problema 11b: Vacía]
Funcion res_vacia <- ColaVacia(frente, final)
    Definir res_vacia Como Logico
    res_vacia <- (frente > final)
FinFuncion

// Funcion: Verifica si la cola esta llena (final == TAM_MAX) [Problema 11b: Llena]
Funcion res_llena <- ColaLlena(final, tam_max)
    Definir res_llena Como Logico
    res_llena <- (final = tam_max)
FinFuncion

// Funcion: Regresa numero de elementos [Problema 11b: Tamaño]
Funcion tam_cola <- Tamano(frente, final)
    Definir tam_cola Como Entero
    Si ColaVacia(frente, final) Entonces
        tam_cola <- 0
    Sino
        tam_cola <- final - frente + 1
    FinSi
FinFuncion

// SubProceso: Asignacion de Turno de Pedido (Opción 1: Encolar)
SubProceso Encolar(c_ced Por Referencia, c_turn Por Referencia, frente Por Referencia, final Por Referencia, n_turn Por Referencia, tam_max)
    Definir cedula_nueva Como Cadena
    
    Si ColaLlena(final, tam_max) Entonces
        Escribir "Error: La cola de pedidos esta llena (Max: ", tam_max, ")."
    Sino
        Escribir Sin Saltar "Ingrese la cedula del cliente: "
        Leer cedula_nueva
        
        n_turn <- n_turn + 1
        final <- final + 1
        
        c_ced[final] <- cedula_nueva
        c_turn[final] <- n_turn
        
        Escribir "Turno ASIGNADO: #", n_turn, " | Cedula: ", cedula_nueva
    FinSi
FinSubProceso

// SubProceso: Despacho de Pedidos (Opción 3: Desencolar y Reacomodar)
SubProceso Desencolar(c_ced Por Referencia, c_turn Por Referencia, frente Por Referencia, final Por Referencia)
    Definir i, turno_atendido Como Entero
    Definir cedula_atendida Como Cadena
    
    Si ColaVacia(frente, final) Entonces
        Escribir "Error: No hay pedidos pendientes por despachar."
    Sino
        // 1. Obtener el elemento a despachar (índice 1)
        turno_atendido <- c_turn[frente]
        cedula_atendida <- c_ced[frente]
        
        Escribir "--- Despacho de Pedido Atendido ---"
        Escribir "Turno: #", turno_atendido, " | Cedula: ", cedula_atendida
        
        // 2. Desplazar los elementos restantes a la izquierda (Reacomodar)
        Para i <- frente Hasta final - 1 Con Paso 1 Hacer
            c_ced[i] <- c_ced[i + 1]
            c_turn[i] <- c_turn[i + 1]
        FinPara
        
        // 3. Ajustar el puntero final
        final <- final - 1
        
        // 4. Si la cola se vacia, resetear el frente
        Si final = 0 Entonces
            frente <- 1
        FinSi
	FinSi
FinSubProceso

// SubProceso: Muestra el listado de clientes pendientes (Opción 2: Reporte de Pedidos)
SubProceso ReportePedidos(c_ced, c_turn, frente, final)
    Definir i Como Entero
    
    Escribir "--- Listado de Clientes Pendientes ---"
    Si ColaVacia(frente, final) Entonces
        Escribir "No hay clientes pendientes."
    Sino
        Escribir "Turno | Cedula"
        Escribir "--------------------"
        Para i <- frente Hasta final Con Paso 1 Hacer
            Escribir c_turn[i], " | ", c_ced[i]
        FinPara
    FinSi
FinSubProceso

// SubProceso: Leer ultimo (Peek) [Problema 11b: Peek]
SubProceso Peek(c_ced, c_turn, final, frente)
    Si ColaVacia(frente, final) Entonces
        Escribir "Error: La cola esta vacia."
    Sino
        Escribir "Ultimo elemento en la cola (Final):"
        Escribir "Turno: ", c_turn[final], " | Cedula: ", c_ced[final]
    FinSi
FinSubProceso

// =========================================================
// ALGORITMO PRINCIPAL
// =========================================================
Algoritmo Problema_11_Cola_Ferreteria
    // Definicion de constantes y variables
    Definir TAM_MAX Como Entero
	TAM_MAX <- 50
    
    // Estructura de la Cola (Base 1)
    Dimension cola_cedula[TAM_MAX]
    Dimension cola_turno[TAM_MAX]
    Definir frente, final, num_turno_actual, opciones Como Entero
    
    // --- Inicializacion ---
    frente <- 1
    final <- 0
    num_turno_actual <- 0
    
    // --- Menú Principal ---
    Repetir
        Escribir ""
        Escribir "--- Administracion de Cola de Turnos (Ferreteria) ---"
        Escribir "1. Asignacion de Turno (Opción 1)"
        Escribir "2. Reporte de Pedidos Pendientes (Opción 2)"
        Escribir "3. Despacho de Pedidos (Opción 3)"
        Escribir "4. Mostrar Tamano (11b: Tamaño)"
        Escribir "5. Leer Ultimo Elemento (11b: Peek)"
        Escribir "6. Verificar Vacia (11b) / Llena (11b)"
        Escribir "0. Salir"
        Escribir "Ingrese su opcion:"
        Leer opciones
        
        Segun opciones Hacer
            1: // Asignacion de Turno
                Encolar(cola_cedula, cola_turno, frente, final, num_turno_actual, TAM_MAX)
            2: // Reporte de Pedidos
                ReportePedidos(cola_cedula, cola_turno, frente, final)
            3: // Despacho de Pedidos
                Desencolar(cola_cedula, cola_turno, frente, final)
            4: // Mostrar Tamaño
                Escribir "El tamano de la cola es: ", Tamano(frente, final)
            5: // Leer Ultimo (Peek)
                Peek(cola_cedula, cola_turno, final, frente)
            6: // Verificar Vacia / Llena
                Si ColaVacia(frente, final) Entonces
                    Escribir "La cola SI esta vacia."
                Sino
					Si ColaLlena(final, TAM_MAX) Entonces
						Escribir "La cola SI esta llena."
					Sino
						Escribir "La cola NO esta vacia ni llena."
					FinSi
				FinSi
				
			0:
				Escribir "Fin del programa."
			De Otro Modo:
				Escribir "Opcion no valida."
		FinSegun
		
	Mientras Que opciones <> 0
	
FinAlgoritmo