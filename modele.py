import math
import pygame
from donnees import *
cx,cy = LARGEUR/2,HAUTEUR/2 #on récupère la position du centre de l'écran
class pave_droit :
    def __init__(self,longueur,largeur,hauteur,x,y,z):

        self.posbase = [x,y,z] #position x,y,z du points de la première face en bas a gauche (attention , si les valeurs de longueur,largeur ou hauteur sont négatives, il ne sera pus a cette position)
        self.pospoints3d = [[[x,y,z],[x+largeur,y,z],[x+largeur,y+hauteur,z],[x,y+hauteur,z]],[[x,y,z+longueur],[x+largeur,y,z+longueur],[x+largeur,y+hauteur,z+longueur],[x,y+hauteur,z+longueur]]]
        self.sommetpos2d = [[[],[],[],[]],[[],[],[],[]]]
        self.aspect = LARGEUR/HAUTEUR
        
        """ on initialise la pavé droit, avec la longueur en axe z, la largeur en axe x et la hauteur en y, 
        et on donne les positions x,y,z du premier points (face avant, en bas a droite)"""
    def set_position(self,longueur,largeur,hauteur,x,y,z):
        self.posbase = [x,y,z] #position x,y,z du points de la première face en bas a gauche (attention , si les valeurs de longueur,largeur ou hauteur sont négatives, il ne sera pus a cette position)
        self.pospoints3d = [[[x,y,z],[x+largeur,y,z],[x+largeur,y+hauteur,z],[x,y+hauteur,z]],[[x,y,z+longueur],[x+largeur,y,z+longueur],[x+largeur,y+hauteur,z+longueur],[x,y+hauteur,z+longueur]]]
        
        self.aspect = LARGEUR/HAUTEUR


    def defpos2D(self):
        
        for i in range(2):
            for f in range(4):
                self.sommetspos2d[i][f][0] = int(cx + F*((self.pospoints3d[i][f][0]-PCAM[0])/(self.pospoints3d[i][f][2]-PCAM[2])))
                self.sommetspos2d[i][f][1] = int(cy - F*((self.pospoints3d[i][f][1]-PCAM[1])/(self.pospoints3d[i][f][2]-PCAM[2])))

        #cx+F*position3d points(x)- position3d caméra(x)/position3d(z) F correspond a la focale et cx au a la position x du centre de l'écran
        #cx+F*position3d points(y)- position3d caméra(y)/position3d(z) F correspond a la focale et cx au a la position y du centre de l'écran
        
                """ on calcule la position des points3d en 2d pour avoir un effet de perspective crédible"""

class tir :
    def __init__(self):
        self.longueur,self.largeur,self.hauteur = 1,0.5,0.5 #longueur, largeur, hauteur
        self.x,self.y,self.z = PCAM[0]-self.largeur/2,PCAM[1]-self.hauteur/2,PCAM[2] # le tir par du vaisseaux, donc de PCAM
        self.horloge = 0

        #matrice des segmenst du tir, on considère que le projectile est un pavé droit
        self.matrice_segment = [[[self.x,self.y,self.z],[self.x,self.y+self.hauteur,self.z]]#1
                                ,[[self.x,self.y+self.hauteur,self.z],[self.x+self.largeur,self.y+self.hauteur,self.z]]#2
                                ,[[self.x+self.largeur,self.y+self.hauteur,self.z],[self.x+self.largeur,self.y,self.z]]#3
                                ,[[self.x+self.largeur,self.y,self.z],[self.x,self.y,self.z]]#4
                                ,[[self.x,self.y,self.z],[self.x,self.y,self.z+self.longueur]]#5
                                ,[[self.x,self.y+self.hauteur,self.z],[self.x,self.y+self.hauteur,self.z+self.longueur]]#6
                                ,[[self.x+self.largeur,self.y+self.hauteur,self.z],[self.x+self.largeur,self.y+self.hauteur,self.z+self.longueur]]#7
                                ,[[self.x+self.largeur,self.y,self.z],[self.x+self.largeur,self.y,self.z+self.longueur]]#8
                                ,[self.x,self.y,self.z+self.longueur],[self.x,self.y+self.hauteur,self.z+self.longueur]#9
                                ,[[self.x,self.y+self.hauteur,self.z+self.longueur],[self.x+self.largeur,self.y+self.hauteur,self.z+self.longueur]]#10
                                ,[[self.x+self.largeur,self.y+self.hauteur,self.z+self.longueur],[self.x+self.largeur,self.y,self.z+self.longueur]]#11
                                ,[[self.x+self.largeur,self.y,self.z+self.longueur],[self.x,self.y,self.z+self.longueur]]#12
                                ]



        
    def actualiser(self):
        self.z += 0.5
        #on met a jour la position du tir qui se déplace uniquement sur z
        self.matrice_segment = [[[self.x,self.y,self.z],[self.x,self.y+self.hauteur,self.z]]#1
                                ,[[self.x,self.y+self.hauteur,self.z],[self.x+self.largeur,self.y+self.hauteur,self.z]]#2
                                ,[[self.x+self.largeur,self.y+self.hauteur,self.z],[self.x+self.largeur,self.y,self.z]]#3
                                ,[[self.x+self.largeur,self.y,self.z],[self.x,self.y,self.z]]#4
                                ,[[self.x,self.y,self.z],[self.x,self.y,self.z+self.longueur]]#5
                                ,[[self.x,self.y+self.hauteur,self.z],[self.x,self.y+self.hauteur,self.z+self.longueur]]#6 
                                ,[[self.x+self.largeur,self.y+self.hauteur,self.z],[self.x+self.largeur,self.y+self.hauteur,self.z+self.longueur]]#7
                                ,[[self.x+self.largeur,self.y,self.z],[self.x+self.largeur,self.y,self.z+self.longueur]]#8
                                ,[[self.x,self.y,self.z+self.longueur],[self.x,self.y+self.hauteur,self.z+self.longueur]]#9
                                ,[[self.x,self.y+self.hauteur,self.z+self.longueur],[self.x+self.largeur,self.y+self.hauteur,self.z+self.longueur]]#10
                                ,[[self.x+self.largeur,self.y+self.hauteur,self.z+self.longueur],[self.x+self.largeur,self.y,self.z+self.longueur]]#11
                                ,[[self.x+self.largeur,self.y,self.z+self.longueur],[self.x,self.y,self.z+self.longueur]]] #12
        self.horloge +=1
        if self.horloge >= 60:
            #tir_actif.remove(next(t for t in tir_actif if t == self)) 
            tir_actif.remove(self)
        return self.matrice_segment





