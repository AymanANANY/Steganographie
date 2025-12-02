# coding: utf8
# chargement des fonctionnalité d'image ainsi que de low et high
from stegano import *

# charge le fichier
size, image = image_load('resultat.png')

# crée une nouvelle image de résultat
result = image_new(size)

# ici votre code de décodage
for i in range(len(image)):
    # on récupère les 4 bits de poids faible puis on les remonte en poids fort
    result[i] = low(image[i], 4) << 4
 

# sauvegarde l'image
image_save(result, size, 'resultat_decode.png')
