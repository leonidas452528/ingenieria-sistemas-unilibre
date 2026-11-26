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
		Escribir "7. Salir"
		Escribir "8. Eliminar un nodo"
		Escribir "9. Recorrido DFS (Pre-Order)"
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
				continuar <- Falso
				
			8:
				Escribir "¿Qué nodo deseas eliminar?"
				Leer buscar
				EliminarNodo(arbol, 1, buscar)
				
			9:
				Escribir "Recorrido DFS (Pre-Order):"
				DFS(arbol, 1)
				Escribir ""
				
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

SubProceso InsertarNodo(arbol Por Referencia, nodo)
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

SubProceso BuscarNodo(arbol, buscar)
    Definir pos, comparaciones, nivel Como Entero
    comparaciones <- 0
    pos <- 1
    nivel <- 0
	
    Mientras pos <= 999 Y arbol[pos] <> ""
        comparaciones <- comparaciones + 1
        
        Si arbol[pos] = buscar Entonces
            Escribir "Nodo ", buscar, " encontrado en posición ", pos, " y nivel ", nivel
            Escribir "Número de comparaciones realizadas: ", comparaciones
        FinSi
        
        Si buscar < arbol[pos] Entonces
            pos <- 2 * pos
        Sino
            pos <- 2 * pos + 1
        FinSi
        
        nivel <- nivel + 1
    FinMientras
    
    Escribir "Nodo ", buscar, " no encontrado."
    Escribir "Número de comparaciones realizadas: ", comparaciones
FinSubProceso

SubProceso ImprimirArbolConNivel(arbol Por Referencia)
	Definir i, j, nivel, max_nivel, temp_nivel, espacios, entre_nodos Como Entero
	Definir nodo Como Cadena
	
	// Calcular nivel máximo
	max_nivel <- 0
	Para i <- 1 Hasta 1000
		Si arbol[i] <> "" Entonces
			temp_nivel <- Trunc(Ln(i) / Ln(2))
			Si temp_nivel > max_nivel Entonces
				max_nivel <- temp_nivel
			FinSi
		FinSi
	FinPara
	
	nivel <- 0
	Mientras nivel <= max_nivel
		Escribir "Nivel ", nivel, ":"
		
		// Espacios iniciales y entre nodos (mayores al principio, menores al final)
		espacios <- 2^(max_nivel - nivel + 1)
		entre_nodos <- 2^(max_nivel - nivel + 2)
		
		// Espacios antes del primer nodo
		Para j <- 1 Hasta espacios
			Escribir Sin Saltar " "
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
			FinSi
			
			// Espacios entre nodos
			Para j <- 1 Hasta entre_nodos
				Escribir Sin Saltar " "
			FinPara
		FinPara
		
		Escribir ""
		
		// Dibujar ramas si hay otro nivel
		Si nivel < max_nivel Entonces
			// Espacio inicial antes de la primera rama
			Para j <- 1 Hasta espacios - 1
				Escribir Sin Saltar " "
			FinPara
			
			// Dibujar conexiones / y \
			Para i <- 2^nivel Hasta 2^(nivel + 1) - 1
				Si i <= 999 Entonces
					// Rama izquierda
					Si arbol[i] <> "" Y 2 * i <= 999 Y arbol[2 * i] <> "" Entonces
						Escribir Sin Saltar "/"
					Sino
						Escribir Sin Saltar " "
					FinSi
					
					// Espacio entre / y \
					Para j <- 1 Hasta entre_nodos - 2
						Escribir Sin Saltar " "
					FinPara
					
					// Rama derecha
					Si arbol[i] <> "" Y 2 * i + 1 <= 999 Y arbol[2 * i + 1] <> "" Entonces
						Escribir Sin Saltar "\"
					Sino
						Escribir Sin Saltar " "
					FinSi
				FinSi
				
				// Espacios entre nodos
				Para j <- 1 Hasta 2
					Escribir Sin Saltar " "
				FinPara
			FinPara
			
			Escribir ""
		FinSi
		
		nivel <- nivel + 1
	FinMientras
FinSubProceso

SubProceso EliminarNodo(arbol Por Referencia, pos, nodo)
	Si pos > 999 O arbol[pos] = "" Entonces
		// No hacer nada
		Escribir ""
	Sino
		Si arbol[pos] = nodo Entonces
			// Borrar todo el subárbol
			EliminarSubarbol(arbol, pos)
			Escribir "Nodo y su subárbol eliminados."
		Sino
			EliminarNodo(arbol, 2 * pos, nodo)
			EliminarNodo(arbol, 2 * pos + 1, nodo)
		FinSi
	FinSi
FinSubProceso

SubProceso EliminarSubarbol(arbol Por Referencia, pos)
	Si pos <= 999 Entonces
		EliminarSubarbol(arbol, 2 * pos)
		EliminarSubarbol(arbol, 2 * pos + 1)
		arbol[pos] <- ""
	FinSi
FinSubProceso

SubProceso InOrder(arbol, pos)
	Si pos <= 999 Y arbol[pos] <> "" Entonces
		InOrder(arbol, 2 * pos)
		Escribir Sin Saltar arbol[pos], " "
		InOrder(arbol, 2 * pos + 1)
	FinSi
FinSubProceso

SubProceso PreOrder(arbol, pos)
	Si pos <= 99 Y arbol[pos] <> "" Entonces
		Escribir Sin Saltar arbol[pos], " "
		PreOrder(arbol, 2 * pos)
		PreOrder(arbol, 2 * pos + 1)
	FinSi
FinSubProceso

SubProceso PostOrder(arbol, pos)
	Si pos <= 99 Y arbol[pos] <> "" Entonces
		PostOrder(arbol, 2 * pos)
		PostOrder(arbol, 2 * pos + 1)
		Escribir Sin Saltar arbol[pos], " "
	FinSi
FinSubProceso

SubProceso DFS(arbol, pos)
	// Igual al recorrido pre-order
	Si pos <= 99 Y arbol[pos] <> "" Entonces
		Escribir Sin Saltar arbol[pos], " "
		DFS(arbol, 2 * pos)
		DFS(arbol, 2 * pos + 1)
	FinSi
FinSubProceso