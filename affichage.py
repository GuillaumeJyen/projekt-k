from donnees import F,LARGEUR,HAUTEUR,PCAM, V_FOV, H_FOV, aspect
import math
#calcul du frustum de vue ( une sorte de trapèze en 3d qui correspond a ce que l'on doit afficher a l'ecran)
class champ_de_vue : 
    def __init__(self, focale):
        self.focale = focale
        self.aspect = LARGEUR/HAUTEUR #ratio de la fenetre
        self.H_FOV = 2 * math.atan(self.aspect * math.tan(V_FOV/2))
    
    
    
    def calcfrustrum(self,dist):
        self.far,self.near  = dist,0.05 #distance minimale et maximale du frustrum
        self.demilargeurNEAR,self.demihauteurNEAR = self.near *self.aspect * math.tan(H_FOV/2), self.near * math.tan(V_FOV/2)
        self.demilargeurFAR,self.demihauteurFAR = self.far *self.aspect * math.tan(H_FOV/2), self.far * math.tan(V_FOV/2)
        self.matricefrustrum = [[[PCAM[0]-self.demilargeurNEAR,PCAM[1]-self.demihauteurNEAR,PCAM[2]-self.near], #NEAR
                                 [PCAM[0]-self.demilargeurNEAR,PCAM[1]+self.demihauteurNEAR,PCAM[2]-self.near],
                                 [PCAM[0]+self.demilargeurNEAR,PCAM[1]+self.demihauteurNEAR,PCAM[2]-self.near],
                                 [PCAM[0]+self.demilargeurNEAR,PCAM[1]-self.demihauteurNEAR,PCAM[2]-self.near]],
                                 #FAR
                                 [[PCAM[0]-self.demilargeurFAR,PCAM[1]-self.demihauteurFAR,PCAM[2]-self.far],
                                  [PCAM[0]-self.demilargeurFAR,PCAM[1]+self.demihauteurFAR,PCAM[2]-self.far],
                                  [PCAM[0]+self.demilargeurFAR,PCAM[1]+self.demihauteurFAR,PCAM[2]-self.far],
                                  [PCAM[0]+self.demilargeurFAR,PCAM[1]-self.demihauteurFAR,PCAM[2]-self.far]]]



#           2-----3     positions des points dans l'ordre 
#           |     |     on fais basgauvhe,hautgauche,hautdroite,basdroite
#           1-----4
#
#           frustrum
#
#
#                           --F
#                   ----------F
#           N-----------------F                 N -> Near F-> Far on a 2 faces première face correspond a l'écran c'est le near
#           |                                   deuxième face correspond a la fin du champ de vision, on ne vois pas ce qui est derrière, c'est le Far
#           N-----------------F
#                   ----------F
#                           --F






class afficher :
    def __init__(self,screen):
        self.screen =screen