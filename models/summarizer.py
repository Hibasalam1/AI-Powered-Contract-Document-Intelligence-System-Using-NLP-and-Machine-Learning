import re

def generate_summary(text):

    summary = []

    # Document Type
    doc_type = re.search(
        r'([A-Z ]+AGREEMENT)',
        text
    )

    if doc_type:
        summary.append(
            f"This {doc_type.group(1).title()} is"
        )

    # Parties
    parties = re.search(
        r'between\s+(.*?)\(".*?"\),\s+and\s+(.*?)\(".*?"\)',
        text,
        re.IGNORECASE | re.DOTALL
    )

    if parties:

        party1 = parties.group(1).strip().replace("\n", " ")
        party2 = parties.group(2).strip().replace("\n", " ")

        summary.append(
            f"between {party1} and {party2}."
        )

    # Contract Value
    money = re.search(
        r'₹[\d,]+',
        text
    )

    if money:

        summary.append(
            f"The contract value is {money.group()}."
        )

    # Duration
    duration = re.search(
        r'within\s+(\d+\s+calendar\s+days)',
        text,
        re.IGNORECASE
    )

    if duration:

        summary.append(
            f"The project duration is {duration.group(1)}."
        )

    # Clauses
    clauses = []

    if "confidentiality" in text.lower():
        clauses.append("Confidentiality")

    if "data protection" in text.lower():
        clauses.append("Data Protection")

    if "intellectual property" in text.lower():
        clauses.append("Intellectual Property")

    if "termination" in text.lower():
        clauses.append("Termination")

    if clauses:

        summary.append(
            "Important clauses include "
            + ", ".join(clauses)
            + "."
        )

    return " ".join(summary)