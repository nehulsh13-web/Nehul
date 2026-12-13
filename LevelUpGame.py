import pygame

pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("My Pygame Project")

background = pygame.image.load("background.png")
background = pygame.transform.scale(background, (800, 600))

pygame.mixer.music.load("sound.mp3")
pygame.mixer.music.play(-1)

player_x = 370
player_y = 480
player_speed = 5

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < 750:
        player_x += player_speed

    screen.blit(background, (0, 0))
    pygame.draw.rect(screen, (0, 255, 0), (player_x, player_y, 50, 50))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
