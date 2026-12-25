# (humidity, temperature, weather)
DATA = [("high", "low", "rain"), ("high", "mild", "rain"), ("high", "low", "rain"),
        ("high", "hot", "sunny"), ("normal", "hot", "sunny"), ("normal", "mild", "sunny"),
        ("normal", "low", "rain"), ("normal", "hot", "sunny")]

def predict(humidity, temp):
    scores = {}
    for label in ("rain", "sunny"):
        rows = [r for r in DATA if r[2] == label]
        p_h = (sum(r[0] == humidity for r in rows) + 1) / (len(rows) + 2)  # Laplace
        p_t = (sum(r[1] == temp for r in rows) + 1) / (len(rows) + 3)
        scores[label] = len(rows) / len(DATA) * p_h * p_t
    total = sum(scores.values())
    return {k: round(v / total, 3) for k, v in scores.items()}

print(predict("high", "low"))
print(predict("normal", "hot"))
