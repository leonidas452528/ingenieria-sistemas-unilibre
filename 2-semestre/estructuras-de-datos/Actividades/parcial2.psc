Algoritmo principal
	// opc = variable para seleccionar una de las opciones del menu (1-5).
	// n = la cantidad de cedulas que se van a ingresar
	// band = Bandera para poder salir del ciclo
	// cola_pacientes_prioritario cola donde se almacenan los pacientes que cumplen las sig. caracteristicas:
	// Discapacitados, embarazadas, personas adultas mayores.
	// cola_pacientes_regular cola donde se almacenan los pacientes regulares.
	Definir opc, cola_pacientes_prioritario, cola_pacientes_regular Como Entero
	band <- Verdadero
	cant_prio <- 0
	cant_reg <- 0
	Mientras band Hacer // para saber cuantos pacientes se han registrado en cada cola.
		Escribir 'Gestion de atencion de pacientes en una EPS.'
		Escribir ' '
		Escribir ' '
		Escribir '1.Asignacion de turnos a pacientes.'
		Escribir ' '
		Escribir '2.Atencion y reporte de pacientes.'
		Escribir ' '
		Escribir '3.Ordenar pacientes a atender por cedula.'
		Escribir ' '
		Escribir '4.Busqueda de pacientes.'
		Escribir ' '
		Escribir '5.Salir.'
		Escribir ' '
		Escribir 'Digite una opcion: '
		Leer opc
		Según opc Hacer
	1:
		Si cant_prio=0 Y cant_reg=0 Entonces
			Escribir '¿Cuantos pacientes van a ingresar?: '
			Leer n
			Dimensionar cola_pacientes_prioritario(n,3), cola_pacientes_regular(n,3)
			anadir_turnos(cola_pacientes_prioritario,cola_pacientes_regular,cant_prio,cant_reg,n)
			Escribir ' '
		SiNo
			Escribir 'Error. Ya se estan usando las colas, ejecute otra opcion.'
		FinSi
	2:
		atender_pacientes(cola_pacientes_prioritario,cola_pacientes_regular,cant_prio,cant_reg)
	3:	
		Definir res Como Entero
		Dimensionar res(n,3)
		Si cant_prio>0 Y cant_reg>0 Entonces
			ordenar_por_cedula(cola_pacientes_prioritario,cola_pacientes_regular,cant_prio,cant_reg,res)
		SiNo
			Escribir 'Primero debe ejecutar la opcion 1 para asignar turnos de los pacientes.'
		FinSi
	4:
		Escribir 'Digite la cedula del paciente a usar: '
		Leer cedula
		busqueda_paciente(res,cedula,n)
	5:
		Escribir 'Saliendo del programa'
		band <- Falso
FinSegún
FinMientras
FinAlgoritmo

// Funcion para llenar las colas con pacientes.
Función anadir_turnos(cola_pacientes_prioritario Por Referencia,cola_pacientes_regular Por Referencia,cant_prio Por Referencia,cant_reg Por Referencia,n)
	Escribir 'Funcion para añadir turno a los pacientes. '
	aux <- n
	Escribir '' // variable auxiliar, residuo de las n cedulas para añadir despues los turnos de los pacientes regulares
	// ciclo para guardar pacientes prioritarios
	Para i<-0 Hasta aux-1-cant_prio Con Paso 1 Hacer
		cedula_paciente <- Aleatorio(1000,9999)
		tipo_paciente <- Aleatorio(1,2)
		turno <- i+1 // tipo de paciente: 1.Prioritario, 2.Regular.
		Si tipo_paciente=1 Entonces
			cant_prio <- cant_prio+1
			n <- n-cant_prio
			cola_pacientes_prioritario[cant_prio-1,0]<-cedula_paciente
			cola_pacientes_prioritario[cant_prio-1,1]<-tipo_paciente
			cola_pacientes_prioritario[cant_prio-1,2]<-turno
		SiNo
			Si tipo_paciente==2 Entonces
				cant_reg <- cant_reg+1
				Para j<-0 Hasta aux Con Paso 1 Hacer
					cola_pacientes_regular[cant_reg-1,0]<-cedula_paciente
					cola_pacientes_regular[cant_reg-1,1]<-tipo_paciente
					cola_pacientes_regular[cant_reg-1,2]<-turno
				FinPara
			FinSi
		FinSi
	FinPara
	Escribir 'Total pacientes prioritarios : ', cant_prio
	Si cant_prio>0 Entonces
		Para i<-0 Hasta cant_prio-1 Hacer
			Para j<-0 Hasta 2 Hacer
				Escribir cola_pacientes_prioritario[i,j], ' 'Sin Saltar
			FinPara
			Escribir ''
		FinPara
	SiNo
		Escribir 'No hay pacientes prioritarios para atender.'
		Escribir ''
	FinSi
	Escribir 'Total pacientes regulares: ', cant_reg
	Si cant_reg>0 Entonces
		Para i<-0 Hasta cant_reg-1 Hacer
			Para j<-0 Hasta 2 Hacer
				Escribir cola_pacientes_regular[i,j], ' 'Sin Saltar
			FinPara
			Escribir ''
		FinPara
	SiNo
		Escribir 'No hay pacientes regulares para atender.'
		Escribir ''
	FinSi
FinFunción

