"""Rank help-center articles by similarity to a question (no API details here)."""

from support_desk.llm.embeddings import embed


def _cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm = (sum(x * x for x in a) ** 0.5) * (sum(y * y for y in b) ** 0.5)
    return dot / norm if norm else 0.0


def rank_articles(question, articles):
    vectors = embed([question, *articles])
    query = vectors[0]
    scored = sorted(zip(articles, vectors[1:]), key=lambda pair: _cosine(query, pair[1]), reverse=True)
    return [article for article, _ in scored]
