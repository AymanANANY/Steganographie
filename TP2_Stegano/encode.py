# coding: utf8
from stegano import *

# charge le fichier à cacher
size, message = image_load('message.jpg')

# charge le fichier servant à cacher
size2, mask = image_load('mask.jpg')

# verifie que les deux ont la même taille
assert size == size2

# crée une nouvelle image de résultat
result = image_new(size)

# ici votre code d'encodage
for i in range(len(message)):
    # 4 bits de poids fort du masque : abcd0000
    cover_high4 = high(mask[i], 4)

    # 4 bits de poids fort du message -> 0000ijkl
    msg_low4 = high(message[i], 4) >> 4

    # fusion : abcd0000 | 0000ijkl = abcdijkl
    result[i] = cover_high4 | msg_low4
# sauvegarde l'image
image_save(result, size, 'resultat.png')
