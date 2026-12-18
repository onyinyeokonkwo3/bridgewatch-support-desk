from support_desk.config import EMBEDDING_MODEL
from support_desk.llm.client import client


def embed(texts):
    resp = client.embeddings.create(model=EMBEDDING_MODEL, input=list(texts))
    return [item.embedding for item in resp.data]
