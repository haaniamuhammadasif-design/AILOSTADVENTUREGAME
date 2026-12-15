import pygame
import sys

pygame.init()

# Window
WIDTH = 900
HEIGHT = 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AI Lost Treasure Adventure")

# Colors
WHITE = (255, 255, 255)
GOLD = (255, 190, 40)
DARK = (20, 18, 30)
BUTTON = (65, 45, 35)
HOVER = (130, 85, 35)

# Fonts
title_font = pygame.font.Font(None, 75)
button_font = pygame.font.Font(None, 40)
small_font = pygame.font.Font(None, 28)

# Buttons
buttons = [
    ("START GAME", 230),
    ("INSTRUCTIONS", 310),
    ("AI ALGORITHMS", 390),
    ("EXIT GAME", 470)
]
def show_instructions():

    instruction_running = True

    while instruction_running:

        screen.fill(DARK)

        heading = title_font.render(
            "HOW TO PLAY",
            True, GOLD
        )
        screen.blit(heading, (300, 70))

        instructions = [
            "1. Use arrow keys to move your player.",
            "2. Explore the dungeon carefully.",
            "3. Find keys to unlock locked doors.",
            "4. Use AI search to find the treasure.",
            "5. Reach the treasure to win the game."
        ]

        for i, line in enumerate(instructions):

            text = small_font.render(
                line, True, WHITE
            )

            screen.blit(text, (150, 210 + i * 55))

        back_text = button_font.render(
            "Press ESC to go back",
            True, GOLD
        )

        screen.blit(back_text, (270, 530))

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    instruction_running = False

        pygame.display.update()
running = True

while running:

    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:

                for text, y in buttons:
                    button_rect = pygame.Rect(300, y, 300, 55)

                    if button_rect.collidepoint(event.pos):

                        if text == "EXIT GAME":
                            running = False

                        elif text == "START GAME":
                            print("Start Game Selected")

                        elif text == "INSTRUCTIONS":
                            show_instructions()

                        elif text == "AI ALGORITHMS":
                            print("AI Algorithms Selected")

    # Background
    screen.fill(DARK)

    # Decorative borders
    pygame.draw.rect(
        screen, GOLD,
        (15, 15, WIDTH - 30, HEIGHT - 30), 3
    )

    # Game title
    title = title_font.render(
        "LOST TREASURE",
        True, GOLD
    )

    screen.blit(
        title,
        (WIDTH // 2 - title.get_width() // 2, 75)
    )

    subtitle = small_font.render(
        "AN INTELLIGENT ADVENTURE",
        True, WHITE
    )

    screen.blit(
        subtitle,
        (WIDTH // 2 - subtitle.get_width() // 2, 155)
    )

    # Draw buttons
    for text, y in buttons:

        button_rect = pygame.Rect(300, y, 300, 55)

        if button_rect.collidepoint(mouse_pos):
            color = HOVER
        else:
            color = BUTTON

        pygame.draw.rect(
            screen, color, button_rect, border_radius=10
        )

        pygame.draw.rect(
            screen, GOLD, button_rect, 2, border_radius=10
        )

        label = button_font.render(text, True, WHITE)

        screen.blit(
            label,
            (
                button_rect.centerx - label.get_width() // 2,
                button_rect.centery - label.get_height() // 2
            )
        )

    footer = small_font.render(
        "Explore  |  Search  |  Discover",
        True, GOLD
    )

    screen.blit(footer, (315, 560))

    pygame.display.update()

pygame.quit()
sys.exit()
