# AIPower Next.js Chatbot

Full-stack AI chatbot with model switcher — GPT, Claude, DeepSeek, Qwen, all in one UI.

## Features

- 🎛️ Model switcher (16 models available)
- ⚡ Streaming responses
- 🌍 OpenAI-compatible via [AIPower](https://aipower.me)
- 🚀 Deploy to Vercel in 1 click

## Setup

```bash
npm install
echo "AIPOWER_API_KEY=your-key" > .env.local
npm run dev
```

Get a free API key at [aipower.me](https://aipower.me) — 10 free calls, no credit card.

## Deploy

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/yangyongfee-tech/aipower-examples/tree/main/nextjs-chatbot)

Set env var `AIPOWER_API_KEY` in Vercel dashboard.

## How it works

`app/api/chat/route.ts` uses Vercel AI SDK with AIPower as the provider:

```ts
import { createOpenAI } from '@ai-sdk/openai';
import { streamText } from 'ai';

const aipower = createOpenAI({
  baseURL: 'https://api.aipower.me/v1',
  apiKey: process.env.AIPOWER_API_KEY,
});

export async function POST(req: Request) {
  const { messages, model } = await req.json();
  const result = streamText({ model: aipower(model || 'auto'), messages });
  return result.toDataStreamResponse();
}
```

That's it. 16 models, one file.

## Models available

- `auto` — smart routing (default)
- `deepseek/deepseek-chat` — best value
- `anthropic/claude-sonnet` — best code
- `openai/gpt-5` — latest
- `qwen/qwen-plus` — multilingual
- `google/gemini-2.5-pro` — 1M context
- ... 10 more at [aipower.me/docs](https://aipower.me/docs)

## License

MIT
