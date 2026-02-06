import pygame

pygame.init()

screen_width=800
screen_height=500

screen=pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Hello")

backround=pygame.image.load("bg_more_sprites.png").convert()

clock=pygame.time.Clock()
running=True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False

    screen.blit(backround,(0,0))

    pygame.display.update()
    clock.tick(60)

pygame.quit()