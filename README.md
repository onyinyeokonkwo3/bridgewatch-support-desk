# Support Desk

A small support-desk backend: it summarizes and routes incoming tickets with an LLM, drafts
streamed replies, searches the help center with embeddings, and checks vendors' status pages.

This repository is a **demo for [Bridgewatch](https://bridgewatch.dev)**. It pins older releases of
`openai` (0.28), `pydantic` (1.10), `httpx` (0.27), `stripe` (14) and `anthropic` (0.125) and uses APIs their newer releases removed or
changed. Connect it to Bridgewatch, and its review opens a pull request with the migration.

```
support_desk/
  api.py            request handlers: create a ticket, draft a reply, search, vendor status
  services/         triage, replies, help-center search, billing summary
  models/           pydantic models for customers and tickets
  llm/              the OpenAI client wrapper, streaming, embeddings, retries
  integrations/     HTTP client factory, vendor status-page check, Stripe client, Claude hand-off notes
  db.py             an in-memory stand-in for the database
```

Run the tests (offline: fake OpenAI, Stripe and Anthropic servers start in `tests/conftest.py`):

```bash
pip install -r requirements.txt pytest
python -m pytest -q
```
