#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Aug 25 13:59:48 2025

@author: serine
"""

print("coucou !")

#la cible
import random
def verifie(prix_a_trouver,essai):
    if prix_a_trouver==essai :
        print("Bravo !")
        return 0
    elif prix_a_trouver < essai:
        print("Trop élevé...")
        return 1 
    else:
        print("Trop peu...")
        return -1
    
prix_a_trouver = random.randint(1,1)

print("prix à trouver: (prix_a_trouver)")

for i in range (5):

    #L'essai
    essai = input("Votre proposition (entre 1 et 10):")
    try:
        essai= int(essai)
    except ValueError as exception:
        print("Erreur de saisi")
        print(f"message de Python: {exception}")
        continue
    # La comparaison
    if verifie(prix_a_trouver,essai)==0:
        break
print("fin du jeu")
