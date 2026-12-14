"""Streamed model output, for replies drafted live in the agent's editor."""

import openai

from support_desk.config import CHAT_MODEL


def stream_text(messages, model=CHAT_MODEL):
    for chunk in openai.ChatCompletion.create(model=model, messages=messages, stream=True):
        delta = chunk["choices"][0]["delta"]
        if "content" in delta:
            yield delta["content"]
