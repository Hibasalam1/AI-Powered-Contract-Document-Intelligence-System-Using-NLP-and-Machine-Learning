from collections import Counter

def text_mining_analysis(words):

    frequency = Counter(words)

    return {
        "total_tokens": len(words),
        "unique_words": len(set(words)),
        "top_words": frequency.most_common(15)
    }