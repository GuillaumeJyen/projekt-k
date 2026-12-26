import affichage
from donnees import *
import pygame
from modele import *
from affichage import *

class Controleur:
    #controleur ici, utilisez la variables Pcam pour faire les déplacements Pcam est une liste Pcam = [0,0,0](x,y,z) ici on se déplacera seulement sur X et Y le déplacements sur Z sera constant
    def __init__(self): #iniatialise les déplacement 
        self.droite = False #j'ai mis des booléin car on n'est plus obligée de spamer les touche pour ce déplacer/ on peut les maintenir 
        self.gauche = False
        self.haut = False
        self.bas = False
        self.tire = False
        self.ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
    def control(self,event):#modifer les variables de déplacement quand la touche est préssé ou relaché 
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                self.haut =True 
            if event.key == pygame.K_s:
                self.bas=True     
            if event.key == pygame.K_q:
                self.gauche = True     
            if event.key == pygame.K_d:
                self.droite = True
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_z:
                self.haut = False
            if event.key == pygame.K_s:
                self.bas = False
            if event.key == pygame.K_q:
                self.gauche = False
            if event.key == pygame.K_d:
                self.droite = False
    def deplacement(self): #déplace la caméra PCAM en fonction des variables 
        if self.haut== True:
            PCAM[1] -= 0.3
        if self.bas== True:
            PCAM[1] += 0.3
        if self.gauche== True:
            PCAM[0] += 0.3
        if self.droite== True:
            PCAM[0] -= 0.3
        PCAM[0] = max(-20,min(20,PCAM[0])) #limite les déplacement de l'axe x pour pas aller trop loin
        PCAM[1] = max(-20,min(20,PCAM[1])) #pareil pour le y

    def TIRE (self,event):#modifie la variables de tire quand le clique gauche est pressé ou relaché
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                global tir_compteur
                tir_compteur += 1
                temp = "tir"+str(tir_compteur)
                temp = tir()
                global tir_actif
                tir_actif.append(temp)
                self.tire =True
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:  
                self.tire = False
    def dessiner_TIRE(self):#dessine un "laser" du bas de l'écran jusqu'au curseur de la souris quand on apuie/maintient clique gauche
        if self.tire == True:
            
            self.x=PCAM[0]+LARGEUR/2
            self.y=PCAM[1]+HAUTEUR #pour qu'il parte du bas de l'écran 
            pos_souris = pygame.mouse.get_pos() #prendre la position de la souris
            pygame.draw.line(self.ecran, (255, 0, 0), (self.x, self.y), pos_souris, 2) #dessiner le laser
            