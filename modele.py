import math
import pygame
from main import F,LARGEUR,HAUTEUR,PCAM

class pave_droit :
    def __init__(self,longueur,largeur,hauteur,x,y,z):
        self.posbase = [x,y,z]
        self.pospoints3d = [[[x,y,z],[x+largeur,y,z],[x+largeur,y+hauteur,z],[x,y+hauteur,z]],[[x,y,z+longueur],[x+largeur,y,z+longueur],[x+largeur,y+hauteur,z+longueur],[x,y+hauteur,z+longueur]]]
        self.sommetpos2d = [[[],[],[],[]],[[],[],[],[]]]
    def defpos2D(self):
        cx,cy = LARGEUR/2,HAUTEUR/2
        for i in range(2):
            for f in range(4):
                self.sommetspos2d[i][f][0] = int(cx + F*((self.pospoints3d[i][f][0]-PCAM[0])/(self.pospoints3d[i][f][2]-PCAM[2])))
                self.sommetspos2d[i][f][1] = int(cy - F*((self.pospoints3d[i][f][1]-PCAM[1])/(self.pospoints3d[i][f][2]-PCAM[2])))