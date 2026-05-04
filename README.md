# AIPower Examples

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![API Docs](https://img.shields.io/badge/docs-aipower.me-blue.svg)](https://aipower.me/docs)
[![16 Models](https://img.shields.io/badge/models-16-green.svg)](https://aipower.me/models)
[![OpenAI Compatible](https://img.shields.io/badge/SDK-OpenAI%20compatible-purple.svg)](https://aipower.me/docs)

Working code samples for [**AIPower**](https://aipower.me) — one OpenAI-compatible API for **16 AI models** (GPT-5, Claude Sonnet 4, Gemini 2.5, DeepSeek V3 + R1, Qwen, GLM, Kimi, Doubao, MiniMax).

Pay with credit card, **WeChat Pay, or Alipay**. Start with 10 free calls — no signup card required.

---

## ⚡ 30-second quickstart

```bash
# 1. Get a free key at https://aipower.me (10 free calls, no card)
export AIPOWER_API_KEY=sk-...

# 2. cURL (no SDK needed)
curl https://api.aipower.me/v1/chat/completions \
  -H "Authorization: Bearer $AIPOWER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "auto",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

That's it. The `model="auto"` smart-router picks the cheapest model that can handle your prompt.

---

## 📦 Examples by language

| Folder | Stack | What it shows |
|--------|-------|---------------|
| [`python/`](python/) | Python 3.8+ | Chat, streaming, smart-routing, fallback |
| [`python/anthropic_native.py`](python/anthropic_native.py) | Python + `anthropic` SDK | **Claude via Anthropic-native API** (the path Claude Code uses) |
| [`node/`](node/) | Node.js 18+ | Async chat, OpenAI SDK drop-in |
| [`node/anthropic_native.js`](node/anthropic_native.js) | Node + `@anthropic-ai/sdk` | **Claude via Anthropic-native API** with streaming + tool use |
| [`curl/anthropic_messages.sh`](curl/anthropic_messages.sh) | shell + curl | Direct `/anthropic/v1/messages` requests, both auth styles |
| [`nextjs-chatbot/`](nextjs-chatbot/) | Next.js 15 + Vercel AI SDK | Full-stack chatbot with model switcher |

> Want to see Go / Rust / Ruby? [Open an issue](https://github.com/yangyongfee-tech/aipower-examples/issues/new) — we'll add it.

### Two API shapes — pick the one your tool expects

AIPower exposes Claude through **two endpoints** so any tool works:

| Endpoint | Use when | Model parameter |
|---|---|---|
| `https://api.aipower.me/v1` (OpenAI-compat) | Your tool uses the OpenAI SDK | `"anthropic/claude-sonnet"` |
| `https://api.aipower.me/anthropic` (Anthropic-native) | Your tool uses the Anthropic SDK or **Claude Code** CLI | `"claude-sonnet-4-20250514"` |

For Claude Code: set `ANTHROPIC_BASE_URL=https://api.aipower.me/anthropic` and `ANTHROPIC_API_KEY=sk-aipower-...` then run `claude`. Full guide: [aipower.me/claude-code-china](https://aipower.me/claude-code-china).

---

## 🌍 Why AIPower?

| | OpenRouter | SiliconFlow | **AIPower** |
|---|---|---|---|
| Models | 200+ open-source | ~20 (Chinese only) | **16 curated (Western + Chinese)** |
| Proprietary models (GPT, Claude) | ✅ | ❌ | ✅ |
| Smart routing | ❌ | ❌ | ✅ (`model="auto"`) |
| WeChat Pay / Alipay | ❌ | ✅ (CN only) | ✅ (USD/HKD/CNY) |
| OpenAI SDK compatible | ✅ | ✅ | ✅ |
| Free trial without card | $5 deposit required | 2M tokens/mo (DeepSeek only) | **10 free calls, no card** |

---

## 🎛️ Smart routing modes

Use `model="auto-*"` to let AIPower pick the right model per request:

```python
client.chat.completions.create(model="auto", messages=[...])         # balance cost/quality
client.chat.completions.create(model="auto-cheap", messages=[...])   # max savings
client.chat.completions.create(model="auto-code", messages=[...])    # coding tasks → Claude Sonnet
client.chat.completions.create(model="auto-fast", messages=[...])    # low-latency only
client.chat.completions.create(model="auto-vision", messages=[...])  # multimodal-capable only
client.chat.completions.create(model="auto-long", messages=[...])    # 200K+ context
```

Real-world usage shows **60–85 % cost reduction** vs always sending traffic to GPT-4 / Claude Opus.

---

## 💡 Common patterns

### Cost-tiered routing (manual)
```python
# Use GLM-4 Flash for classification (~$0.01 / 1M tokens)
# Use DeepSeek V3 for chat        (~$0.34 / 1M tokens)
# Use Claude Sonnet 4 only when reasoning depth matters (~$3.60 / 1M tokens)
```

### Reliability fallback
```python
try:
    r = client.chat.completions.create(model="openai/gpt-5", messages=msgs)
except Exception:
    r = client.chat.completions.create(model="deepseek/deepseek-chat", messages=msgs)
```

### Mix Western + Chinese in one workflow
```python
# Cheap classification with Qwen
label = client.chat.completions.create(
    model="qwen/qwen-plus", messages=[{"role":"user","content": classify_prompt}]
).choices[0].message.content

# Premium reasoning with Claude
answer = client.chat.completions.create(
    model="anthropic/claude-sonnet", messages=[{"role":"user","content": reason_prompt}]
).choices[0].message.content
```

---

## 📖 Documentation

- [API reference](https://aipower.me/docs)
- [Pricing](https://aipower.me/pricing)
- [Model rankings](https://aipower.me/rankings)
- [Integrations](https://aipower.me/integrations) — Cursor · Continue.dev · Cline · Open WebUI · Aider

---

## 🤝 Contributing

PRs welcome. Add a new language example or use-case demo, then open a PR.

If you build something cool with AIPower, open an issue with the link — we'll feature it in the README.

## 📄 License

MIT — use freely.
