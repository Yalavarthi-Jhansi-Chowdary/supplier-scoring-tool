# Supplier Scoring Tool
# Author: Jhansi Chowdary Yalavarthi
# Scores and ranks suppliers by cost, delivery, and quality

# --- Supplier data (scores out of 10) ---
suppliers = [
    {"name": "Supplier A", "cost": 8, "delivery": 6, "quality": 9},
    {"name": "Supplier B", "cost": 6, "delivery": 9, "quality": 7},
    {"name": "Supplier C", "cost": 9, "delivery": 7, "quality": 6},
    {"name": "Supplier D", "cost": 7, "delivery": 8, "quality": 8},
]

# --- Weights: must add up to 1.0 ---
# Change these to match your company's priorities
weights = {"cost": 0.40, "delivery": 0.30, "quality": 0.30}

# --- Calculate weighted score ---
for s in suppliers:
    s["score"] = round(
        s["cost"] * weights["cost"] +
        s["delivery"] * weights["delivery"] +
        s["quality"] * weights["quality"], 2
    )

# --- Sort and print results ---
ranked = sorted(suppliers, key=lambda x: x["score"], reverse=True)

print("=" * 50)
print("       SUPPLIER RANKING REPORT")
print("=" * 50)
for i, s in enumerate(ranked, 1):
    print(f"{i}. {s['name']:<12} Score: {s['score']}")
print("=" * 50)
print(f"✅ Best: {ranked[0]['name']}   ❌ Weakest: {ranked[-1]['name']}")
