"""
AIPower cost optimization — route tasks to appropriate models.

Shows how to save 80%+ by tiering:
- Simple classification → GLM-4 Flash ($0.01/M)
- General chat → DeepSeek V3 ($0.32/M)
- Complex reasoning → Claude Sonnet ($4.50/M)
- Cutting-edge → GPT-5 ($3.75/M)
"""

import os
from openai import OpenAI

client = OpenAI(base_url="https://api.aipower.me/v1", api_key=os.environ["AIPOWER_API_KEY"])


def classify_sentiment(text: str) -> str:
    """Ultra-cheap classification — GLM-4 Flash at $0.01/M."""
    r = client.chat.completions.create(
        model="zhipu/glm-4-flash",
        messages=[{"role": "system", "content": "Classify the sentiment as: positive, negative, or neutral. Respond with one word."},
                  {"role": "user", "content": text}],
        max_tokens=10,
    )
    return r.choices[0].message.content.strip().lower()


def quick_chat(message: str) -> str:
    """General chat — DeepSeek V3 ($0.32/M)."""
    r = client.chat.completions.create(
        model="deepseek/deepseek-chat",
        messages=[{"role": "user", "content": message}],
    )
    return r.choices[0].message.content


def write_code(spec: str) -> str:
    """Best for code — Claude Sonnet ($4.50/M)."""
    r = client.chat.completions.create(
        model="anthropic/claude-sonnet",
        messages=[{"role": "system", "content": "You are a senior engineer. Write clean, commented code."},
                  {"role": "user", "content": spec}],
    )
    return r.choices[0].message.content


def deep_analysis(question: str) -> str:
    """Complex reasoning — Claude Opus ($5.75/M) or GPT-5."""
    r = client.chat.completions.create(
        model="anthropic/claude-opus",
        messages=[{"role": "user", "content": question}],
    )
    return r.choices[0].message.content


def smart_auto(message: str) -> str:
    """Let AIPower decide — model=auto."""
    r = client.chat.completions.create(
        model="auto",
        messages=[{"role": "user", "content": message}],
    )
    return r.choices[0].message.content


if __name__ == "__main__":
    # Example: tiered processing
    print("Sentiment:", classify_sentiment("This product is amazing!"))
    print("Chat:", quick_chat("What's the capital of France?"))
    print("\nCost comparison (1M tokens each):")
    print("  GLM-4 Flash: $0.02  (classification)")
    print("  DeepSeek V3: $0.84  (general chat)")
    print("  Claude Sonnet: $27.00 (coding)")
    print("  Claude Opus: $45.00 (deep analysis)")
    print("\n  Smart routing mix: ~$1.30 (90% savings vs Opus for everything)")
