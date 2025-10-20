# views/console_view.py

class ConsoleView:
    @staticmethod
    def display_result(result):
        actions = result["best_combo"]
        if not actions:
            print("Aucune action sélectionnée.")
            return
        method = result.get("method", "Force Brute")
        print(f"\n===== Résultats {method} =====")
        for a in actions:
            print(f"- {a.id} | coût={a.cost} | profit={a.profit:.2f}")
        print(f"\nCoût total : {result['best_cost']} F CFA")
        print(f"Profit total : {result['best_profit']:.2f} F CFA")
        combos_tested = result.get("combos_tested")
        if combos_tested is not None:
            print(f"Combinaisons testées : {combos_tested}")
        print(f"Temps d’exécution : {result['duration']:.4f} s")
        print("===============================")
