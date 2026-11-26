Algoritmo Arbol2
    Definir letra, repetido Como Caracter
    Definir opcion, n, contador, k, fila, columna, pos Como Entero
    Dimension matriz[3, 255]
    Para i = 1 Hasta 3 Hacer
        Para j = 1 Hasta 255 Hacer
            matriz[i, j] = ""
        FinPara
    FinPara
    Repetir
        Escribir "*** MENÚ ***"
        Escribir "1. Captura de Letras"
        Escribir "2. Recorrer el Árbol"
        Escribir "3. Árbol de Letras"
        Escribir "4. Búsqueda de Letras"
        Escribir "0. Salir"
        Leer opcion
        Segun opcion 
            Caso 1:
                Escribir "¿Cuántas letras desea ingresar? (mínimo 10)"
                Leer n
                Si n < 10 Entonces
                    Escribir "Debe ingresar al menos 10 letras."
                   
                Fin Si
                contador = 0
                k = 0
                Repetir    
                    repetido = "F"
                    pos = 1
                    Escribir "Ingrese una letra"
                    Leer letra
                    k = k + 1
                    Si matriz[1, 1] = "" Entonces
                        matriz[1, 1] = letra
                        contador = contador + 1
                        Escribir "Letra: " letra " Posición: (1,1)"
                    SiNo
                        pos = posMatriz(matriz, letra, pos, repetido)
                        Si repetido = "F" Entonces
                            contador = contador + 1
                            fila = Trunc((pos - 1) / 255) + 1
                            columna = pos - (fila - 1) * 255
                            Si fila <= 3 Entonces
                                Escribir "Letra: " letra " Posición: (" fila "," columna ")"
                                matriz[fila, columna] = letra
                            SiNo
                                Escribir "La posición calculada está fuera del rango permitido."
                            Fin Si
                        SiNo
                            Escribir "El elemento ya existe en el árbol."
                        Fin Si
                    Fin Si
                Hasta Que contador = n
                Escribir " "
                
            Caso 2:
                Escribir "Seleccione el tipo de recorrido:"
                Escribir "1. En orden (In Order)"
                Escribir "2. Preorden (Preorder)"
                Escribir "3. Posorden (Postorder)"
                Leer recorrido
                segun recorrido
                    Caso 1: 
                        Escribir "Recorrido INORDEN: "
                        inOrderMatriz(matriz, 1)
                    Caso 2:
                        Escribir "Recorrido PREORDEN: "
                        preOrderMatriz(matriz, 1)
                    Caso 3:
                        Escribir "Recorrido POSORDEN: "
                        postOrderMatriz(matriz, 1)
                    De Otro Modo:
                        Escribir "Opción de recorrido no válida."
                Fin Segun
            Caso 3:
                Si matriz[1, 1] <> "" Entonces
                    fila = 1
                    columna = 1
                    Escribir "*** ÁRBOL BINARIO RESULTANTE ***"
                    Para fila = 1 Hasta 3 Hacer
                        Para columna = 1 Hasta 255 Hacer
                            Si matriz[fila, columna] <> "" Entonces
                                Escribir matriz[fila, columna], " (", fila, ",", columna, ")"
                            Fin Si
                        FinPara
                    FinPara
                    Escribir " "
                SiNo
                    Escribir "No hay letras ingresadas."
                Fin Si
            Caso 4:
                Repetir
                    repetido = "F"
                    pos = 1
                    Escribir "¿Qué letra desea buscar? (Ingrese / para salir)"
                    Leer letra
                    Si letra <> "/" Entonces
                        pos = posMatriz(matriz, letra, pos, repetido)
                        Si repetido = "T" Entonces
                            fila = Trunc((pos - 1) / 255) + 1
                            columna = pos - (fila - 1) * 255
                            Si fila <= 3 Entonces
                                Escribir "La letra: " letra " se encuentra en la posición: (" fila "," columna ")"
                            SiNo
                                Escribir "La posición calculada está fuera del rango permitido."
                            Fin Si
                        SiNo
                            Escribir "No existe en el árbol."
                        Fin Si
                    Fin Si
                Hasta Que letra = "/"
                Escribir " "
            De Otro Modo:
                Escribir "No es una opción válida"
        Fin Segun
    Hasta Que opcion = 0
FinAlgoritmo
Funcion pos = posMatriz(matriz, letra, pos, repetido Por Referencia)
    Repetir
        fila = Trunc((pos - 1) / 255) + 1
        columna = pos - (fila - 1) * 255
        Si matriz[fila, columna] <> "" Entonces
            Si letra < matriz[fila, columna] Entonces
                pos = (2 * pos)
            SiNo
                Si letra > matriz[fila, columna] Entonces
                    pos = (2 * pos + 1)
                SiNo
                    Si letra = matriz[fila, columna] Entonces
                        repetido = "T"
                    Fin Si
                Fin Si
            Fin Si
        Fin Si
    Hasta Que (matriz[fila, columna] = "") o (repetido = "T")
FinFuncion
SubProceso inOrderMatriz(matriz, pos)
    fila = Trunc((pos - 1) / 255) + 1
    columna = pos - (fila - 1) * 255
    Si fila <= 3 Entonces
        Si matriz[fila, columna] <> "" Entonces
            inOrderMatriz(matriz, 2 * pos)
            Escribir matriz[fila, columna], " (", fila, ",", columna, ")"
            inOrderMatriz(matriz, 2 * pos + 1)
        Fin Si
    Fin Si
Fin SubProceso
SubProceso preOrderMatriz(matriz, pos)
    fila = Trunc((pos - 1) / 255) + 1
    columna = pos - (fila - 1) * 255
    Si fila <= 3 Entonces
        Si matriz[fila, columna] <> "" Entonces
            Escribir matriz[fila, columna], " (", fila, ",", columna, ")"
            preOrderMatriz(matriz, 2 * pos)
            preOrderMatriz(matriz, 2 * pos + 1)
        Fin Si
    Fin Si
Fin SubProceso
SubProceso postOrderMatriz(matriz, pos)
    fila = Trunc((pos - 1) / 255) + 1
    columna = pos - (fila - 1) * 255
    Si fila <= 3 Entonces
        Si matriz[fila, columna] <> "" Entonces
            postOrderMatriz(matriz, 2 * pos)
            postOrderMatriz(matriz, 2 * pos + 1)
            Escribir matriz[fila, columna], " (", fila, ",", columna, ")"
        Fin Si
    Fin Si
Fin SubProceso
// Juan Alejandro Narvaez 