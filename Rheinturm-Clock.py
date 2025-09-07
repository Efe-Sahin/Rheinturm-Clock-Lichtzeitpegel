import pygame
from datetime import datetime

# - Window size -
WIDTH = 1000
HEIGHT = 1000

# - Colors -
BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
VIOLET = (138,43,226)

# - Circle radius -
Radius = 6

# - Initialize Pygame -
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
pygame.display.set_caption("Rheinturm Clock / Lichtzeitpegel by Efe Sahin")
font = pygame.font.Font(None, 36)  # None = default font, 36 = font size

# - Text -
text_color = RED
text = font.render("Rheinturm Clock", True, text_color) 
text_rect = text.get_rect()
text_rect.topleft = (WIDTH * 0.1, HEIGHT * 0.1)  # The Position of the text (10% from top-left corner)

# - Clock class -
class RheinturmClock:
    def __init__(self):
        self.draw(0,0,0)

    def draw(self, sec, min, h):
        # Fill background Black
        screen.fill(BLACK)

        # Draw my text
        screen.blit(text, text_rect)           

        # Separator circles (top)
        pygame.draw.circle(screen, RED, (WIDTH - 525,HEIGHT - 690), Radius / 2,5)
        pygame.draw.circle(screen, RED, (WIDTH - 475, HEIGHT - 690), Radius / 2,5)

        # Separator circles (bottom)
        pygame.draw.circle(screen, RED, (WIDTH - 525, HEIGHT - 420), Radius / 2,5)
        pygame.draw.circle(screen, RED, (WIDTH - 475, HEIGHT - 420), Radius / 2,5)

        #for tens hours and twenty hours
        for i in range (2):
            if i < h // 10:
                pygame.draw.circle(screen, VIOLET, (WIDTH - 500, HEIGHT - 870 - i * 15), Radius / 2)
            else:
                pygame.draw.circle(screen, WHITE, (WIDTH - 500, HEIGHT - 870 - i * 15), Radius / 2)

        # For units of hours
        for i in range (9):
            if i < h % 10:
                pygame.draw.circle(screen,VIOLET,(WIDTH-500,HEIGHT-700-i*15),Radius/2)
            else:
                pygame.draw.circle(screen,WHITE,(WIDTH-500,HEIGHT-700-i*15),Radius/2)
    
    	# For tens of minutes
        for i in range(5):
            if i < min // 10:
              pygame.draw.circle(screen,VIOLET,(WIDTH-500,HEIGHT-610-i*15),Radius/2)
            else:
                pygame.draw.circle(screen,WHITE,(WIDTH-500,HEIGHT-610-i*15),Radius/2)

        # For units of minutes
        for i in range(9):
            if i < min % 10:
                pygame.draw.circle(screen,VIOLET,(WIDTH-500,HEIGHT-440-i*15),Radius/2)
            else:
                pygame.draw.circle(screen,WHITE,(WIDTH-500,HEIGHT-440-i*15),Radius/2)    

        # For tens of seconds
        for i in range(5):
            if i < sec // 10:
             pygame.draw.circle(screen,VIOLET,(WIDTH-500,HEIGHT-340-i*15),Radius/2)
            else:
                pygame.draw.circle(screen,WHITE,(WIDTH-500,HEIGHT-340-i*15),Radius/2)

        # For units of seconds
        for i in range(9):
            if i < sec % 10:
                pygame.draw.circle(screen,VIOLET,(WIDTH-500,HEIGHT-180-i*15),Radius/2)
            else:
                pygame.draw.circle(screen,WHITE,(WIDTH-500,HEIGHT-180-i*15),Radius/2)


myclock = RheinturmClock()
running = True

while running:
    now = datetime.now()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_ESCAPE:
                running = False

    myclock.draw(now.second, now.minute, now.hour)

    # Display digital time
    text_Digital = font.render(now.strftime("%H:%M:%S"), True, WHITE)
    screen.blit(text_Digital, (WIDTH // 2 - text_Digital.get_width() // 2, HEIGHT - 60))

    pygame.display.flip()
    clock.tick(60)
pygame.quit()