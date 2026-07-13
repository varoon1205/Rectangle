import sys
import pygame
pygame.init()
WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("my first ever game screen")
BLACK = (0, 0 ,0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
rect_width, rect_height = 200, 100
center_x = (WIDTH // 2) - (rect_width // 2)
center_y = (HEIGHT // 2) - (rect_height // 2)
my_rect = pygame.Rect(center_x, center_y, rect_width, rect_height)
font = pygame.font.SysFont(None, 48)
text_surface = font.render("Hello World", True, WHITE)
text_rect = text_surface.get_rect(center=my_rect.center)
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    screen.fill(BLACK)
    pygame.draw.rect(screen, RED, my_rect)
    screen.blit(text_surface, text_rect)
    pygame.display.flip()