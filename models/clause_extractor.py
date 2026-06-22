def extract_clauses(text):

    text = text.lower()

    clauses = []

    if "confidentiality" in text:
        clauses.append("Privacy and Confidentiality")

    if "intellectual property" in text:
        clauses.append("Ownership of Work and Ideas")

    if "termination" in text:
        clauses.append("Agreement Ending Conditions")

    if "liability" in text:
        clauses.append("Responsibilities and Obligations")

    if "indemnification" in text:
        clauses.append("Protection Against Losses")

    if "force majeure" in text:
        clauses.append("Unexpected Events and Emergencies")

    if "dispute resolution" in text:
        clauses.append("Solving Disagreements")

    if "governing law" in text:
        clauses.append("Legal Rules and Regulations")

    return clauses