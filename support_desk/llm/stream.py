"""Streamed model output, for replies drafted live in the agent's editor."""

from support_desk.config import CHAT_MODEL
from support_desk.llm.client import client


def stream_text(messages, model=CHAT_MODEL):
    for chunk in client.chat.completions.create(model=model, messages=messages, stream=True):
        delta = chunk.choices[0].delta
        if delta.content is not None:
            yield delta.content
