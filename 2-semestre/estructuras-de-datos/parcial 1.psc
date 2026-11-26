Algoritmo principal
	// Definición de variables
	Definir matriz_notas Como Entero;
	Definir materias Como Caracter;
	Definir notas Como Caracter;
	Definir opcion Como Entero;
	
	// Dimensionar arreglos
	Dimension matriz_notas[9, 6];
	Dimension materias[6]; // Se usa un índice 1-basado
	Dimension notas[6]; // Se usa un índice 1-basado
	
	// Asignación de valores a los arreglos
	materias[1] <- "Calculo";
	materias[2] <- "Sistemas";
	materias[3] <- "Fisica";
	materias[4] <- "Investigacion";
	materias[5] <- "Electronica";
	materias[6] <- "Programacion";
	
	notas[1] <- "Reprobado";
	notas[2] <- "Deficiente";
	notas[3] <- "Regular";
	notas[4] <- "Bueno";
	notas[5] <- "Excelente";
	
	// Rellenar la matriz de notas con valores aleatorios
	Para i <- 1 Hasta 9 Con Paso 1 Hacer
		Para j <- 1 Hasta 6 Con Paso 1 Hacer
			matriz_notas[i, j] <- Aleatorio(1, 5);
		FinPara
	FinPara
	
	// Bucle principal del menú
	Repetir
		Escribir "";
		Escribir "Manejo de notas de estudiantes.";
		Escribir "----------------------------------------------";
		Escribir "1. Asignacion de materias.";
		Escribir "2. Consulta de notas.";
		Escribir "3. Tabla de notas.";
		Escribir "4. Reporte de notas.";
		Escribir "5. Salir";
		Escribir "Digite una opción: ";
		Leer opcion;
		
		Segun opcion Hacer
			1: 
				opc1(matriz_notas, materias);
			2: 
				opc2(matriz_notas, materias, notas);
			3: 
				opc3(matriz_notas, materias, notas);
			4: 
				opc4(matriz_notas);
			5: 
				Escribir "Saliendo...";
			De Otro Modo:
				Escribir "Digite una opción válida.";
		FinSegun
	Hasta Que opcion = 5
FinAlgoritmo

//### **Funciones (SubProcesos) en PSeInt**

//#### **`opc1`**
//```pseint
SubProceso opc1(matriz_notas, materias)
	// Imprimir nombres de materias
	Para i <- 1 Hasta 6 Con Paso 1 Hacer
		Escribir materias[i], " ", Sin Saltar;
	FinPara
	Escribir "";
	
	// Imprimir valores de la matriz
	Para i <- 1 Hasta 9 Con Paso 1 Hacer
		Para j <- 1 Hasta 6 Con Paso 1 Hacer
			Escribir matriz_notas[i, j], " ", Sin Saltar;
		FinPara
		Escribir "";
	FinPara
	Escribir "-------------------------------------------------------------------------------";
FinSubProceso

SubProceso opc2(matriz, materias, notas_texto)
	Definir estudiante, materia Como Entero;
	
	Escribir "Ingrese el numero del estudiante el cual desea consultar su nota (1-9): ";
	Leer estudiante;
	Escribir "Ingrese el numero de la materia que desea ver (1-6): ";
	Leer materia;
	
	Escribir "Datos del estudiante #", estudiante, ": ";
	Escribir "Materia a consultar: ", materias[materia];
	
	// Acceder al valor de la matriz
	Escribir "Nota definitiva: ", matriz[estudiante, materia], ", ", notas_texto[matriz[estudiante, materia]], ".";
	Escribir "";
FinSubProceso

SubProceso opc3(matriz, materias, notas_texto)
	Definir nota_valor Como Entero;
	
	Escribir "Reporte de notas: ";
	
	Para i <- 1 Hasta 9 Con Paso 1 Hacer
		Escribir "Estudiante #", i, ": ";
		Para j <- 1 Hasta 6 Con Paso 1 Hacer
			Escribir "Materia: ", materias[j];
			nota_valor <- matriz[i, j];
			Escribir "Nota definitiva: ", notas_texto[nota_valor];
		FinPara
		Escribir "-------------------------------------------------";
	FinPara
	Escribir "";
FinSubProceso

SubProceso opc4(matriz_externa)
	Definir promedio_estudiantes, suma Como Real;
	Definir i, j, nota_max, estudiante_max, nota_low, estudiante_low Como Entero;
	
	Dimension promedio_estudiantes[9];
	
	// Calcular el promedio de cada estudiante
	Para i <- 1 Hasta 9 Con Paso 1 Hacer
		suma <- 0;
		Para j <- 1 Hasta 6 Con Paso 1 Hacer
			suma <- suma + matriz_externa[i, j];
		FinPara
		promedio_estudiantes[i] <- Redon(suma / 6);
	FinPara
	
	// Encontrar el promedio más alto y más bajo
	nota_max <- promedio_estudiantes[1];
	estudiante_max <- 1;
	nota_low <- promedio_estudiantes[1];
	estudiante_low <- 1;
	
	Para i <- 1 Hasta 9 Con Paso 1 Hacer
		Si promedio_estudiantes[i] > nota_max Entonces
			nota_max <- promedio_estudiantes[i];
			estudiante_max <- i;
		FinSi
		Si promedio_estudiantes[i] < nota_low Entonces
			nota_low <- promedio_estudiantes[i];
			estudiante_low <- i;
		FinSi
	FinPara
	
	Escribir "El estudiante que mayor promedio tuvo: ";
	Escribir "Estudiante #", estudiante_max, ", con un promedio de ", nota_max;
	Escribir "";
	Escribir "El estudiante que menor promedio tuvo: ";
	Escribir "Estudiante #", estudiante_low, ", con un promedio de ", nota_low;
	Escribir "";
FinSubProceso
