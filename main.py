import pygame

pygame.init()

tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Meu jogo")

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            exit()

    pygame.display.flip()
