# risk.py

def calculate_risk(attendance, marks, assignment, fee):

    score = 0

    if attendance < 75:
        score += 30

    if marks < 40:
        score += 30

    if assignment == "Pending":
        score += 20

    if fee == "Pending":
        score += 20

    if score <= 30:
        return "Low"

    elif score <= 60:
        return "Medium"

    elif score <= 80:
        return "High"

    else:
        return "Critical"