from support_desk.llm.stream import stream_text


def draft_reply(ticket):
    """Yield a reply draft as the model writes it."""
    prompt = f"Write a short, friendly reply to: {ticket.subject}"
    yield from stream_text([{"role": "user", "content": prompt}])
