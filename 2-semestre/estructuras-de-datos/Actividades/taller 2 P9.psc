// =========================================================
// FUNCIONES Y PROCEDIMIENTOS DE PILA (BASE 1)
// =========================================================

// Función para verificar si la pila está vacía (Tope = 0)
Funcion resultado <- Vacia(tope)
	Definir resultado Como Logico
	resultado <- (tope = 0)
FinFuncion

// Función para verificar si la pila está llena (Tope = n)
Funcion resultado <- Llena(tope, n)
	Definir resultado Como Logico
	resultado <- (tope = n)
FinFuncion

// Función para obtener el tamaño de la pila
Funcion resultado <- Tamano(tope)
	Definir resultado Como Entero
	resultado <- tope
FinFuncion

// Procedimiento para apilar un elemento
SubProceso Apilar(pila Por Referencia, elemento, tope Por Referencia, n)
	Si Llena(tope, n) = Falso Entonces
		tope <- tope + 1       // El tope siempre apunta al próximo espacio disponible (1 a n)
		pila[tope] <- elemento // El elemento se almacena en el índice 'tope'
		Escribir "Elemento apilado correctamente."
	Sino
		Escribir "No se puede apilar. La pila esta llena."
	FinSi
FinSubProceso

// Función para desapilar un elemento
Funcion elemento <- Desapilar(pila Por Referencia, tope Por Referencia)
	Definir elemento Como Cadena
	// El elemento a desapilar está en pila[tope]
	elemento <- pila[tope]
	pila[tope] <- "" // limpiar posicion (Opcional, pero buena practica)
	tope <- tope - 1 // Reducir el tope
FinFuncion

// Función para leer el tope de la pila sin desapilar
Funcion elemento <- LeerTope(pila, tope)
	Definir elemento Como Cadena
	// El tope es el índice del último elemento
	elemento <- pila[tope]
FinFuncion

// Procedimiento para mostrar la pila
SubProceso MostrarL(pila, tope)
	Definir i Como Entero
	Si Vacia(tope) = Verdadero Entonces
		Escribir "La pila esta vacia"
	Sino
		Escribir "Elementos en la pila (del tope hacia abajo):"
		// Recorrido de n hasta 1
		Para i <- tope Hasta 1 Con Paso -1 Hacer
			Escribir i, ". ", pila[i]
		FinPara
	FinSi
FinSubProceso

// =========================================================
// ALGORITMO PRINCIPAL (BASE 1)
// =========================================================
Algoritmo Problema_9_Pila_NUIP_Base_1
	Definir matriz Como Cadena
	Definir n Como Entero
	Definir pila Como Cadena
	Definir tope Como Entero
	Definir iniciales, cedula, nuip Como Cadena
	Definir i, j Como Entero
	Definir opcion Como Entero
	
	// Solicitar el tamaño de la matriz
	Escribir "Ingrese la cantidad de personas a almacenar (n):"
	Leer n
	
	// Dimensionar la matriz nx3 (Apellidos, Nombres, Cédulas) (Base 1)
	Dimension matriz[n,3]
	
	// Dimensionar la pila para los NUIP (Base 1)
	Dimension pila[n]
	tope <- 0 // Inicializar el tope de la pila (0 = vacío)
	
	// Llenar la matriz con los datos de las personas (Base 1)
	Para i <- 1 Hasta n Con Paso 1 Hacer
		Escribir "Persona ", i
		Escribir "Ingrese apellidos:"
		Leer matriz[i,1] // Columna 1
		Escribir "Ingrese nombres:"
		Leer matriz[i,2] // Columna 2
		
		// Generar cédula aleatoria (10 dígitos)
		cedula <- ""
		Para j <- 1 Hasta 10 Con Paso 1 Hacer // 10 dígitos
			cedula <- Concatenar(cedula, ConvertirATexto(Aleatorio(0,9)))
		FinPara
		matriz[i,3] <- cedula // Columna 3
		Escribir "Cedula generada: ", matriz[i,3]
		
		// Generar el NUIP (iniciales + 5 dígitos de la cédula)
		iniciales <- ""
		// Subcadena en PSeInt: SubCadena(cadena, indice_inicio, indice_fin) - USA BASE 1
		
		// Inicial del Nombre (Columna 2)
		Si Longitud(matriz[i,2]) > 0 Entonces
			iniciales <- iniciales + Subcadena(matriz[i,2],1,1) // Índice 1
		FinSi
		// Inicial del Apellido (Columna 1)
		Si Longitud(matriz[i,1]) > 0 Entonces
			iniciales <- iniciales + Subcadena(matriz[i,1],1,1) // Índice 1
		FinSi
		
		// 5 primeros dígitos de la cédula
		nuip <- iniciales + Subcadena(matriz[i,3],1,5) // De índice 1 al 5
		
		// Apilar el NUIP
		Apilar(pila, nuip, tope, n)
	FinPara
	
	// Menú de operaciones
	Repetir
		Escribir ""
		Escribir "MENU DE OPERACIONES (Pila de NUIP):"
		Escribir "1. Verificar si la pila esta vacia (Vacia)"
		Escribir "2. Verificar si la pila esta llena (Llena)"
		Escribir "3. Mostrar tamano de la pila (Tamano)"
		Escribir "4. Mostrar elementos de la pila (Mostrar)"
		Escribir "5. Apilar nuevo NUIP"
		Escribir "6. Desapilar un elemento"
		Escribir "7. Leer el tope de la pila (Leer ultimo)"
		Escribir "8. Salir"
		Leer opcion
		
		Segun opcion Hacer
			1:
				Si Vacia(tope) = Verdadero Entonces
					Escribir "La pila esta vacia"
				Sino
					Escribir "La pila no esta vacia"
				FinSi
			2:
				Si Llena(tope,n) = Verdadero Entonces
					Escribir "La pila esta llena"
				Sino
					Escribir "La pila no esta llena"
				FinSi
			3:
				Escribir "El tamano de la pila es: ", Tamano(tope)
			4:
				MostrarL(pila, tope)
			5:
				Si Llena(tope,n) = Falso Entonces
					Escribir "Ingrese el nuevo NUIP a apilar:"
					Leer nuip
					Apilar(pila, nuip, tope, n)
				Sino
					Escribir "La pila esta llena, no se puede apilar."
				FinSi
			6:
				Si Vacia(tope) = Falso Entonces
					nuip <- Desapilar(pila, tope)
					Escribir "Se ha desapilado: ", nuip
				Sino
					Escribir "No se puede desapilar. La pila esta vacia."
				FinSi
			7:
				Si Vacia(tope) = Falso Entonces
					Escribir "El elemento en el tope es: ", LeerTope(pila, tope)
				Sino
					Escribir "La pila esta vacia. No hay elemento en el tope."
				FinSi
			8:
				Escribir "Saliendo del programa..."
			De Otro Modo:
				Escribir "Opcion invalida. Intente nuevamente."
		FinSegun
	Hasta Que opcion = 8
FinAlgoritmo