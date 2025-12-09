import random
import time

case_vide = " "
tableau_de_jeu = [case_vide for _ in range(9)]
remplissage = ("1️⃣ ", "2️⃣ ", "3️⃣ ", "4️⃣ ", "5️⃣ ", "6️⃣ ", "7️⃣ ", "8️⃣ ", "9️⃣ ")
nombre_joueurs = ["1 joueur", "2 joueurs"]
symboles = ("❌", "⭕")
joueur = symboles[0]

def affichage_tableau():
    print("+----+----+----+")
    for i in range(9):
        print("|", tableau_de_jeu[i] if tableau_de_jeu[i] != case_vide else remplissage[i], end=" ")
        if i % 3 == 2:
            print("|")
            print("+----+----+----+")

def adversaire():
    while True:
        try:
            choix_adversaire = int(input("Veuillez entrer un nombre de joueurs (1 ou 2) : "))
            if choix_adversaire in [1, 2]:
                print(f"Nombre joueur choisi : {nombre_joueurs[choix_adversaire - 1]}.")
                return choix_adversaire
            else:
                print("Veuillez entrer 1 ou 2.")
        except ValueError:
            print("Veuillez entrer un nombre valide (1 ou 2).")

def coup_ordinateur():
    cases_disponibles = [i for i in range(9) if tableau_de_jeu[i] == case_vide]
    if cases_disponibles:
        coup = random.choice(cases_disponibles)
        tableau_de_jeu[coup] = joueur

affichage_tableau()
mode = adversaire()

while True:
    
    if mode == 2 or (mode == 1 and joueur == symboles[0]):
        try:
            choix_joueur = int(input("Veuillez entrer un nombre entre 1 et 9 : "))
            if choix_joueur < 1 or choix_joueur > 9:
                print("Nombre invalide, réessayez.")
                continue
            if tableau_de_jeu[choix_joueur - 1] != case_vide:
                print("Case déjà prise, réessayez !")
                continue
            tableau_de_jeu[choix_joueur - 1] = joueur
        except ValueError:
            print("Mauvaise entrée, réessayez.")
            continue

    else:
        print("Voici le coup de l'ordinateur :")
        time.sleep(2)
        coup_ordinateur()

    if (tableau_de_jeu[0] == tableau_de_jeu[1] == tableau_de_jeu[2] != case_vide or
        tableau_de_jeu[3] == tableau_de_jeu[4] == tableau_de_jeu[5] != case_vide or
        tableau_de_jeu[6] == tableau_de_jeu[7] == tableau_de_jeu[8] != case_vide or
        tableau_de_jeu[0] == tableau_de_jeu[3] == tableau_de_jeu[6] != case_vide or
        tableau_de_jeu[1] == tableau_de_jeu[4] == tableau_de_jeu[7] != case_vide or
        tableau_de_jeu[2] == tableau_de_jeu[5] == tableau_de_jeu[8] != case_vide or
        tableau_de_jeu[0] == tableau_de_jeu[4] == tableau_de_jeu[8] != case_vide or
        tableau_de_jeu[2] == tableau_de_jeu[4] == tableau_de_jeu[6] != case_vide):

        affichage_tableau()

        print(f"Le joueur {joueur} gagne la partie !")

        break

    # Vérification de cases disponibles
    if case_vide not in tableau_de_jeu:
        print("Match nul !")
        affichage_tableau()
        break

    # Changement de joueur
    if joueur == symboles[0]:
        joueur = symboles[1]
    else:
        joueur = symboles[0]

    affichage_tableau()
