from collections import Counter

def detect_risks(words):

    risk_categories = {

        "Termination Risk": [
            "termination",
            "terminate",
            "breach",
            "cancel"
        ],

        "Financial Risk": [
            "liability",
            "indemnification",
            "indemnify",
            "penalty",
            "damages"
        ],

        "Confidentiality Risk": [
            "confidentiality",
            "confidential",
            "non-disclosure"
        ],

        "Data Security Risk": [
            "data",
            "security",
            "protection",
            "breach"
        ],

        "Legal Risk": [
            "arbitration",
            "dispute",
            "governing",
            "law"
        ]
    }

    risks = []

    word_counts = Counter(words)

    risk_score = 0

    for category, keywords in risk_categories.items():

        count = 0

        for keyword in keywords:
            count += word_counts.get(keyword, 0)

        if count > 0:

            risks.append(
                f"{category} detected ({count} related terms found)"
            )

            risk_score += count

    if risk_score >= 10:
        risk_level = "HIGH"

    elif risk_score >= 5:
        risk_level = "MEDIUM"

    else:
        risk_level = "LOW"

    return {
        "risks": risks,
        "score": risk_score,
        "level": risk_level
    }