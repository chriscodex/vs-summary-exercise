# VS Summary Exercise

FastAPI backend + TypeScript client for a small text‑summary exercise.

## Features

- POST `/summaries` returns:
  - First 10 words
  - UTC timestamp
- Custom middleware logs path, status, and execution time
- pytest tests included
- TypeScript client (`createSummary`) calls the API, computes `wordCount`, and validates responses

## Backend

```bash
poetry install
poetry run uvicorn backend.main:app --reload
```

Docs: http://127.0.0.1:8000/docs

Tests:

```bash
poetry run pytest
```

## TypeScript Client

```bash
cd client
npm install
npx ts-node testClient.ts
```
