"""run_three_questions.py — Generates the three baseline capstone runs.

Produces:
    docs/runs/01-<slug>.md
    docs/runs/02-<slug>.md
    docs/runs/03-<slug>.md
"""
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")
sys.path.insert(0, str(ROOT))

from src.hello_llm import call, SYSTEM_PROMPT

QUESTIONS = [  # <- three questions about YOUR corpus
    "What is RAG in one sentence?",
    "Why might an LLM hallucinate?",
    "Name three uses of vector databases.",
]


def main():
    runs = ROOT / "docs/runs"
    runs.mkdir(parents=True, exist_ok=True)

    for i, q in enumerate(QUESTIONS, 1):
        r = call(q)
        slug = "-".join(re.findall(r"[a-z0-9]+", q.lower())[:4]) or "question"
        path = runs / f"{i:02d}-{slug}.md"
        path.write_text(
            f"# Run {i:02d}\n\n"
            f"- **When:** {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC\n"
            f"- **Model:** {r.model} · temperature 0\n"
            f"- **System prompt:** {SYSTEM_PROMPT}\n"
            f"- **Tokens:** {r.usage.prompt_tokens} in / {r.usage.completion_tokens} out · finish: {r.choices[0].finish_reason}\n\n"
            f"## Question\n\n{q}\n\n## Answer\n\n{r.choices[0].message.content}\n",
            encoding="utf-8",
        )
        print("wrote", path)


if __name__ == "__main__":
    main()
