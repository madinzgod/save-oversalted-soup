import os

plan = """1. Off the boil: ladle out 2 cups salty broth (3 if brutal); freeze it as seasoning, do not bin it.
2. Stir in the same amount of hot water (never salted stock) plus 1 cup rinsed beans or frozen peas. Simmer 5 minutes, then taste.
3. Got 10 minutes? Add 1 small diced potato or 1/2 cup rice; else skip.
4. Taste, then balance: 2 teaspoons lemon or vinegar, 1 tablespoon butter or cream, pinch of sugar only if tomato-based. Wait 1 minute; taste again.
5. Still salty? Swap out 1 more cup likewise, then serve over unsalted rice or bread.
Why: only dilution cuts salt, spreading it through unsalted food; acid and fat soften the edge."""

assert 1 <= len(plan) <= 780, len(plan)
assert len(plan.split()) <= 120, len(plan.split())

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(plan)
