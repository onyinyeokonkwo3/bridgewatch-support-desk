"""The one place that sends chat requests to the model."""

import os

import openai

from support_desk.config import CHAT_MODEL

openai.api_key = os.getenv("OPENAI_API_KEY")


def chat(messages, model=CHAT_MODEL, temperature=0.2, **options):
    """Return the raw chat completion response."""
    return openai.ChatCompletion.create(model=model, messages=messages, temperature=temperature, **options)
