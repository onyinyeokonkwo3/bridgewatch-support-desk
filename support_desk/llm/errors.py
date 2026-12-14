"""Keep working, in a degraded way, when the model is unavailable."""

import functools
import logging

import openai

logger = logging.getLogger(__name__)


def with_fallback(fallback):
    def decorate(function):
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            try:
                return function(*args, **kwargs)
            except (openai.error.RateLimitError, openai.error.APIConnectionError) as error:
                logger.warning("model unavailable: %s", error)
                return fallback() if callable(fallback) else fallback
        return wrapper
    return decorate
