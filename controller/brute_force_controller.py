# controllers/brute_force_controller.py

import csv
from itertools import combinations
from time import perf_counter
from models.action_model import Action

BUDGET = 500_000  # en F CFA

class BruteForceController:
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

            # map headers to standard keys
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
                    # handle percentage formats like "5%" or numeric like 12.25 (percent)
                    if raw_pct.endswith("%"):
                        profit_pct = float(raw_pct[:-1].replace(",", ".")) / 100.0
                    else:
                        profit_pct = float(raw_pct.replace(",", "."))
                        if profit_pct > 1:
                            profit_pct = profit_pct / 100.0
                    # cost integer
                    cost = int(float(raw_cost.replace(",", ".")))
                    if cost <= 0 or profit_pct <= 0:
                        continue
                    actions.append(Action(raw_id, cost, profit_pct))
                except Exception:
                    continue
        return actions

    def solve(self):
        """Force brute pour trouver la meilleure combinaison d'actions."""
        n = len(self.actions)
        best_profit = 0
        best_cost = 0
        best_combo = []
        combos_tested = 0
        start = perf_counter()

        for r in range(n + 1):
            for combo in combinations(self.actions, r):
                combos_tested += 1
                total_cost = sum(a.cost for a in combo)
                if total_cost > BUDGET:
                    continue
                total_profit = sum(a.profit for a in combo)
                if total_profit > best_profit:
                    best_profit = total_profit
                    best_cost = total_cost
                    best_combo = combo

        duration = perf_counter() - start
        result = {
            "best_combo": best_combo,
            "best_cost": best_cost,
            "best_profit": best_profit,
            "combos_tested": combos_tested,
            "duration": duration
        }
        return result
