from openai import OpenAI

from support_desk.config import EMBEDDING_MODEL

client = OpenAI()


def embed(texts):
    resp = client.embeddings.create(model=EMBEDDING_MODEL, input=list(texts))
    return [item.embedding for item in resp.data]
