import nltk

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from collections import Counter


def generate_summary(review):
    if not review.strip():
        return "No review entered."

    sentences = sent_tokenize(review)

    if len(sentences) <= 2:
        return review

    stop_words = set(stopwords.words("english"))

    words = word_tokenize(review.lower())

    filtered_words = [
        word for word in words
        if word.isalnum() and word not in stop_words
    ]

    word_freq = Counter(filtered_words)

    sentence_scores = {}

    for sentence in sentences:
        score = 0
        for word in word_tokenize(sentence.lower()):
            score += word_freq.get(word, 0)
        sentence_scores[sentence] = score

    summary = sorted(
        sentence_scores,
        key=sentence_scores.get,
        reverse=True
    )[:2]

    return " ".join(summary)