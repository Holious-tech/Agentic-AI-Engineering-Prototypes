class DecisionEngine:
    def __init__(self, rules):
        self.rules = rules  # e.g., {"if temp > 30": "Turn on AC"}

    def decide(self, context):
        for condition, action in self.rules.items():
            if eval(condition, {}, context):
                return action
        return "No decision"

# Demo
if __name__ == "__main__":
    rules = {"context.get('temp', 0) > 30": "Activate cooling"}
    engine = DecisionEngine(rules)
    context = {"temp": 35}
    print(engine.decide(context))
