# (income in thousands, credit score, existing debt in thousands, actual approval)
DATA = [(60, 750, 5, 1), (25, 580, 10, 0), (80, 690, 40, 0), (45, 720, 8, 1),
        (30, 710, 2, 1), (90, 800, 10, 1), (50, 640, 5, 1), (20, 500, 1, 0)]

def classify(income, credit, debt):
    return int(credit >= 650 and income >= 30 and debt / income < 0.4)

pairs = [(row[3], classify(*row[:3])) for row in DATA]
tp, fp, fn = pairs.count((1, 1)), pairs.count((0, 1)), pairs.count((1, 0))
precision = tp / (tp + fp)
recall = tp / (tp + fn)
f1 = 2 * precision * recall / (precision + recall)
print(f"Precision={precision:.2f} Recall={recall:.2f} F1={f1:.2f}")
