/**
 * Anthropic-native SDK example — uses AIPower's /anthropic/v1/messages passthrough.
 *
 * Setup:
 *   npm install @anthropic-ai/sdk
 *   export ANTHROPIC_API_KEY="sk-aipower-..."   # your AIPower key
 *   node anthropic_native.js
 *
 * Use this path when:
 *   - Your code targets the Anthropic SDK directly
 *   - You're building on top of Claude Code (the official CLI uses this pattern internally)
 *   - You need exact Anthropic streaming event shape (message_start / message_delta / message_stop)
 *
 * For OpenAI-compat (model='anthropic/claude-sonnet' via OpenAI SDK), see ../python/fallback.py.
 */

import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic({
  baseURL: "https://api.aipower.me/anthropic", // ← only change vs official Anthropic
  apiKey: process.env.ANTHROPIC_API_KEY,        // accepts sk-aipower-... AIPower key
});

// 1. Simplest call
const msg = await client.messages.create({
  model: "claude-sonnet-4-20250514",
  max_tokens: 256,
  messages: [
    { role: "user", content: "In one sentence: what's the difference between Promise and async/await?" },
  ],
});

console.log("Response:", msg.content[0].text);
console.log(`Tokens: ${msg.usage.input_tokens} in / ${msg.usage.output_tokens} out`);
console.log();

// 2. Streaming — events arrive token-by-token; AIPower forwards SSE verbatim
console.log("Streaming:");
const stream = await client.messages.stream({
  model: "claude-sonnet-4-20250514",
  max_tokens: 256,
  messages: [{ role: "user", content: "Write a 4-line haiku about API gateways." }],
});
for await (const event of stream) {
  if (event.type === "content_block_delta" && event.delta.type === "text_delta") {
    process.stdout.write(event.delta.text);
  }
}
process.stdout.write("\n\n");

// 3. Tool use
const weatherTool = {
  name: "get_weather",
  description: "Get current weather in a location.",
  input_schema: {
    type: "object",
    properties: { location: { type: "string", description: "City name" } },
    required: ["location"],
  },
};

const toolResponse = await client.messages.create({
  model: "claude-sonnet-4-20250514",
  max_tokens: 512,
  tools: [weatherTool],
  messages: [{ role: "user", content: "What's the weather in Beijing right now?" }],
});

console.log("Tool use response stop_reason:", toolResponse.stop_reason);
for (const block of toolResponse.content) {
  if (block.type === "tool_use") {
    console.log(`  → Claude wants to call ${block.name}(${JSON.stringify(block.input)})`);
  }
}
