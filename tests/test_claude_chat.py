from types import SimpleNamespace as NS

import pytest

from lendrag import llm
from lendrag.config import Settings


class FakeClaude:
    def __init__(self, stop_reason="end_turn"):
        self.calls, self.stop_reason = [], stop_reason
        self.messages = self

    def create(self, **params):
        self.calls.append(params)
        return NS(stop_reason=self.stop_reason,
                  content=[NS(type="thinking", thinking=""), NS(type="text", text="ANSWER: 21 years [1]")])


def test_claude_chat_sends_system_separately_and_no_temperature(monkeypatch):
    fake = FakeClaude()
    monkeypatch.setattr(llm, "_claude_client", lambda: fake)
    s = Settings(llm_provider="anthropic", chat_model="claude-opus-5-5", llm_effort="medium")
    out = llm.chat(s, [{"role": "system", "content": "SYS"}, {"role": "user", "content": "Q"}])
    assert out == "ANSWER: 21 years [1]"  # thinking blocks are dropped, text kept
    p = fake.calls[0]
    assert p["system"] == "SYS" and p["messages"] == [{"role": "user", "content": "Q"}]
    assert p["model"] == "claude-opus-5-5" and p["output_config"] == {"effort": "medium"}
    assert "temperature" not in p


def test_claude_refusal_raises(monkeypatch):
    monkeypatch.setattr(llm, "_claude_client", lambda: FakeClaude("refusal"))
    with pytest.raises(llm.LLMError):
        llm.chat(Settings(llm_provider="anthropic"), [{"role": "user", "content": "Q"}])
