from collections import Counter

def extract_keywords(words):

    frequency = Counter(words)

    return frequency.most_common(10)