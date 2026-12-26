import math


LARGEUR,HAUTEUR = 800,600 #dimensions de l'ecran
aspect = LARGEUR/HAUTEUR
PCAM = [0,0,0] #position de la camera dans l'ordre x,y,z
V_FOV = 60 #FOV vertical en degrès
H_FOV = 2 * math.atan(aspect * math.tan(V_FOV/2)) #FOV Horizontal
NEAR,FAR = 0.1,30
F = (HAUTEUR/2)/(math.tan(V_FOV/2)) #distance focale de la camera

tir_compteur = 0
tir_actif = []
#______________________________###COULEURS EN RGB###________________________________________________
noir = (0,0,0)
rouge= (255,0,0)
bleu_clair = (23, 168, 251)
jaune = (234, 255, 68)

objets_murs = []
for x in range(-21,21,41):
    for y in range(-20,20,1):
        for z in range(50):
            objets_murs.append(["pave"+ "D"+ str(y)+str(z) if x == 3 else "pave"+"G"+ str(y)+str(z),0.5,1,1,x,y,z*0.5])
objets_murs2 = []
for x in range(-21,21,41):
    for y in range(-20,20,1):
        for z in range(50):
            objets_murs2.append(["pave"+ "D"+ str(y)+str(z)+str(2) if x == 3 else "pave"+"G"+ str(y)+str(z)+str(2),0.5,1,1,x,y,z*0.5])