class champ_de_vue : 
    def __init__(self, focale = F):
        self.focale = focale
        self.aspect = LARGEUR/HAUTEUR #ratio de la fenetre
        self.H_FOV = 2 * math.atan(self.aspect * math.tan(V_FOV/2))
        self.near = 0.05
    
    #calcul du frustum de vue ( une sorte de trapèze en 3d qui correspond a ce que l'on doit afficher a l'ecran)sert uniquement a vérifié si il n'y a pas de problème

    def calcfrustrum(self,dist):
        self.far,self.near  = dist,0.05 #distance minimale et maximale du frustum
        self.demilargeurNEAR,self.demihauteurNEAR = self.near *self.aspect * math.tan(H_FOV/2), self.near * math.tan(V_FOV/2) # variables qui ne servent uniquement a faciliter self.matricefrustum
        self.demilargeurFAR,self.demihauteurFAR = self.far *self.aspect * math.tan(H_FOV/2), self.far * math.tan(V_FOV/2)
        self.matricefrustum = [[[PCAM[0]-self.demilargeurNEAR,PCAM[1]-self.demihauteurNEAR,PCAM[2]-self.near], #NEAR
                                 [PCAM[0]-self.demilargeurNEAR,PCAM[1]+self.demihauteurNEAR,PCAM[2]-self.near],
                                 [PCAM[0]+self.demilargeurNEAR,PCAM[1]+self.demihauteurNEAR,PCAM[2]-self.near],
                                 [PCAM[0]+self.demilargeurNEAR,PCAM[1]-self.demihauteurNEAR,PCAM[2]-self.near]],
                                 #FAR
                                    [[PCAM[0]-self.demilargeurFAR,PCAM[1]-self.demihauteurFAR,PCAM[2]-self.far],
                                  [PCAM[0]-self.demilargeurFAR,PCAM[1]+self.demihauteurFAR,PCAM[2]-self.far],
                                  [PCAM[0]+self.demilargeurFAR,PCAM[1]+self.demihauteurFAR,PCAM[2]-self.far],
                                  [PCAM[0]+self.demilargeurFAR,PCAM[1]-self.demihauteurFAR,PCAM[2]-self.far]]]
        return self.matricefrustum




    def points_afficher(self,matrice,points = True): 

            """ prends une matrice de points[[face1],[face2]] pour un pave droit et en fais une matrice de segments[[segment1],[segment2],[segment3],[segment4],[segment5],[segment6],[segment7],etc....] a afficher"""
            if points == True : #matrice de points ou de segments
                self.matricepoints,self.matricesegments,self.matricerelat = matrice,champ_de_vue.arretiser(matrice), []
            else: self.matricepoints,self.matricesegments,self.matricerelat = matrice,matrice, []

            for p1,p2 in self.matricesegments :
                
                self.matricerelat.append([[p1[i] - PCAM[i] for i in range(3)],[p2[i] - PCAM[i] for i in range(3)]]) #position relative par rapport a la camera



            self.matricefinale = []
            for p1,p2 in self.matricerelat :
                if p1[2] < self.near and p2[2] < self.near : continue
                elif p1[2] >= self.near and p2[2] >= self.near :  
                    
                    
                    self.matricefinale.append([p1,p2]) #on calcule la position des poitns dans le champs de vue pour éviter d'avoir des traits partouts
                else : 
                    test = (self.near - p1[2])/(p2[2] - p1[2])
                    position_coupe = [p1[l] + test * (p2[l] - p1[l]) for l in range(3)] #bug ici résolu, l'affichage fonctionne
                    if p1[2] < self.near: self.matricefinale.append([position_coupe, p2])
                    else: self.matricefinale.append([p1, position_coupe])

            self.matricefinale2d = []
            for p1, p2 in self.matricefinale : #projection 2d des segment
                self.matricefinale2d.append(([int(cx + F * p1[0]/ p1[2]), int(cy - F * p1[1]/p1[2])],[int(cx + F * p2[0]/ p2[2]), int(cy - F * p2[1]/p2[2])]))
            return self.matricefinale2d
            













            

            

    def arretiser(matrice): # on transforme la matrice de points en une matrice avec des segments représentants les arrêtes
        arrete = []
        for i in range(2):
            for t in range(4):
                arrete.append([matrice[i][t], matrice[i][(t + 1) % 4]])
        for l in range(4):
            arrete.append([matrice[0][l], matrice[1][l]])
        return arrete



#           2-----3     positions des points dans l'ordre 
#           |     |     on fais basgauvhe,hautgauche,hautdroite,basdroite
#           1-----4
#
#           
#
#
#                           --F
#                   ----------F
#           N-----------------F                 N -> Near F-> Far on a 2 faces première face correspond a l'écran c'est le near
#           |                                   deuxième face correspond a la fin du champ de vision, on ne vois pas ce qui est derrière, c'est le Far
#           N-----------------F
#                   ----------F
#                           --F


