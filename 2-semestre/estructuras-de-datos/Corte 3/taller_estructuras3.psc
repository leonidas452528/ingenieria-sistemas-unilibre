Proceso ArbolBinario_Con_Recorridos
	Dimensionar arbol[1000]
	Definir opcion, i, n Como Entero
	Definir nodo, buscar Como Caracter
	Definir continuar Como Logico
	continuar <- Verdadero
	
	// Inicializar árbol
	Para i <- 1 Hasta 999
		arbol[i] <- ""
	FinPara
	
	Mientras continuar Hacer
		Escribir ""
		Escribir "------ MENÚ ------"
		Escribir "1. Agregar nodos"
		Escribir "2. Buscar un nodo"
		Escribir "3. Imprimir árbol con niveles"
		Escribir "4. Recorrido In-Order"
		Escribir "5. Recorrido Pre-Order"
		Escribir "6. Recorrido Post-Order"
		Escribir "7. Recorrido BST (Pre-Order)"
		Escribir "8. Eliminar un nodo"
		Escribir "9. Salir"
		Escribir "Elige una opción:"
		Leer opcion
		
		Segun opcion Hacer
			1:
				Escribir "¿Cuántos nodos deseas ingresar?"
				Leer n
				Para i <- 1 Hasta n
					Escribir "Ingresa el nombre del nodo ", i, ":"
					Leer nodo
					InsertarNodo(arbol, nodo)
				FinPara
				
			2:
				Escribir "¿Qué nodo deseas buscar?"
				Leer buscar
				BuscarNodo(arbol, buscar)
				
			3:
				Escribir "Árbol con niveles:"
				ImprimirArbolConNivel(arbol)
				
			4:
				Escribir "Recorrido In-Order:"
				InOrder(arbol, 1)
				Escribir ""
				
			5:
				Escribir "Recorrido Pre-Order:"
				PreOrder(arbol, 1)
				Escribir ""
				
			6:
				Escribir "Recorrido Post-Order:"
				PostOrder(arbol, 1)
				Escribir ""
				
			7:
				Escribir "Recorrido BST:"
				BST(arbol, 1)
				Escribir ""
				
			8:
				Escribir "¿Qué nodo deseas eliminar?"
				Leer buscar
				EliminarNodo(arbol, 1, buscar)
	
			9:
				continuar <- Falso
				
			De Otro Modo:
				Escribir "Opción inválida."
		FinSegun
	FinMientras
FinProceso

Funcion band <- ExisteNodo(arbol, nodo) 
    Definir i Como Entero
	bandera <- Falso
    Para i <- 1 Hasta 999
        Si arbol[i] = nodo Entonces
            bandera <- Verdadero
        FinSi
    FinPara
	band <- bandera
FinFuncion

SubProceso InsertarNodo(arbol Por Referencia, nodo Por Valor)
	respuesta <- ExisteNodo(arbol, nodo)
    Si respuesta Entonces
        Escribir "El nodo ", nodo, " ya existe en el árbol. No se puede repetir."
    Sino
        Definir pos Como Entero
        Definir band Como Logico
        pos <- 1
        band <- Verdadero
        
        Mientras band Y pos <= 999
            Si arbol[pos] = "" Entonces
                arbol[pos] <- nodo
                band <- Falso
            Sino
                Si nodo < arbol[pos] Entonces
                    pos <- 2 * pos
                Sino
                    pos <- 2 * pos + 1
                FinSi
            FinSi
        FinMientras
    FinSi
FinSubProceso

SubProceso BuscarNodo(arbol Por Referencia, buscar Por Valor)
    Definir pos, comparaciones, nivel Como Entero
    comparaciones <- 0
    pos <- 1
    nivel <- 0
    Definir encontrado Como Logico
    encontrado <- Falso
	
    Mientras pos <= 999 Y arbol[pos] <> "" Y No encontrado
        comparaciones <- comparaciones + 1
        
        Si arbol[pos] = buscar Entonces
            Escribir "Nodo ", buscar, " encontrado en posición ", pos, " y nivel ", nivel
            Escribir "Número de comparaciones realizadas: ", comparaciones
            encontrado <- Verdadero
        Sino
            Si buscar < arbol[pos] Entonces
                pos <- 2 * pos
            Sino
                pos <- 2 * pos + 1
            FinSi
            nivel <- nivel + 1
        FinSi
    FinMientras
    
    Si No encontrado Entonces
        Escribir "Nodo ", buscar, " no encontrado."
        Escribir "Número de comparaciones realizadas: ", comparaciones
    FinSi
FinSubProceso

SubProceso ImprimirArbolConNivel(arbol Por Referencia)
    Definir i, j, nivel, max_nivel, temp_nivel, espacios, entre_nodos Como Entero
    Definir nodo Como Cadena
	
    // Calcular nivel máximo basado en índices usados en el arreglo
    max_nivel <- 0
    Para i <- 1 Hasta 999
        Si arbol[i] <> "" Entonces
            temp_nivel <- Trunc(Ln(i) / Ln(2))
            Si temp_nivel > max_nivel Entonces
                max_nivel <- temp_nivel
            FinSi
        FinSi
    FinPara
	
    nivel <- 0
    Mientras nivel <= max_nivel
		
        // Imprimir nivel
        Escribir "Nivel ", nivel, ":"
		
        // Calcular espacios iniciales para centrar el nivel
        espacios <- 2^(max_nivel - nivel) - 1
        entre_nodos <- 2^(max_nivel - nivel + 1) - 1
		
        // Imprimir espacios iniciales (doble espacio para mejor visual)
        Para j <- 1 Hasta espacios
            Escribir Sin Saltar "  "
        FinPara
		
        // Imprimir nodos del nivel
        Para i <- 2^nivel Hasta 2^(nivel + 1) - 1
            Si i <= 999 Entonces
                Si arbol[i] <> "" Entonces
                    nodo <- arbol[i]
                Sino
                    nodo <- "-"
                FinSi
				
                Escribir Sin Saltar nodo
				
                // Espacios entre nodos (excepto después del último nodo)
                Si i < 2^(nivel + 1) - 1 Entonces
                    Para j <- 1 Hasta entre_nodos
                        Escribir Sin Saltar "  "
                    FinPara
                FinSi
            FinSi
        FinPara
		
        Escribir "" // salto de línea
		
        nivel <- nivel + 1
    FinMientras
