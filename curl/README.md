# cURL examples

Universal — works in any language with an HTTP client. Set `AIPOWER_API_KEY` first:

```bash
export AIPOWER_API_KEY=sk-...   # get yours at https://aipower.me
```

## 1. Hello world (smart routing)

```bash
curl https://api.aipower.me/v1/chat/completions \
  -H "Authorization: Bearer $AIPOWER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "auto",
    "messages": [{"role": "user", "content": "Hello in 5 languages"}]
  }'
```

## 2. Specific model — DeepSeek V3 (cheap, fast)

```bash
curl https://api.aipower.me/v1/chat/completions \
  -H "Authorization: Bearer $AIPOWER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek/deepseek-chat",
    "messages": [{"role": "user", "content": "Explain quantum computing in one paragraph"}]
  }'
```

## 3. Specific model — Claude Sonnet 4 (best for code)

```bash
curl https://api.aipower.me/v1/chat/completions \
  -H "Authorization: Bearer $AIPOWER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "anthropic/claude-sonnet",
    "messages": [{"role": "user", "content": "Write a Python web scraper for HN front page"}]
  }'
```

## 4. Streaming

```bash
curl https://api.aipower.me/v1/chat/completions \
  -H "Authorization: Bearer $AIPOWER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "auto",
    "messages": [{"role": "user", "content": "Tell me a joke"}],
    "stream": true
  }'
```

## 5. List available models

```bash
curl https://api.aipower.me/v1/models \
  -H "Authorization: Bearer $AIPOWER_API_KEY"
```

## 6. Cost-optimized routing (auto-cheap)

```bash
curl https://api.aipower.me/v1/chat/completions \
  -H "Authorization: Bearer $AIPOWER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "auto-cheap",
    "messages": [{"role": "user", "content": "Classify this text as positive/negative: I love this product"}]
  }'
```

---

For SDK examples in your language, see:
- [Python](../python/)
- [Node.js](../node/)
- [Next.js full-stack](../nextjs-chatbot/)
