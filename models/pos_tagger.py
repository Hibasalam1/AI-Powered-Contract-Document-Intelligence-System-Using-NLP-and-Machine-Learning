import nltk

nltk.download("averaged_perceptron_tagger")

def get_pos_tags(words):

    return nltk.pos_tag(words[:20])