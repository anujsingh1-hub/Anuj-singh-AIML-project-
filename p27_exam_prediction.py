def predict(attendance, internal):
    """attendance in %, internal marks out of 40"""
    score = 0.4 * attendance + 0.6 * (internal / 40 * 100)
    if attendance < 75:
        return "At risk (low attendance)"
    return "Pass" if score >= 50 else "Fail"

a = float(input("Attendance %: "))
m = float(input("Internal marks (out of 40): "))
print("Prediction:", predict(a, m))
