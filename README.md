# Support Desk

A small support-desk backend: it summarizes and routes incoming tickets with an LLM, drafts
streamed replies, searches the help center with embeddings, and checks vendors' status pages.

This repository is a **demo for [Bridgewatch](https://bridgewatch.dev)**. It pins older releases of
`openai` (0.28), `pydantic` (1.10) and `httpx` (0.27) and uses APIs their newer releases removed or
changed. Connect it to Bridgewatch, and its review opens a pull request with the migration.

```
support_desk/
  api.py            request handlers: create a ticket, draft a reply, search, vendor status
  services/         triage, replies, help-center search
  models/           pydantic models for customers and tickets
  llm/              the OpenAI client wrapper, streaming, embeddings, retries
  integrations/     HTTP client factory and the vendor status-page check
  db.py             an in-memory stand-in for the database
```

Run the tests (offline: a fake OpenAI server starts in `tests/conftest.py`):

```bash
pip install -r requirements.txt pytest
python -m pytest -q
```
