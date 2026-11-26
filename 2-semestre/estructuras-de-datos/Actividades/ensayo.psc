
Funcion intento1(COLA Por Referencia,suma_prio Por Referencia, suma_reg Por Referencia,n)
	
	
	aux = n 
	Escribir  "N antes de: ",aux
	Para i<-0 Hasta aux-1-suma_prio Con Paso 1 Hacer
		cedula_paciente = Aleatorio(1000,9999)
		tipo_paciente = Aleatorio(1,2) // tipo de paciente: 1.Prioritario, 2.Regular.
		turno = i+1 
			Si tipo_paciente = 1 Entonces
				Escribir "Paciente prio en el indice: ",i
				suma_prio <- suma_prio + 1
				n<- n - suma_prio
				
				COLA[suma_prio-1,0]<- cedula_paciente
				COLA[suma_prio-1,1]<- tipo_paciente
				COLA[suma_prio-1,2]<- turno

			FinSi
		FinPara
	aux = aux - suma_prio
	Escribir "Despues de FINALIZAR: ",aux 
	Escribir "Total : ",suma_prio
	Si suma_prio > 0 Entonces
		Para i<-0 Hasta suma_prio-1 Hacer
			Para j<-0 Hasta 2 Hacer
				Escribir COLA[i,j], Sin Saltar " "
			FinPara
			Escribir ""
		FinPara
	SiNo
		Escribir "No hay prioritarios."
	FinSi
	
	
	
FinFuncion

Funcion eliminar(COLA Por Referencia, n Por Referencia)
	Definir  sacado Como Entero
	Dimension sacado[1,3]
	
	Para i<-0 Hasta 0 Con Paso 1 Hacer
		Para j<-0 Hasta 2 Con Paso 1 Hacer
			sacado[i,j] <- COLA[i,j]
		FinPara
	FinPara
	
	n<-n-1
	
	Para i <- 0 Hasta n-1 Con Paso 1 Hacer
		Para j<-0 Hasta 2 Con Paso 1 Hacer
			COLA[i,j] <- COLA[i+1,j]
		FinPara
	FinPara
	
	Escribir "Se despacho el paciente con cedula: ",sacado[0,0], " Tipo de paciente: ", sacado[0,1], " Turno: ", sacado[0,2]
	
	
	Escribir "Pacientes restantes: "
	Para i <- 0 Hasta n-1 Con Paso 1 Hacer
		Para j<-0 Hasta 2 Con Paso 1 Hacer
			Escribir COLA[i,j], Sin Saltar " "
		FinPara
		Escribir " "
	FinPara
	
FinFuncion
Algoritmo arreglo
	
	Definir  COLA,n Como Entero
	Escribir  "Datos: "
	Leer n
	
	suma_prio = 0
	suma_reg = 0
	
	Dimensionar COLA[n,3]
	
	intento1(COLA,suma_prio,suma_reg,n)
	//eliminar(COLA,n)

FinAlgoritmo
