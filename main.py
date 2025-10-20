# main.py

import os
import sys
from controller.brute_force_controller import BruteForceController
from controller.optimized_controller import OptimizedController
from views.console_view import ConsoleView

def choisir_fichier():
    fichiers = {
        "1": "data/data_test.csv",
        "2": "data/dataset1_python+P3.csv",
        "3": "data/dataset2_python+P3.csv",
    }
    print("\n=== Sélection du fichier de données ===")
    print("1. data_test.csv")
    print("2. dataset1_python+P3.csv")
    print("3. dataset2_python+P3.csv")
    while True:
        choix = input("Votre choix (1-3): ").strip()
        if choix in fichiers:
            return fichiers[choix]
        print("Choix invalide. Réessayez.")

if __name__ == "__main__":
    chemin_fichier = "data/data_test.csv"  # CSV existant dans le projet

    chemin_fichier = choisir_fichier()
    print("\n=== [1] Force Brute ===")
    brute_controller = BruteForceController(chemin_fichier)
    result_brute = brute_controller.solve()
    ConsoleView.display_result(result_brute)

    print("\n=== [2] Solution Optimisée (DP) ===")
    opt_controller = OptimizedController(chemin_fichier)
    result_opt = opt_controller.solve()
    ConsoleView.display_result(result_opt)
