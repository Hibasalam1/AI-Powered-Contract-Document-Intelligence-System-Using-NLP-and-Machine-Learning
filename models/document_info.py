import re

def extract_document_info(text):

    info = {}

    title_match = re.search(
        r'([A-Z ]+AGREEMENT)',
        text
    )

    if title_match:
        info["Document Type"] = title_match.group(1)

    date_match = re.search(
        r'Effective Date:\s*(.*)',
        text
    )

    if date_match:
        info["Effective Date"] = date_match.group(1)

    money_match = re.search(
        r'₹[\d,]+',
        text
    )

    if money_match:
        info["Contract Value"] = money_match.group()

    return info