FinSubProceso



SubProceso EliminarNodo(arbol Por Referencia, pos, nodo Por Valor)
	Si pos > 999 O arbol[pos] = "" Entonces
		// No hacer nada
	FinSi
	
	Si arbol[pos] = nodo Entonces
		// Caso 1: Sin hijos
		Si (2*pos > 999 O arbol[2*pos] = "") Y (2*pos + 1 > 999 O arbol[2*pos + 1] = "") Entonces
			arbol[pos] <- ""
			
			// Caso 2: Un solo hijo izquierdo
		Sino 
			Si (2*pos + 1 > 999 O arbol[2*pos + 1] = "") Entonces
				arbol[pos] <- arbol[2*pos]
				EliminarNodo(arbol, 2*pos, arbol[2*pos])
				
				// Caso 3: Un solo hijo derecho
			Sino 
				Si (2*pos > 999 O arbol[2*pos] = "") Entonces
					arbol[pos] <- arbol[2*pos + 1]
					EliminarNodo(arbol, 2*pos + 1, arbol[2*pos + 1])
					
					// Caso 4: Dos hijos
				Sino
					// Encontrar el predecesor (máximo del subárbol izquierdo)
					Definir pred_pos Como Entero
					pred_pos <- 2 * pos
					Mientras 2 * pred_pos + 1 <= 999 Y arbol[2 * pred_pos + 1] <> ""
						pred_pos <- 2 * pred_pos + 1
					FinMientras
					
					arbol[pos] <- arbol[pred_pos]
					EliminarNodo(arbol, pred_pos, arbol[pred_pos])
				FinSi
				
			Finsi
		FinSi
		// Buscar recursivamente
		EliminarNodo(arbol, 2 * pos, nodo)
		EliminarNodo(arbol, 2 * pos + 1, nodo)
	Finsi
FinSubProceso

SubProceso InOrder(arbol Por Referencia, pos)
	Si pos <= 999 Y arbol[pos] <> "" Entonces
		InOrder(arbol, 2 * pos)
		Escribir Sin Saltar arbol[pos], " "
		InOrder(arbol, 2 * pos + 1)
	FinSi
FinSubProceso

SubProceso PreOrder(arbol Por Referencia, pos)
	Si pos <= 999 Y arbol[pos] <> "" Entonces
		Escribir Sin Saltar arbol[pos], " "
		PreOrder(arbol, 2 * pos)
		PreOrder(arbol, 2 * pos + 1)
	FinSi
FinSubProceso

SubProceso PostOrder(arbol Por Referencia, pos)
	Si pos <= 999 Y arbol[pos] <> "" Entonces
		PostOrder(arbol, 2 * pos)
		PostOrder(arbol, 2 * pos + 1)
		Escribir Sin Saltar arbol[pos], " "
	FinSi
FinSubProceso

SubProceso BST(arbol Por Referencia, rais)
	Dimensionar cola[1000]
	Definir frente, ultimo, actual, nivel_actual, nodos_en_nivel Como Entero
	Definir arbol_vacio Como Logico
	frente <- 1
	ultimo <- 1
	arbol_vacio <- Falso
	
	// Verificar si el árbol está vacío
	Si arbol[rais] = "" Entonces
		Escribir "El árbol está vacío. No hay nada que recorrer."
		arbol_vacio <- Verdadero
	FinSi
	
	Si arbol_vacio = Falso Entonces
		cola[ultimo] <- rais
		nivel_actual <- 1
		nodos_en_nivel <- 1
		
		Mientras frente <= ultimo Hacer
			Escribir "Nivel ", nivel_actual, ": ", Sin Saltar " "
			
			siguiente_nivel <- 0
			
			Para i <- 1 Hasta nodos_en_nivel Hacer
				actual <- cola[frente]
				frente <- frente + 1
				
				Escribir Sin Saltar arbol[actual], " "
				
				// Hijo izquierdo
				Si 2 * actual <= 999 Y arbol[2 * actual] <> "" Entonces
					ultimo <- ultimo + 1
					cola[ultimo] <- 2 * actual
					siguiente_nivel <- siguiente_nivel + 1
				FinSi
				
				// Hijo derecho
				Si 2 * actual + 1 <= 999 Y arbol[2 * actual + 1] <> "" Entonces
					ultimo <- ultimo + 1
					cola[ultimo] <- 2 * actual + 1
					siguiente_nivel <- siguiente_nivel + 1
				FinSi
			FinPara
			
			Escribir ""
			nivel_actual <- nivel_actual + 1
			nodos_en_nivel <- siguiente_nivel
		FinMientras
	FinSi
FinSubProceso
