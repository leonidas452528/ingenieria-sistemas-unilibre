Algoritmo Arboldeopticalia1A
    Definir letra, vector Como Caracter
    Definir repetido Como Logico
    Definir opcion, n, contador, k, pos Como Entero
    Dimension vector[255], original[255], vecizq[255], vecder[255], vectorpre[255], vectorino[255]
    Para i = 1 Hasta 255 Hacer
        vector[i] = ""
    FinPara
    aux = "                                                                                                                                                                "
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
                    repetido = Falso
                    pos = 1
                    Escribir "Ingrese una letra"
                    Leer letra
                    k = k + 1
                    original[k] = letra
                    Si vector[1] = "" Entonces
                        vector[1] = letra
                        contador = contador + 1
                        Escribir "Letra: " letra " Posición: 1"
                    SiNo
                        pos = pos_(vector, letra, pos, repetido)
                        Si No repetido Entonces
                            contador = contador + 1
                            Escribir "Letra: " letra " Posición: " pos
                            vector[pos] = letra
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
                        inOrder(vector, 1)
                    Caso 2:
                        Escribir "Recorrido PREORDEN: "
                        preOrder(vector, 1)
                    Caso 3:
                        Escribir "Recorrido POSORDEN: "
                        postOrder(vector, 1)
                    De Otro Modo:
                        Escribir "Opción de recorrido no válida."
                Fin Segun
            Caso 3:
                Si vector[1] <> "" Entonces
                    row = 1
                    start = 1
                    in = 8
                    Escribir "*** ÁRBOL BINARIO RESULTANTE ***"
                    Para row = 1 Hasta 6 Hacer
                        separacion = Subcadena(aux, 1, in)
                        vacio = Subcadena(aux, 1, in - 1)
                        
                        Para pos = start Hasta 2^row - 1 Hacer
                            Si vector[pos] = "" Entonces
                                Escribir Sin Saltar separacion, "  "
                            SiNo
                                Escribir Sin Saltar separacion, vacio, vector[pos], separacion
                            Fin Si
                        FinPara
                        
                        Escribir ""
                        start = 2^row
                        in = Trunc(in / 2)
                    FinPara
                    Escribir " "
                SiNo
                    Escribir "No hay letras ingresadas."
                Fin Si
                
            Caso 4:
                Repetir
                    repetido = Falso
                    pos = 1
                    Escribir "¿Qué letra desea buscar? (Ingrese / para salir)"
                    Leer letra
                    
                    Si letra <> "/" Entonces
                        pos = pos_(vector, letra, pos, repetido)
                        
                        Si repetido = Verdadero Entonces
                            Escribir "La letra: " letra " se encuentra en la posición: " pos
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
Funcion pos = pos_(vector, letra, pos, repetido Por Referencia)
    Repetir
        Si vector[pos] <> "" Entonces
            Si letra < vector[pos] Entonces
                pos = (2 * pos)
            SiNo
                Si letra > vector[pos] Entonces
                    pos = (2 * pos + 1)
                SiNo
                    Si letra = vector[pos] Entonces
                        repetido = Verdadero
                    Fin Si
                Fin Si
            Fin Si
        Fin Si
    Hasta Que (vector[pos] = "") o (repetido = Verdadero)
FinFuncion
SubProceso inOrder(vector, pos)
    Si vector[pos] <> "" Entonces
        inOrder(vector, 2 * pos)
        Escribir vector[pos], " "
        inOrder(vector, 2 * pos + 1)
    Fin Si
Fin SubProceso
SubProceso preOrder(vector, pos)
    Si vector[pos] <> "" Entonces
        Escribir vector[pos], " "
        preOrder(vector, 2 * pos)
        preOrder(vector, 2 * pos + 1)
    Fin Si
Fin SubProceso
SubProceso postOrder(vector, pos)
    Si vector[pos] <> "" Entonces
        postOrder(vector, 2 * pos)
        postOrder(vector, 2 * pos + 1)
        Escribir vector[pos], " "
    Fin Si
Fin SubProceso
//Juan Alejandro Narvaez
