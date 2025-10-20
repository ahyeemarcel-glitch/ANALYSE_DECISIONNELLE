# models/action_model.py

class Action:
    def __init__(self, id, cost, profit_pct):
        self.id = id
        self.cost = cost
        self.profit_pct = profit_pct
        self.profit = cost * profit_pct  # profit absolu après 2 ans

    def __repr__(self):
        return f"{self.id} (coût={self.cost}, profit={self.profit:.2f})"
