def combine(a, b):
    """MYCIN rule for two positive confidence factors."""
    return a + b * (1 - a)

evidence = {"fever": 0.9, "cough": 0.8, "body_ache": 0.6}
rules = [(["fever", "cough"], 0.7), (["fever", "body_ache"], 0.6)]

total = 0
for conditions, strength in rules:
    cf = min(evidence[c] for c in conditions) * strength
    total = combine(total, cf)
    print(f"{conditions} -> flu, CF = {cf:.2f}")
print(f"Combined CF for flu = {total:.2f}")
