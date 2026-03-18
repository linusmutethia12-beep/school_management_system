def generate_comment(score):

    if score >= 80:
        return "Excellent performance. Keep up the good work."

    elif score >= 60:
        return "Good work. Continue working hard."

    elif score >= 40:
        return "Fair performance. More effort needed."

    else:
        return "Needs serious improvement and more practice."