import openai

from support_desk.config import EMBEDDING_MODEL


def embed(texts):
    resp = openai.Embedding.create(model=EMBEDDING_MODEL, input=list(texts))
    return [item["embedding"] for item in resp["data"]]
