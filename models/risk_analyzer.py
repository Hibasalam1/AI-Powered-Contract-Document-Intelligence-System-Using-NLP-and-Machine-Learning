def detect_risks(text):

    text = text.lower()

    high_risk = []
    medium_risk = []
    low_risk = []

    # High Risk

    if "termination" in text:
        high_risk.append(
            "Early termination clause detected"
        )

    if "liability" in text:
        high_risk.append(
            "Liability limitation clause present"
        )

    if "indemnification" in text:
        high_risk.append(
            "Indemnification obligations detected"
        )

    # Medium Risk

    if "confidentiality" in text:
        medium_risk.append(
            "Confidentiality obligations present"
        )

    if "data protection" in text:
        medium_risk.append(
            "Data protection requirements included"
        )

    if "non-compete" in text:
        medium_risk.append(
            "Non-compete restrictions found"
        )

    # Low Risk

    if "governing law" in text:
        low_risk.append(
            "Governing law clause included"
        )

    if "force majeure" in text:
        low_risk.append(
            "Force majeure clause detected"
        )

    risks = {
        "High Risk": high_risk,
        "Medium Risk": medium_risk,
        "Low Risk": low_risk
    }

    return risks