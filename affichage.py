from donnees import F,LARGEUR,HAUTEUR,PCAM, V_FOV, H_FOV, aspect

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

