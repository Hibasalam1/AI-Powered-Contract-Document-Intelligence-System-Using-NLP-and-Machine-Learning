def classify_document(text):

    text = text.lower()

    if "consulting agreement" in text:
        return "Consulting Agreement"

    elif "employment agreement" in text:
        return "Employment Agreement"

    elif "service agreement" in text:
        return "Service Agreement"

    elif "software development agreement" in text:
        return "Software Development Agreement"

    elif "lease agreement" in text:
        return "Lease Agreement"

    else:
        return "General Document"