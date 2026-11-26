def invertir_cadena():
    # 1. Entrada de datos
    texto = input("Escribe algo: ")
    
    # 2. Simulación de la Pila (Stack) - LIFO (Last In, First Out)
    # En Python, una lista funciona perfectamente como una pila
    pila = []
    
    # "PUSH": Guardamos cada carácter en la pila
    for caracter in texto:
        pila.append(caracter)
    
    # 3. Invertir la cadena
    resultado = ""
    
    # "POP": Sacamos los caracteres de la pila hasta que esté vacía
    while len(pila) > 0:
        # pop() saca el último elemento de la lista
        ultimo_caracter = pila.pop()                
        resultado += ultimo_caracter
    
    # 4. Mostrar resultado
    print(f"Al revés: {resultado}")

if __name__ == "__main__":
    invertir_cadena()