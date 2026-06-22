import re


def answer_question(question, text):

    question = question.lower()

    # Effective Date
    if "effective date" in question:

        match = re.search(
            r'Effective Date:\s*(.*)',
            text,
            re.IGNORECASE
        )

        if match:
            return match.group(1).strip()

    # Contract Value / Salary / Fee
    elif any(word in question for word in [
        "salary",
        "fee",
        "payment",
        "contract value",
        "amount",
        "price",
        "cost"
    ]):

        match = re.search(
            r'₹\s*[\d,]+',
            text
        )

        if match:
            return match.group()

        return "Amount not found."

    # Parties Involved
    elif any(word in question for word in [
        "parties",
        "party",
        "involved"
    ]):

        match = re.search(
            r'between\s+(.*?)\(".*?"\)\s*,?\s*and\s+(.*?)\(".*?"\)',
            text,
            re.IGNORECASE | re.DOTALL
        )

        if match:

            party1 = match.group(1).strip().replace("\n", " ")
            party2 = match.group(2).strip().replace("\n", " ")

            return f"{party1} and {party2}"

        return "Parties information not found."

    # Agreement Purpose
    elif "agreement about" in question or "purpose" in question:

        purpose_match = re.search(
            r'PURPOSE(.*?)(?:\n\s*\d+\.|\Z)',
            text,
            re.IGNORECASE | re.DOTALL
        )

        if purpose_match:

            purpose = purpose_match.group(1)

            purpose = purpose.replace("\n", " ")

            return purpose[:300]

        return "Purpose not found."

    # Key Obligations
    elif any(word in question for word in [
        "obligation",
        "obligations",
        "responsibilities",
        "duties"
    ]):

        if "scope of work" in text.lower():
            return "Refer to the Scope of Work section which contains the primary responsibilities and obligations."

        elif "job responsibilities" in text.lower():
            return "Refer to the Job Responsibilities section which contains the employee duties and obligations."

        elif "consulting services" in text.lower():
            return "Refer to the Consulting Services section which contains the consultant obligations."

        return "Responsibilities section found in the document."

    # Duration / Timeline
    elif any(word in question for word in [
        "duration",
        "timeline",
        "term",
        "period"
    ]):

        match = re.search(
            r'(\d+\s+calendar\s+days)',
            text,
            re.IGNORECASE
        )

        if match:
            return match.group(1)

        match = re.search(
            r'period of\s+(\d+\s+months)',
            text,
            re.IGNORECASE
        )

        if match:
            return match.group(1)

        return "Duration information not found."

    # Risk Questions
    elif "risk" in question:

        risks = []

        if "termination" in text.lower():
            risks.append("Termination Risk")

        if "confidential" in text.lower():
            risks.append("Confidentiality Risk")

        if "data" in text.lower():
            risks.append("Data Security Risk")

        if "payment" in text.lower():
            risks.append("Financial Risk")

        if "legal" in text.lower():
            risks.append("Legal Risk")

        if risks:
            return ", ".join(risks)

        return "No major risks identified."

    # Client
    elif "client" in question:

        match = re.search(
            r'between\s+(.*?)\("Client"\)',
            text,
            re.IGNORECASE | re.DOTALL
        )

        if match:
            return match.group(1).strip()

    # Developer
    elif "developer" in question:

        match = re.search(
            r'and\s+(.*?)\("Developer"\)',
            text,
            re.IGNORECASE | re.DOTALL
        )

        if match:
            return match.group(1).strip()

    # Employee
    elif "employee" in question:

        match = re.search(
            r'and\s+(.*?)\("Employee"\)',
            text,
            re.IGNORECASE | re.DOTALL
        )

        if match:
            return match.group(1).strip()

    # Employer
    elif "employer" in question:

        match = re.search(
            r'between\s+(.*?)\("Employer"\)',
            text,
            re.IGNORECASE | re.DOTALL
        )

        if match:
            return match.group(1).strip()

    # Consultant
    elif "consultant" in question:

        match = re.search(
            r'and\s+(.*?)\("Consultant"\)',
            text,
            re.IGNORECASE | re.DOTALL
        )

        if match:
            return match.group(1).strip()

    # Fallback Search
    sentences = re.split(r'[.!?]\s+', text)

    best_sentence = ""
    max_score = 0

    question_words = [
        word.lower()
        for word in question.split()
        if len(word) > 2
    ]

    for sentence in sentences:

        sentence_lower = sentence.lower()

        score = sum(
            1 for word in question_words
            if word in sentence_lower
        )

        if score > max_score:
            max_score = score
            best_sentence = sentence.strip()

    if best_sentence and max_score > 0:

        if len(best_sentence) > 400:
            best_sentence = best_sentence[:400] + "..."

        return best_sentence

    return "Answer not found."