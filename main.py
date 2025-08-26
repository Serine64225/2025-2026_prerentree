#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Aug 25 13:59:48 2025

@author: serine
"""

print("coucou !")

#la cible
import random
prix_a_trouver = random.randint(1,10)

print("prix à trouver: (prix_a_trouver)")

for i in range (5):

    #L'essai
    essai = input("Votre proposition (entre 1 et 10):")
    essai= int(essai)
    
    # La comparaison
    if prix_a_trouver == essai :
        print("Bravo !")
    elif prix_a_trouver < essai :
        print("Trop élevé...")
    else : 
        print("Trop peu...")

print("fin du jeu")
