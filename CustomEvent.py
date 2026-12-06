import random
import pygame

pygame.init()

screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Custom Event Sprite Color")

CHANGE_COLOR_EVENT = pygame.USEREVENT + 1

colors = [
    (255, 80, 80),
    (80, 200, 120),
    (80, 140, 255),
    (255, 200, 60),
    (200, 100, 255),
]


class Sprite:
    def __init__(self, x, y, width, height, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color

    def change_color(self):
        new_color = random.choice(colors)
        while new_color == self.color:
            new_color = random.choice(colors)
        self.color = new_color

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)


sprite1 = Sprite(130, 150, 100, 100, (255, 80, 80))
sprite2 = Sprite(370, 150, 100, 100, (80, 140, 255))

pygame.time.set_timer(CHANGE_COLOR_EVENT, 2000)

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == CHANGE_COLOR_EVENT:
            sprite1.change_color()
            sprite2.change_color()
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            pygame.event.post(pygame.event.Event(CHANGE_COLOR_EVENT))

    screen.fill((30, 30, 30))
    sprite1.draw(screen)
    sprite2.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()