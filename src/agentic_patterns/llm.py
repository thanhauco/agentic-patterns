from __future__ import annotations

import hashlib
import os
from dataclasses import dataclass
from typing import Protocol


class LLMClient(Protocol):
    def complete(self, prompt: str, *, system: str | None = None) -> str:
        """Return a text completion for a prompt."""


@dataclass
class MockLLM:
    """Deterministic stand-in for examples, tests, and offline learning."""

    name: str = "mock-llm"

    def complete(self, prompt: str, *, system: str | None = None) -> str:
        digest = hashlib.sha256(f"{system or ''}\n{prompt}".encode("utf-8")).hexdigest()[:8]
        cleaned = " ".join(prompt.strip().split())[:120]
        role = f"{system.strip()} " if system else ""
        return f"[{self.name}:{digest}] {role}{cleaned}"


@dataclass
class EnvironmentLLM:
    """Tiny adapter showing where a production model client belongs.

    This class intentionally avoids vendor dependencies. Replace the body with
    OpenAI, Azure OpenAI, Anthropic, Gemini, local model, or framework-specific code.
    """

    model: str = "MODEL_NOT_CONFIGURED"

    def complete(self, prompt: str, *, system: str | None = None) -> str:
        provider = os.getenv("AGENTIC_LLM_PROVIDER", "mock")
        if provider == "mock":
            return MockLLM(name=self.model).complete(prompt, system=system)
        raise RuntimeError(
            "Set AGENTIC_LLM_PROVIDER=mock or implement EnvironmentLLM for your provider."
        )


def default_llm() -> LLMClient:
    return EnvironmentLLM(model=os.getenv("AGENTIC_MODEL", "mock-llm"))
