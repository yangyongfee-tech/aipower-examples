# AIPower Examples

Working example apps using [AIPower](https://aipower.me) — one API for 16 AI models (GPT-5, Claude, DeepSeek, Qwen, Gemini, and 11 more).

## 🚀 Quick Start

1. Get a free API key at [aipower.me](https://aipower.me) (10 free calls, no card)
2. Pick an example below
3. Set `AIPOWER_API_KEY` env var and run

## 📦 Examples

| Example | Description | Tech |
|---------|-------------|------|
| [python/](python/) | Python starter — chat, streaming, smart routing | Python 3.8+ |
| [node/](node/) | Node.js starter — async chat, tool calling | Node 18+ |
| [nextjs-chatbot/](nextjs-chatbot/) | Full-stack chatbot with model switcher | Next.js 15 + Vercel AI SDK |

## 🌍 Why AIPower?

- **16 models, one API** — GPT, Claude, DeepSeek, Qwen, GLM, Kimi, Doubao, Gemini
- **OpenAI SDK compatible** — change one line of code
- **Smart routing** — use `model="auto"` and let AI pick the best model
- **Chinese AI models** — DeepSeek, Qwen, GLM, Kimi, Doubao available without Chinese accounts
- **Cheapest in the industry** — GLM-4 Flash at $0.01/M tokens
- **WeChat Pay** — pay in CNY/HKD alongside credit card

## 💡 Common Patterns

### Smart routing (let AI pick)
```python
r = client.chat.completions.create(
    model="auto",  # or auto-cheap, auto-code, auto-best
    messages=[...],
)
```

### Model fallback (reliability)
```python
try:
    r = client.chat.completions.create(model="openai/gpt-5", ...)
except:
    r = client.chat.completions.create(model="deepseek/deepseek-chat", ...)
```

### Cost-optimized tiering
```python
# Use GLM-4 Flash for classification ($0.01/M)
# Use DeepSeek V3 for chat ($0.32/M)
# Use Claude Opus only for complex tasks ($5.75/M)
```

## 📖 Documentation

- [API Docs](https://aipower.me/docs)
- [Model Rankings](https://aipower.me/rankings)
- [Pricing](https://aipower.me/pricing)
- [Integrations](https://aipower.me/integrations) (Cursor, Continue, Cline, Open WebUI)

## 🤝 Contributing

PRs welcome. Add your example and open a PR.

## 📄 License

MIT
