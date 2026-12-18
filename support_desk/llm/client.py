"""The one place that sends chat requests to the model."""

import os

from openai import OpenAI

from support_desk.config import CHAT_MODEL

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def chat(messages, model=CHAT_MODEL, temperature=0.2, **options):
    """Return the raw chat completion response."""
    return client.chat.completions.create(model=model, messages=messages, temperature=temperature, **options)
