"""
Anthropic-native SDK example — uses AIPower's /anthropic/v1/messages passthrough.

Use this when your code targets the Anthropic API shape directly (not OpenAI-compat).
This is the same pattern Claude Code (the CLI) uses internally.

Setup:
    pip install anthropic
    export ANTHROPIC_API_KEY="sk-aipower-..."   # your AIPower key
    python anthropic_native.py

Or read the API key from a .env file / config — same as the official Anthropic SDK.

Why this path vs OpenAI-compat?
    - Tool-use / vision payloads are Anthropic-shape native
    - Claude Code, @anthropic-ai/sdk, and other Anthropic-first tools work without changes
    - Streaming events (message_start, message_delta, message_stop) match Anthropic exactly

For the OpenAI-compat path (model="anthropic/claude-sonnet"), see fallback.py.
"""

import os
from anthropic import Anthropic

client = Anthropic(
    base_url="https://api.aipower.me/anthropic",  # ← only change vs official Anthropic
    api_key=os.environ["ANTHROPIC_API_KEY"],       # accepts sk-aipower-... AIPower key
)

# 1. Simplest possible call
message = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=256,
    messages=[{"role": "user", "content": "In one sentence: what's the difference between TCP and UDP?"}],
)
print("Response:", message.content[0].text)
print(f"Tokens: {message.usage.input_tokens} in / {message.usage.output_tokens} out")
print()


# 2. Streaming — events arrive token-by-token; AIPower forwards verbatim
print("Streaming:")
with client.messages.stream(
    model="claude-sonnet-4-20250514",
    max_tokens=256,
    messages=[{"role": "user", "content": "Write a 4-line haiku about API gateways."}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
print("\n")


# 3. Tool use — Claude requests a function call; we respond; Claude continues
weather_tool = {
    "name": "get_weather",
    "description": "Get current weather in a location.",
    "input_schema": {
        "type": "object",
        "properties": {
            "location": {"type": "string", "description": "City name"},
        },
        "required": ["location"],
    },
}

response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=512,
    tools=[weather_tool],
    messages=[{"role": "user", "content": "What's the weather in Beijing right now?"}],
)
print("Tool use response:", response.stop_reason)
for block in response.content:
    if block.type == "tool_use":
        print(f"  → Claude wants to call {block.name}({block.input})")
