; ALU de 4 bits equivalente al circuito armado en protoboard
; (74HC283 sumador + 74HC86 XOR + 74HC08 AND).
;
; Reescrito para TASM (Turbo Assembler), 16 bits, modo real de DOS.
; Ya NO es el archivo anterior de NASM/x86-64: Turbo Assembler usa otra
; sintaxis (segmentos .MODEL/.DATA/.CODE) y otra forma de mostrar texto
; en pantalla (interrupciones de DOS, INT 21h, en vez de printf).
;
; Ensamblar y enlazar:
;   TASM ALU.ASM
;   TLINK ALU.OBJ
;   ALU.EXE
; (o el boton de compilar/correr de tu IDE, que por dentro hace lo mismo)
;
; S0 = 0 -> B pasa sin invertir y Cin=0  => resultado = A + B
; S0 = 1 -> B se invierte (XOR) y Cin=1  => resultado = A - B (complemento a 2)
; El AND siempre es A AND B, sin importar S0 (igual que en el hardware).

.MODEL SMALL
.STACK 100h

.DATA
    v_a        db 0        ; bus A          (switches DIP1)
    v_b        db 0        ; bus B          (switches DIP2)
    v_s0       db 0        ; control S0     (switch 5 del DIP2)
    v_total    db 0        ; A + b_xor + S0, sin recortar (0-31)
    v_verdes   db 0        ; total & 1111   -> LEDs verdes
    v_desborda db 0        ; bit 4 de total -> LED rojo
    v_azules   db 0        ; A and B        -> LEDs azules

    msg_caso    db 13,10,"Caso: 15 + 2 = 17",13,10,'$'
    msg_a       db "A=",'$'
    msg_b       db "  B=",'$'
    msg_s0      db "  S0=",'$'
    msg_verdes  db 13,10,"  Verdes(suma)=",'$'
    msg_desb    db "  Desborda=",'$'
    msg_azul    db "  Azules(AND)=",'$'
    msg_tabla   db 13,10,13,10,"Tabla completa: A y B de 0000(0) a 1111(15), S0=0 (suma):",13,10,'$'
    msg_suma    db "  suma=",'$'
    nl          db 13,10,'$'

.CODE
main PROC
    mov ax, @data
    mov ds, ax

    ; ---------------- Caso exacto del circuito: 15 + 2 = 17 ----------------
    mov dx, OFFSET msg_caso
    mov ah, 09h
    int 21h

    mov v_a, 15
    mov v_b, 2
    mov v_s0, 0
    call ALU4BIT

    mov dx, OFFSET msg_a
    mov ah, 09h
    int 21h
    mov al, v_a
    call PRINT_DEC

    mov dx, OFFSET msg_b
    mov ah, 09h
    int 21h
    mov al, v_b
    call PRINT_DEC

    mov dx, OFFSET msg_s0
    mov ah, 09h
    int 21h
    mov al, v_s0
    call PRINT_DEC

    mov dx, OFFSET msg_verdes
    mov ah, 09h
    int 21h
    mov al, v_verdes
    call PRINT_DEC

    mov dx, OFFSET msg_desb
    mov ah, 09h
    int 21h
    mov al, v_desborda
    call PRINT_DEC

    mov dx, OFFSET msg_azul
    mov ah, 09h
    int 21h
    mov al, v_azules
    call PRINT_DEC

    ; ---------------- Tabla completa: A y B de 0000(0) a 1111(15) ----------------
    mov dx, OFFSET msg_tabla
    mov ah, 09h
    int 21h

    mov v_a, 0
tabla_loop_a:
    mov v_b, 0
tabla_loop_b:
    mov v_s0, 0
    call ALU4BIT

    mov dx, OFFSET msg_a
    mov ah, 09h
    int 21h
    mov al, v_a
    call PRINT_DEC

    mov dx, OFFSET msg_b
    mov ah, 09h
    int 21h
    mov al, v_b
    call PRINT_DEC

    mov dx, OFFSET msg_suma
    mov ah, 09h
    int 21h
    mov al, v_a
    add al, v_b
    call PRINT_DEC

    mov dx, OFFSET msg_verdes
    mov ah, 09h
    int 21h
    mov al, v_verdes
    call PRINT_DEC

    mov dx, OFFSET msg_desb
    mov ah, 09h
    int 21h
    mov al, v_desborda
    call PRINT_DEC

    mov dx, OFFSET msg_azul
    mov ah, 09h
    int 21h
    mov al, v_azules
    call PRINT_DEC

    mov dx, OFFSET nl
    mov ah, 09h
    int 21h

    inc v_b
    cmp v_b, 16
    jl  tabla_loop_b

    inc v_a
    cmp v_a, 16
    jl  tabla_loop_a

    ; ---------------- salir a DOS ----------------
    mov ax, 4C00h
    int 21h
main ENDP

; -----------------------------------------------------------------
; ALU4BIT: nucleo logico del ALU (hace lo mismo que las compuertas
;          XOR + el sumador + el AND de la protoboard).
;   Lee:     v_a, v_b, v_s0
;   Escribe: v_total, v_verdes, v_desborda, v_azules
;   (todo por memoria, para no arriesgar registros entre llamadas a INT 21h)
; -----------------------------------------------------------------
ALU4BIT PROC
    push ax

    mov al, v_b
    cmp v_s0, 0
    je  a4_skip_xor
    xor al, 0Fh            ; b_xor = B xor 1111   (las 4 compuertas XOR, 74HC86)
a4_skip_xor:
    add al, v_a
    add al, v_s0
    mov v_total, al         ; total = A + b_xor + S0   (el 74HC283, S0 es el Cin)

    mov al, v_total
    and al, 0Fh
    mov v_verdes, al        ; verdes = total & 1111

    mov al, v_total
    shr al, 1
    shr al, 1
    shr al, 1
    shr al, 1
    and al, 1
    mov v_desborda, al      ; desborda = bit 4 del total (se paso de 1111)

    mov al, v_a
    and al, v_b
    mov v_azules, al        ; azules = A and B   (el 74HC08, no depende de S0)

    pop ax
    ret
ALU4BIT ENDP

; -----------------------------------------------------------------
; PRINT_DEC: imprime AL (0-99) en decimal por pantalla, sin ceros
;            a la izquierda.
; -----------------------------------------------------------------
PRINT_DEC PROC
    push ax
    push bx
    push dx

    xor ah, ah
    mov bl, 10
    div bl              ; al = decenas, ah = unidades
    mov bh, ah          ; guardamos unidades en bh (no lo toca int 21h)

    cmp al, 0
    je  pd_skip_tens
    add al, '0'
    mov dl, al
    mov ah, 02h
    int 21h
pd_skip_tens:
    mov al, bh
    add al, '0'
    mov dl, al
    mov ah, 02h
    int 21h

    pop dx
    pop bx
    pop ax
    ret
PRINT_DEC ENDP

END main
