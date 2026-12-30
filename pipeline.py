"""Step 10 (integration) + 3.2/3.4/3.5: wires guardrails, caching and tracing
around the LangChain chain graph."""
from llm_setup import get_llm
from cache import cached_run
from observability import traced_run
from guardrails import pre_check, output_check
import chains


def _uncached_run(schema: str, question: str) -> dict:
    if chains._CURRENT_LLM is None:
        chains.set_llm(get_llm())

    reason = pre_check(question)
    if reason:
        return chains.make_ticket("BLOCKED", reason=f"GUARDRAIL_{reason}",
                                   reply="I can't help with that request.")

    ticket = chains.pipeline.invoke({"schema": schema, "question": question})

    if ticket["status"] == "GENERATED":
        out_reason = output_check(ticket["reply"]["sql_query"])
        if out_reason:
            return chains.make_ticket("BLOCKED", reason=f"OUTPUT_GUARDRAIL_{out_reason}",
                                       reply="The generated query failed a safety check.")
    return ticket


def run_pipeline(schema: str, question: str) -> dict:
    """Public entry point: traced (Langfuse) and cached (Redis) end-to-end run."""
    def _compute():
        return traced_run(schema, question, lambda: _uncached_run(schema, question))

    result, was_cached = cached_run(schema, question, _compute)
    result = dict(result)
    result["from_cache"] = was_cached
    return result
