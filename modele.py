import math
import pygame
from donnees import F,LARGEUR,HAUTEUR,PCAM

class pave_droit :
    def __init__(self,longueur,largeur,hauteur,x,y,z):
        self.posbase = [x,y,z] #position x,y,z du points de la première face en bas a gauche (attention , si les valeurs de longueur,largeur ou hauteur sont négatives, il ne sera pus a cette position)
        self.pospoints3d = [[[x,y,z],[x+largeur,y,z],[x+largeur,y+hauteur,z],[x,y+hauteur,z]],[[x,y,z+longueur],[x+largeur,y,z+longueur],[x+largeur,y+hauteur,z+longueur],[x,y+hauteur,z+longueur]]]
        self.sommetpos2d = [[[],[],[],[]],[[],[],[],[]]]

        """ on initialise la pavé droit, avec la longueur en axe z, la largeur en axe x et la hauteur en y, 
        et on donne les positions x,y,z du premier points (face avant, en bas a droite)"""

    def defpos2D(self):
        cx,cy = LARGEUR/2,HAUTEUR/2 #on récupère la position du centre de l'écran
        for i in range(2):
            for f in range(4):
                self.sommetspos2d[i][f][0] = int(cx + F*((self.pospoints3d[i][f][0]-PCAM[0])/(self.pospoints3d[i][f][2]-PCAM[2])))
                self.sommetspos2d[i][f][1] = int(cy - F*((self.pospoints3d[i][f][1]-PCAM[1])/(self.pospoints3d[i][f][2]-PCAM[2])))

        #cx+F*position3d points(x)- position3d caméra(x)/position3d(z) F correspond a la focale et cx au a la position x du centre de l'écran
        #cx+F*position3d points(y)- position3d caméra(y)/position3d(z) F correspond a la focale et cx au a la position y du centre de l'écran
        
                """ on calcule la position des points3d en 2d pour avoir un effet de perspective crédible"""






        