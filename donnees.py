import math


LARGEUR,HAUTEUR = 800,600 #dimensions de l'ecran
aspect = LARGEUR/HAUTEUR
PCAM = [0,0,0] #position de la camera dans l'ordre x,y,z
V_FOV = 60 #FOV vertical en degrès
H_FOV = 2 * math.atan(aspect * math.tan(V_FOV/2)) #FOV Horizontal
NEAR,FAR = 0.1,30
F = (HAUTEUR/2)/(math.tan(V_FOV/2)) #distance focale de la camera

