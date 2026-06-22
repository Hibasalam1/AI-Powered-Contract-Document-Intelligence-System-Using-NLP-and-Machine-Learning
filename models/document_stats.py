def get_document_stats(text, entities):

    words = len(text.split())

    return {

        "Words": words,

        "Characters": len(text),

        "Sentences": text.count("."),

        "Entities": len(entities)

    }