"""3.2 Langfuse observability: trace each pipeline run (inputs, outputs, timing).

If LANGFUSE_PUBLIC_KEY / LANGFUSE_SECRET_KEY are not set, tracing is skipped
and the app still runs normally -- this keeps local testing possible without
a Langfuse account.
"""
import os


def _langfuse_enabled():
    return bool(os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"))


def traced_run(schema: str, question: str, run_fn):
    """Runs run_fn() and, if configured, records a Langfuse trace around it."""
    if not _langfuse_enabled():
        return run_fn()

    from langfuse import get_client
    langfuse = get_client()
    with langfuse.start_as_current_observation(
        as_type="span", name="text-to-sql-pipeline",
        input={"schema": schema, "question": question},
    ) as span:
        result = run_fn()
        span.update(output=result)
        return result
