# controllers/optimized_controller.py

from models.action_model import Action
import csv
from time import perf_counter

BUDGET = 500_000  # F CFA

class OptimizedController:
    def __init__(self, csv_path):
        self.csv_path = csv_path
        self.actions = self.load_actions()

    def load_actions(self):
        """Lit le fichier CSV et crée des objets Action."""
        actions = []
        with open(self.csv_path, "r", encoding="utf-8", newline="") as f:
            sample = f.read(4096)
            f.seek(0)
            try:
                dialect = csv.Sniffer().sniff(sample, delimiters=[",", ";", "\t"]) 
            except Exception:
                dialect = csv.get_dialect("excel")
            reader = csv.DictReader(f, dialect=dialect)

            def norm_header(h):
                return h.strip().lower()

            header_map = {}
            for h in reader.fieldnames or []:
                hn = norm_header(h)
                if hn in ("id", "name", "action", "actions"):
                    header_map["id"] = h
                elif "price" in hn or "cost" in hn or "cout" in hn or "coût" in hn:
                    header_map["cost"] = h
                elif "profit" in hn or "bénéfice" in hn:
                    header_map["profit_pct"] = h

            for row in reader:
                try:
                    raw_id = row.get(header_map.get("id", "id"), "").strip()
                    raw_cost = str(row.get(header_map.get("cost", "cost"), "")).strip().replace(" ", "")
                    raw_pct = str(row.get(header_map.get("profit_pct", "profit_pct"), "")).strip()
                    if not raw_id or not raw_cost or not raw_pct:
                        continue
                    if raw_pct.endswith("%"):
                        profit_pct = float(raw_pct[:-1].replace(",", ".")) / 100.0
                    else:
                        profit_pct = float(raw_pct.replace(",", "."))
                        if profit_pct > 1:
                            profit_pct = profit_pct / 100.0
                    cost = int(float(raw_cost.replace(",", ".")))
                    if cost <= 0 or profit_pct <= 0:
                        continue
                    actions.append(Action(raw_id, cost, profit_pct))
                except Exception:
                    continue
        return actions

    def solve(self):
        """Résolution optimisée par programmation dynamique (0/1 knapsack)."""
        n = len(self.actions)
        start = perf_counter()

        dp = [0.0] * (BUDGET + 1)
        parent_item = [-1] * (BUDGET + 1)
        parent_prev_b = [-1] * (BUDGET + 1)

        for i in range(n):
            cost = self.actions[i].cost
            profit = self.actions[i].profit
            if cost > BUDGET or cost <= 0 or profit <= 0:
                continue
            for b in range(BUDGET, cost - 1, -1):
                cand = dp[b - cost] + profit
                if cand > dp[b]:
                    dp[b] = cand
                    parent_item[b] = i
                    parent_prev_b[b] = b - cost

        # Choisir la capacité qui atteint le meilleur profit (pas forcément exactement BUDGET)
        best_b = 0
        best_profit = 0.0
        for cap in range(BUDGET + 1):
            if dp[cap] > best_profit:
                best_profit = dp[cap]
                best_b = cap

        # Reconstruction via parent pointers depuis best_b
        b = best_b
        chosen_idx = []
        while b >= 0 and parent_item[b] != -1:
            i = parent_item[b]
            chosen_idx.append(i)
            b = parent_prev_b[b]

        chosen_idx.reverse()
        chosen_actions = [self.actions[i] for i in chosen_idx]
        total_cost = sum(a.cost for a in chosen_actions)
        duration = perf_counter() - start

        return {
            "best_combo": chosen_actions,
            "best_cost": total_cost,
            "best_profit": best_profit,
            "duration": duration,
            "method": "Programmation dynamique"
        }
