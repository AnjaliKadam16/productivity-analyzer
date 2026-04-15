def extract_keywords(text):
    words = text.lower().split()
    stopwords = ["the", "is", "and", "to", "a", "of"]

    keywords = [w for w in words if w not in stopwords]
    return keywords[:5]