"""Concierge agent: builds the prompt and calls the model."""
from pathlib import Path

PROMPT = (Path(__file__).parent / "prompt.md").read_text()


def build_messages(question: str, member_context: dict) -> list[dict]:
    context = "\n".join(f"- {k}: {v}" for k, v in member_context.items())
    return [
        {"role": "system", "content": PROMPT},
        {"role": "user", "content": f"Member context:\n{context}\n\nQuestion: {question}"},
    ]
