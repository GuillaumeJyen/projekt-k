from donnees import *
import pygame


class control:
    #controleur ici, utilisez la variables Pcam pour faire les déplacements Pcam est une liste Pcam = [0,0,0](x,y,z) ici on se déplacera seulement sur X et Y le déplacements sur Z sera constant
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                PCAM[1] += 0.1
            if event.key == pygame.K_s:
                PCAM[1] -= 0.1
            if event.key == pygame.K_q:
                PCAM[0] -= 0.1
            if event.key == pygame.K_d:
                PCAM[0] += 0.1