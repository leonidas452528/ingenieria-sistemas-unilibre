.model small
.stack 100h

.data
    msg1 db "Primer numero (0-4): $"
    msg2 db 13, 10, "Segundo numero (0-4): $"
    msg3 db 13, 10, "La suma es: $"
    num1 db ?
    num2 db ?

.code
main proc
    mov ax, @data
    mov ds, ax

    ; 1. Pedir primer n?mero
    lea dx, msg1
    mov ah, 09h
    int 21h

    mov ah, 01h         ; Leer car?cter
    int 21h
    sub al, 30h         ; ?TRUCO! Convertir ASCII a n?mero real (restar '0')
    mov num1, al        ; Guardar n?mero real

    ; 2. Pedir segundo n?mero
    lea dx, msg2
    mov ah, 09h
    int 21h

    mov ah, 01h
    int 21h
    sub al, 30h         ; Convertir ASCII a n?mero real
    mov num2, al

    ; 3. Sumar los n?meros
    mov al, num1
    add al, num2        ; AL = num1 + num2

    ; 4. Convertir resultado a ASCII para mostrarlo
    add al, 30h         ; ?TRUCO! Convertir n?mero real a ASCII (sumar '0')
    mov bl, al          ; Guardar resultado ASCII en BL

    ; 5. Mostrar mensaje resultado
    lea dx, msg3
    mov ah, 09h
    int 21h

    ; 6. Mostrar el resultado num?rico
    mov dl, bl          ; Mover resultado ASCII a DL
    mov ah, 02h         ; Funci?n imprimir car?cter
    int 21h

    ; Finalizar
    mov ax, 4C00h
    int 21h
main endp
end main