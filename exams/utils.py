def calculate_grade(score):

    if score >= 90:
        return "EE"
    elif score >= 75:
        return "ME"
    elif score >= 50:
        return "AE"
    elif score >= 40:
        return "BE"
    else:
        return "Below Expectation"