Función atender_pacientes(cola_pacientes_prioritario Por Referencia,cola_pacientes_regular Por Referencia,cant_prio Por Referencia,cant_reg Por Referencia)
	Definir atender_pacientes_prio, atender_pacientes_reg Como Entero
	Si cant_prio=0 Entonces
		Escribir 'No hay pacientes prioritarios para atender.'
	SiNo
		Dimensionar atender_pacientes_prio(1,3)
		// Extraemos el primer paciente prioritario a atender
		Para i<-0 Hasta 0 Hacer // variable que va almacenar los datos del primer paciente prioritario para atender.
			Para j<-0 Hasta 2 Con Paso 1 Hacer
				atender_pacientes_prio[i,j]<-cola_pacientes_prioritario[i,j]
			FinPara
		FinPara
		Escribir 'Se despacho el paciente prioritario con cedula: ', atender_pacientes_prio[0,0], ' Turno: ', atender_pacientes_prio[0,2]
		cant_prio <- cant_prio-1
		// Actualizamos la lista de pacientes prioritarios
		Para i<-0 Hasta cant_prio-1 Hacer // restamos el paciente atendido
			Para j<-0 Hasta 2 Hacer
				cola_pacientes_prioritario[i,j]<-cola_pacientes_prioritario[i+1,j]
			FinPara
		FinPara
		Escribir 'Pacientes prioritarios restantes: '
		Para i<-0 Hasta cant_prio-1 Hacer
			Para j<-0 Hasta 2 Hacer
				Escribir cola_pacientes_prioritario[i,j], ' 'Sin Saltar
			FinPara
			Escribir ''
		FinPara
	FinSi
	Si cant_reg=0 Entonces
		Escribir 'No hay pacientes regulares para atender.'
	SiNo
		Dimensionar atender_pacientes_reg(1,3)
		// Extraemos el primer paciente prioritario a atender
		Para i<-0 Hasta 0 Hacer // variable que va almacenar los datos del primer paciente prioritario para atender.
			Para j<-0 Hasta 2 Con Paso 1 Hacer
				atender_pacientes_reg[i,j]<-cola_pacientes_regular[i,j]
			FinPara
		FinPara
		Escribir 'Se despacho el paciente regular con cedula: ', atender_pacientes_reg[0,0], ' Turno: ', atender_pacientes_reg[0,2]
		cant_reg <- cant_reg-1
		// Actualizamos la lista de pacientes prioritarios
		Para i<-0 Hasta cant_reg-1 Hacer // restamos el paciente atendido
			Para j<-0 Hasta 2 Hacer
				cola_pacientes_regular[i,j]<-cola_pacientes_regular[i+1,j]
			FinPara
		FinPara
		Escribir 'Pacientes regulares restantes: '
		Para i<-0 Hasta cant_reg-1 Hacer
			Para j<-0 Hasta 2 Hacer
				Escribir cola_pacientes_regular[i,j], ' 'Sin Saltar
			FinPara
			Escribir ''
		FinPara
	FinSi
FinFunción

Función ordenar_por_cedula(cola_pacientes_prioritario,cola_pacientes_regular,cant_prio,cant_reg,res Por Referencia)
	Definir total, i, j, k, v, s Como Entero
	Definir clave0, clave1, clave2 Como Entero
	total <- cant_prio+cant_reg
	// Añadimos primero los pacientes prioritarios
	Para i<-0 Hasta cant_prio-1 Hacer
		Para j<-0 Hasta 2 Hacer
			res[i,j]<-cola_pacientes_prioritario[i,j]
		FinPara
	FinPara
	// Copiamos los pacientes regulares después
	Para k<-0 Hasta cant_reg-1 Hacer
		Para j<-0 Hasta 2 Hacer
			res[cant_prio+k,j]<-cola_pacientes_regular[k,j]
		FinPara
	FinPara
	// Matriz antes de ordenar
	Escribir 'Antes de ordenar:'
	Para i<-0 Hasta total-1 Hacer
		Para j<-0 Hasta 2 Hacer
			Escribir res[i,j], ' 'Sin Saltar
		FinPara
		Escribir ''
	FinPara
	comparaciones <- 0
	// Ordenamos por cédula usando inserción
	Para v<-1 Hasta total-1 Hacer
		clave0 <- res[v,0]
		clave1 <- res[v,1]
		clave2 <- res[v,2]
		s <- v-1
		Mientras s>=0 Y res[s,0]>clave0 Hacer
			res[s+1,0]<-res[s,0]
			res[s+1,1]<-res[s,1]
			res[s+1,2]<-res[s,2]
			s <- s-1
			comparaciones <- comparaciones + 1
		FinMientras
		comparaciones <- comparaciones + 1
		res[s+1,0]<-clave0
		res[s+1,1]<-clave1
		res[s+1,2]<-clave2
	FinPara
	Escribir 'Total de comparaciones: ', comparaciones
	Escribir ' '
	// Mostrar después de ordenar
	Escribir 'Después de ordenar:'
	Para i<-0 Hasta total-1 Hacer
		Para j<-0 Hasta 2 Hacer
			Escribir res[i,j], ' 'Sin Saltar
		FinPara
		Escribir ''
	FinPara
FinFunción

Función busqueda_paciente(res,cedula,n)
	Definir medio Como Entero
	medio = 0
	izq <- 0
	der <- n-1
	comparaciones <- 0
	band <- Falso
	
	Mientras izq<=der  Hacer
			medio <- trunc((izq+der)/2)
			comparaciones <- comparaciones+1
			Si res[medio,0]=cedula Entonces
				izq = 2 //metodo no profesional para salir del ciclo
				der = 1 
				Si izq <= der Entonces //esta es la unica forma de salir del ciclo ya que en pseint no existe el break o return
					Escribir "Termino el ciclo."
				FinSi
				band <- Verdadero
			SiNo
				Si res[medio,0]<cedula Entonces
					izq <- medio+1
				SiNo
					der <- medio-1
				FinSi
			FinSi
	FinMientras
	
	Si band = Verdadero Entonces
		Escribir "La cedula se encuentra en la posicion ", medio
	SiNo
		Escribir "Paila. "
	FinSi
FinFunción

