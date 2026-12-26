




from donnees import *
from pathlib import Path
import pygame
import affichage
import modele
from controleur import *



pygame.init()
clock = pygame.time.Clock()
ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
police = pygame.font.SysFont("consolas", 24)

murs = True # a mettre sur True pour voir les murs, False pour ne pas les voirs
running = True
declencheur1 = False # sers uniquement a afficher la seconde partie des murs dès que z= 25 est franchi
if murs:
    for i in objets_murs:
    
        i[0] = modele.pave_droit(i[1],i[2],i[3],i[4],i[5],i[6]) #pseudo décor( gros mur sur les cotés)
    for i in objets_murs2:
        
        i[0] = modele.pave_droit(i[1],i[2],i[3],i[4],i[5],i[6]) #pseudo décor( gros mur sur les cotés)
    



fov = modele.champ_de_vue()


affich = affichage.afficher(ecran)






def main():
    declencheur1 = False # sers uniquement a afficher la seconde partie des murs dès que z= 25 est franchi
    

    for i in range(len(objets_murs)):
        if murs:
            affich.drawforme(fov.points_afficher(objets_murs[i][0].pospoints3d),bleu_clair)
            if declencheur1 == True :
                affich.drawforme(fov.points_afficher(objets_murs2[i][0].pospoints3d),bleu_clair)
    
    
    
    
    if murs:
        partie1 = 25
        partie2 = 50
        if PCAM[2]>partie1 :
            declencheur1 = True
            for i in objets_murs2:
                
                i[0].set_position(i[1],i[2],i[3],i[4],i[5],i[6]+partie2)
            partie1 += 25
        if PCAM[2]>partie2 :
            declencheur1 = False
            for i in objets_murs:
                    
                i[0].set_position(i[1],i[2],i[3],i[4],i[5],i[6]+partie2)
            partie2 += 25

    
        
    for i in tir_actif:
        affich.drawforme(fov.points_afficher(i.actualiser(),False),jaune)

    
controleur = Controleur()






while running:
    for event in pygame.event.get():
        controleur.control(event)
        controleur.TIRE(event)
        if event.type == pygame.QUIT:
            running = False
    controleur.deplacement()
    ecran.fill(noir)
    #PCAM[2] +=0.1

    

    ecran.blit(police.render(f"Z caméra : {PCAM[2]:.2f}", True, (255, 255, 255)), (10, 10))
    main()
    affichage.afficher_croix(ecran)
    #controleur.dessiner_TIRE() 
    pygame.display.flip()
    clock.tick(60) #limite a 60 fps la fenêtre

pygame.quit()