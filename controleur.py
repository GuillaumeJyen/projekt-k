from donnees import *
import pygame


class Controleur:
    #controleur ici, utilisez la variables Pcam pour faire les déplacements Pcam est une liste Pcam = [0,0,0](x,y,z) ici on se déplacera seulement sur X et Y le déplacements sur Z sera constant
    def __init__(self): #iniatialise les déplacement 
        self.droite = False #j'ai mis des booléin car on n'est plus obligée de spamer les touche pour ce déplacer/ on peut les maintenir 
        self.gauche = False
        self.haut = False
        self.bas = False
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
            PCAM[1] -= 0.1
        if self.bas== True:
            PCAM[1] += 0.1
        if self.gauche== True:
            PCAM[0] += 0.1
        if self.droite== True:
            PCAM[0] -= 0.1