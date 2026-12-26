from donnees import *

import pygame





class afficher :
    def __init__(self,screen):
        self.screen =screen

    def arrete(self,p1,p2,couleur):
        """dessine une arrête a partir de deux points et d'une couleur en rgb"""
        pygame.draw.line(self.screen, couleur, p1, p2, 3)

    def drawforme(self,matricesegments,couleur=(255,0,0)) : 
        """dessine une forme a partir d'une matrice de segments 2d"""
        for i in matricesegments:
            self.arrete(i[0],i[1],couleur)

def afficher_croix(screen):
    pygame.draw.line(screen,rouge,(LARGEUR/2,HAUTEUR/2-2),(LARGEUR/2,HAUTEUR/2-10),2)
    pygame.draw.line(screen,rouge,(LARGEUR/2,HAUTEUR/2+10),(LARGEUR/2,HAUTEUR/2+3),2)
    pygame.draw.line(screen,rouge,(LARGEUR/2+10,HAUTEUR/2),(LARGEUR/2+3,HAUTEUR/2),2)
    pygame.draw.line(screen,rouge,(LARGEUR/2-10,HAUTEUR/2),(LARGEUR/2-2,HAUTEUR/2),2)