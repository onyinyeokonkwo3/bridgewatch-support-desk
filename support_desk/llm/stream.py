"""Streamed model output, for replies drafted live in the agent's editor."""

from openai import OpenAI

from support_desk.config import CHAT_MODEL

client = OpenAI()


def stream_text(messages, model=CHAT_MODEL):
    for chunk in client.chat.completions.create(model=model, messages=messages, stream=True):
        if chunk.choices:
            delta = chunk.choices[0].delta
            if getattr(delta, "content", None) is not None:
                yield delta.content
