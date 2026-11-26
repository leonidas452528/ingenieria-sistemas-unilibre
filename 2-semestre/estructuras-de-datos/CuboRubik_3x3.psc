Proceso CuboRubik_3x3
    //  las caras son una matriz 3x3 
    Definir U, D, L, R, F, B Como Caracter;
    Definir i, j Como Entero;
	
    Dimension U[3,3];  // Up (Arriba)  -> White
    Dimension D[3,3];  // Down (Abajo) -> Yellow
    Dimension L[3,3];  // Left (Izq)   -> Orange
    Dimension R[3,3];  // Right (Der)  -> Red
    Dimension F[3,3];  // Front (frente) -> Green
    Dimension B[3,3];  // Back  (atras)  -> Black
	
    // Inicia con cada cara de un color
    Para i <- 1 Hasta 3
        Para j <- 1 Hasta 3
            U[i,j] <- "W" //-> White
            D[i,j] <- "Y"// -> Yellow
            L[i,j] <- "O" //-> Orange
            R[i,j] <- "R" //-> Red
            F[i,j] <- "G" // -> Green
            B[i,j] <- "B" // -> Black
        FinPara
    FinPara
	
    // Mostrar cada cara (capa de 3x3)
    Escribir "=== CUBO RUBIK 3x3 resuelto ==="
    MostrarCara("U (Up/Arriba - W)", U)
    MostrarCara("D (Down/Abajo - Y)", D)
    MostrarCara("L (Left/Izq - O)", L)
    MostrarCara("R (Right/Der - R)", R)
    MostrarCara("F (Front/Frente - G)", F)
    MostrarCara("B (Back/Atras - B)", B)
	
FinProceso


SubProceso MostrarCara(titulo, cara Por Referencia)
    Definir i, j Como Entero;
    Escribir ""
    Escribir "---- ", titulo, " ----"
    Para i <- 1 Hasta 3
        Para j <- 1 Hasta 3
            Escribir Sin Saltar cara[i,j], " "
        FinPara
        Escribir "" 
    FinPara
FinSubProceso
