"""
AIPower Python example — simple chat with smart routing.

Prerequisites:
  pip install openai
  export AIPOWER_API_KEY=your-key  # get free at https://aipower.me
"""

import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.aipower.me/v1",
    api_key=os.environ["AIPOWER_API_KEY"],
)

# Example 1: Smart routing — AIPower picks the best model
print("\n=== Example 1: Smart routing ===")
r = client.chat.completions.create(
    model="auto",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain quantum entanglement in 2 sentences."},
    ],
)
print(r.choices[0].message.content)


# Example 2: Specific model — DeepSeek V3 (best value)
print("\n=== Example 2: DeepSeek V3 ===")
r = client.chat.completions.create(
    model="deepseek/deepseek-chat",
    messages=[{"role": "user", "content": "Write a Python function to reverse a string."}],
)
print(r.choices[0].message.content)


# Example 3: Cheapest possible — GLM-4 Flash ($0.01/M)
print("\n=== Example 3: GLM-4 Flash (nearly free) ===")
r = client.chat.completions.create(
    model="zhipu/glm-4-flash",
    messages=[{"role": "user", "content": "Classify as positive/negative: 'I love this product!'"}],
)
print(r.choices[0].message.content)


# Example 4: Chinese AI — Qwen Plus (multilingual)
print("\n=== Example 4: Qwen Plus (bilingual) ===")
r = client.chat.completions.create(
    model="qwen/qwen-plus",
    messages=[{"role": "user", "content": "用中文解释什么是大语言模型"}],
)
print(r.choices[0].message.content)


# Example 5: Streaming
print("\n=== Example 5: Streaming ===")
stream = client.chat.completions.create(
    model="deepseek/deepseek-chat",
    messages=[{"role": "user", "content": "Count from 1 to 5, one number per line."}],
    stream=True,
)
for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
