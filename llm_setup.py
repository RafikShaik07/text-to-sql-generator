"""STEP 3: Configure the LLM.

Uses LangChain's init_chat_model() to initialize Gemini. An LLM is needed here
because turning a free-form English question into correct SQL requires language
understanding that fixed rules cannot do; we connect to it through Google's API,
identified by an API key read from the environment (never hard-coded).
"""
import os


def get_llm(temperature: float = 0):
    from langchain.chat_models import init_chat_model
    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    return init_chat_model(model, model_provider="google_genai", temperature=temperature)
