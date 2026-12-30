# Text-to-SQL Generator

LLM Application Engineer Internship - Project 1 (Innomatics Research Labs)

## Problem statement
Business users know what data they want but cannot write SQL, so they depend
on technical teams even for simple questions. This app turns a plain-English
question plus a table schema into a checked SQL query -- or a clear request
for clarification / a safe refusal when the question is unclear or unsafe.
Full write-up: `PROBLEM_STATEMENT.md`.

## Objectives
- Never invent a table or column not in the given schema.
- Flag ambiguous requests instead of guessing.
- Block destructive, off-topic, or prompt-injection input before it reaches
  the model, and re-check the model's own SQL output as a second line of
  defense.
- Avoid repeated Gemini calls for repeated questions, and trace every run.

## Workflow / architecture
LangChain pipeline, detailed in `chains.py`:
1. `init_chat_model()` configures Gemini (`llm_setup.py`).
2. Four analysis chains (intent, clarity, schema-match, tables) run in
   **parallel** via `RunnableParallel`.
3. `RunnableBranch` routes to one of three reply chains: refuse, ask for
   clarification, or generate SQL (`PydanticOutputParser`).
4. Every run ends in a support ticket (status, priority, assigned team,
   human-review flag).
5. `pipeline.py` wraps the chain with:
   - **Guardrails** (`guardrails.py`) -- a regex pre-check before the LLM,
     and a post-check on the generated SQL.
   - **Redis caching** (`cache.py`) -- repeated (schema, question) pairs are
     served from cache; falls back to an in-process cache if no Redis server
     is reachable.
   - **Langfuse tracing** (`observability.py`) -- records inputs, outputs and
     timing when `LANGFUSE_PUBLIC_KEY`/`LANGFUSE_SECRET_KEY` are set.

## Technologies
Python, LangChain, Google Gemini, Gradio, Redis, Langfuse, pytest-style
scripts (no framework, plain asserts/prints).

## Installation and execution
    pip install -r requirements.txt
    export GEMINI_API_KEY=your_key
    export GEMINI_MODEL=gemini-3.5-flash-lite
    # optional: export REDIS_URL / LANGFUSE_PUBLIC_KEY / LANGFUSE_SECRET_KEY

    python test_pipeline.py     # 11 routing-logic tests, scripted model, no API key needed
    python evaluate.py          # scored evaluation against the REAL Gemini model
    python gradio_app.py        # launches the Gradio UI

## Key features
- Schema-grounded SQL generation with structured output
  (`sql_query`, `explanation`, `tables_used`, `conditions_applied`).
- Input + output guardrails (destructive statements, credential/export
  requests, prompt injection, off-topic requests).
- Caching, tracing and a support-ticket record on every request.
- Test suite covering 11 scenario categories (clear, ambiguous, missing
  schema, destructive, sensitive export, threats, spam, irrelevant, sarcasm,
  mixed-language, prompt injection) plus a scored evaluation script.

## Deployment / demo link
<add your Gradio/Hugging Face Spaces link here after deploying>
