import spacy

nlp = spacy.load("en_core_web_sm")

VALID_LABELS = [
    "PERSON",
    "ORG",
    "DATE",
    "MONEY",
    "GPE"
]

IGNORE_WORDS = [
    "Client",
    "Developer",
    "Employer",
    "Employee",
    "Consultant",
    "Agreement",
    "PROJECT DESCRIPTION",
    "MAINTENANCE",
    "PURPOSE",
    "DISPUTE",
    "LIABILITY",
    "Service Provider",
    "the Service Provider",
    "The Service Provider",
    "Digital",
    "Change Request"
]


def extract_entities(text):

    doc = nlp(text)

    entities = []

    seen = set()

    for ent in doc.ents:

        entity_text = ent.text.strip()

        # Keep only selected entity types
        if ent.label_ not in VALID_LABELS:
            continue

        # Ignore very short entities
        if len(entity_text) < 3:
            continue

        # Ignore ALL CAPS headings
        if entity_text.isupper():
            continue

        # Ignore unwanted words
        if entity_text in IGNORE_WORDS:
            continue

        # Ignore document titles
        if "agreement" in entity_text.lower():
            continue

        # Ignore designation text
        if "designation" in entity_text.lower():
            continue

        # Ignore phase timeline noise
        if "phase" in entity_text.lower():
            continue

        # Ignore duration labels
        if entity_text.lower().endswith("duration"):
            continue

        # Ignore weird date fragments
        if entity_text.lower().startswith("days phase"):
            continue

        # Ignore incomplete company names
        if entity_text.endswith("Pvt"):
            continue

        # Remove duplicates
        key = (entity_text, ent.label_)

        if key in seen:
            continue

        seen.add(key)

        entities.append({
            "text": entity_text,
            "label": ent.label_
        })

    return entities