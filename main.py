




from donnees import F,LARGEUR,HAUTEUR,PCAM
from pathlib import Path
import pygame
import affichage
import modele
from controleur import *



pygame.init()
clock = pygame.time.Clock()
ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))

noir = (0,0,0)
rouge= (255,0,0)

running = True

test = modele.pave_droit(1,1,1,1,1,1)
fov = modele.champ_de_vue()
affich = affichage.afficher(ecran)






def main():
    affich.drawforme(fov.points_afficher(test.pospoints3d),rouge)
    
controleur = Controleur()
while running:
    for event in pygame.event.get():
        controleur.control(event)
        if event.type == pygame.QUIT:
            running = False
    controleur.deplacement()
    ecran.fill(noir)
    
    
    
    main()
    pygame.display.flip()
    clock.tick(60) #limite a 60 fps la fenêtre

pygame.quit()