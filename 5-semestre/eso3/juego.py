import pygame
import sys

# Configuración básica
pygame.init()
WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TestLab 2026: The Game")

# Colores y Fuentes
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
BLUE = (50, 150, 250)
GREEN = (40, 200, 100)
RED = (200, 50, 50)
FONT_QUEST = pygame.font.SysFont("Arial", 28, bold=True)
FONT_OPT = pygame.font.SysFont("Arial", 22)

# Datos de las preguntas
preguntas = [
    {
        "texto": "¿Cuál es el activo fundamental que se gestiona antes que la calidad?",
        "opciones": ["A. El código fuente", "B. Los Datos (Dataset)", "C. El hardware"],
        "correcta": 1
    },
    {
        "texto": "¿Qué causa el colapso de arquitectura tipo 'Netflix'?",
        "opciones": ["A. Falta de Req. No Funcionales", "B. Poco presupuesto", "C. Mala suerte"],
        "correcta": 0
    },
    {
        "texto": "¿Cuál es el rol de la IA según el evento?",
        "opciones": ["A. Reemplazo total", "B. Copiloto y amplificador", "C. Generador de bugs"],
        "correcta": 1
    },
    {
        "texto": "¿Cuánto más caro es un error en producción vs diseño?",
        "opciones": ["A. 2 veces", "B. 10 veces", "C. 100 veces"],
        "correcta": 2
    },
    {
        "texto": "¿Técnica para evitar alucinaciones en modelos de IA?",
        "opciones": ["A. Shift Right", "B. Red Teaming / Guardrails", "C. Reiniciar el Chatbot"],
        "correcta": 1
    }
]

def draw_text(text, font, color, x, y, max_width=800):
    words = text.split(' ')
    lines = []
    current_line = ""
    for word in words:
        if font.size(current_line + word)[0] < max_width:
            current_line += word + " "
        else:
            lines.append(current_line)
            current_line = word + " "
    lines.append(current_line)
    
    for i, line in enumerate(lines):
        img = font.render(line, True, color)
        screen.blit(img, (x, y + (i * 35)))

def main():
    indice = 0
    score = 0
    game_over = False
    clock = pygame.time.Clock()

    while True:
        screen.fill(WHITE)
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if not game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a: choice = 0
                elif event.key == pygame.K_b: choice = 1
                elif event.key == pygame.K_c: choice = 2
                else: continue

                if choice == preguntas[indice]["correcta"]:
                    score += 1
                
                indice += 1
                if indice >= len(preguntas):
                    game_over = True

        # Dibujar Interfaz
        pygame.draw.rect(screen, BLUE, (0, 0, WIDTH, 80))
        title = FONT_QUEST.render("TESTLAB 2026: NEXT GEN QUALITY", True, WHITE)
        screen.blit(title, (20, 20))

        if not game_over:
            p = preguntas[indice]
            draw_text(f"Pregunta {indice + 1}: {p['texto']}", FONT_QUEST, BLACK, 50, 120)
            
            for i, opt in enumerate(p["opciones"]):
                color = BLACK
                draw_text(opt, FONT_OPT, color, 80, 250 + (i * 60))
            
            draw_text("Presiona A, B o C para responder", FONT_OPT, (100, 100, 100), 50, 500)
        else:
            draw_text("¡FIN DEL JUEGO!", FONT_QUEST, BLUE, 300, 200)
            draw_text(f"Puntaje Final: {score} / {len(preguntas)}", FONT_QUEST, GREEN, 320, 260)
            draw_text("Presiona ESC para salir", FONT_OPT, BLACK, 330, 350)
            
            keys = pygame.key.get_pressed()
            if keys[pygame.K_ESCAPE]:
                pygame.quit()
                sys.exit()

        pygame.display.flip()
        clock.tick(30)

if __name__ == "__main__":
    main()