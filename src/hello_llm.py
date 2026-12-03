import sys
from openai import OpenAI

client = OpenAI()

MODEL = "gpt-4o-mini"
SYSTEM_PROMPT = "You are a yoga instructor"


def call(question: str, model: str = MODEL, temperature: float = 0, system: str = SYSTEM_PROMPT):
    """Single LLM call. Returns the raw completion response."""
    return client.chat.completions.create(
        model=model,
        temperature=temperature,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": question},
        ],
    )


def ask(question: str, model: str = MODEL, temperature: float = 0, system: str = SYSTEM_PROMPT) -> str:
    """Single LLM call. Returns the assistant's reply."""
    response = call(question, model=model, temperature=temperature, system=system)
    return response.choices[0].message.content


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python hello_llm.py 'type your question'")
        sys.exit(1)
    question = sys.argv[1]
    answer = ask(question)
    print(answer)
