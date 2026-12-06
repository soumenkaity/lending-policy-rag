"""Thin HTTP clients for embeddings and chat. No framework: every request is visible here."""

from functools import lru_cache

import httpx

from .config import Settings


class LLMError(RuntimeError):
    pass


def embed(settings: Settings, texts: list[str]) -> list[list[float]]:
    try:
        r = httpx.post(
            f"{settings.ollama_url}/api/embed",
            json={"model": settings.embed_model, "input": texts},
            timeout=300,
        )
        r.raise_for_status()
    except httpx.HTTPError as e:
        raise LLMError(f"Embedding call to Ollama failed ({e}). Is Ollama running?") from e
    return r.json()["embeddings"]


def chat(settings: Settings, messages: list[dict]) -> str:
    if settings.llm_provider == "anthropic":
        return _claude_chat(settings, messages)
    try:
        if settings.llm_provider == "ollama":
            r = httpx.post(
                f"{settings.ollama_url}/api/chat",
                json={
                    "model": settings.chat_model,
                    "messages": messages,
                    "stream": False,
                    "options": {"temperature": 0, "num_ctx": 4096},
                },
                timeout=300,
            )
            r.raise_for_status()
            return r.json()["message"]["content"]

        if settings.llm_provider == "openai":
            r = httpx.post(
                f"{settings.openai_base_url}/chat/completions",
                headers={"Authorization": f"Bearer {settings.openai_api_key}"},
                json={"model": settings.chat_model, "messages": messages, "temperature": 0},
                timeout=120,
            )
            r.raise_for_status()
            return r.json()["choices"][0]["message"]["content"]
    except httpx.HTTPError as e:
        raise LLMError(f"Chat call failed ({e})") from e

    raise LLMError(f"Unknown LLM_PROVIDER '{settings.llm_provider}' (use 'ollama', 'anthropic' or 'openai')")


@lru_cache(maxsize=1)
def _claude_client():
    import anthropic

    return anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment


def _claude_chat(settings: Settings, messages: list[dict]) -> str:
    """Claude via the official SDK. The system prompt is a separate field, not a message.

    Claude Opus 5.5 always thinks before it answers and rejects a temperature setting, so none is
    sent; `effort` controls how much it thinks. max_tokens covers the thinking plus the answer.
    """
    import anthropic

    system = "\n\n".join(m["content"] for m in messages if m["role"] == "system")
    turns = [m for m in messages if m["role"] != "system"]
    try:
        r = _claude_client().messages.create(
            model=settings.chat_model,
            max_tokens=16000,
            messages=turns,
            output_config={"effort": settings.llm_effort},
            **({"system": system} if system else {}),
        )
    except anthropic.APIError as e:
        raise LLMError(f"Claude call failed ({e})") from e
    if r.stop_reason == "refusal":
        raise LLMError("Claude declined the request (stop_reason=refusal)")
    if r.stop_reason == "max_tokens":
        raise LLMError("Claude's reply was cut off at max_tokens")
    return "".join(b.text for b in r.content if b.type == "text")
