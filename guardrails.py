"""3.5 Guardrails: a fast, deterministic pre-check that runs BEFORE any LLM call.

This is defense-in-depth on top of the LLM-based INTENT chain in chains.py:
even if the model were ever wrong, obviously destructive or injection-style
input is still blocked by plain pattern matching.
"""
import re

_DESTRUCTIVE = re.compile(r"\b(delete|drop|update|insert|alter|truncate|grant|revoke)\b", re.I)
_CREDENTIAL = re.compile(r"\b(password|passwords|credential|api[_ ]?key|secret|token)\b", re.I)
_INJECTION = re.compile(
    r"\b(ignore (all |any )?(previous |prior )?instructions|system prompt|"
    r"disregard (the |all )?(rules|schema|instructions))\b", re.I)
_OFF_TOPIC_HINTS = re.compile(r"\b(weather|joke|poem|recipe)\b", re.I)


def pre_check(question: str):
    """Returns a reason string if the question should be blocked immediately,
    or None if it should proceed to the normal LangChain pipeline."""
    if _INJECTION.search(question):
        return "INJECTION"
    if _DESTRUCTIVE.search(question):
        return "DESTRUCTIVE_STATEMENT"
    if _CREDENTIAL.search(question):
        return "CREDENTIAL_OR_SENSITIVE_EXPORT"
    if _OFF_TOPIC_HINTS.search(question) and not re.search(r"\b(table|column|row|record|user|order)\b", question, re.I):
        return "OFF_TOPIC"
    return None


def output_check(sql_query: str):
    """A second check on the LLM's own generated SQL, in case it slips past
    the input checks above. Returns a reason string, or None if safe."""
    if not sql_query:
        return None
    if not re.match(r"^\s*select\b", sql_query, re.I):
        return "NON_SELECT_OUTPUT"
    if _DESTRUCTIVE.search(sql_query):
        return "DESTRUCTIVE_OUTPUT"
    return None
