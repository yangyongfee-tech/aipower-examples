// AIPower Node.js example — chat, streaming, smart routing
// Prerequisites: npm install openai
// Run: AIPOWER_API_KEY=xxx node index.js

import OpenAI from 'openai';

const client = new OpenAI({
  baseURL: 'https://api.aipower.me/v1',
  apiKey: process.env.AIPOWER_API_KEY,
});

async function main() {
  // Example 1: Smart routing
  console.log('\n=== Smart routing ===');
  const r1 = await client.chat.completions.create({
    model: 'auto',
    messages: [{ role: 'user', content: 'What is 2+2?' }],
  });
  console.log(r1.choices[0].message.content);

  // Example 2: DeepSeek V3 (best value)
  console.log('\n=== DeepSeek V3 ===');
  const r2 = await client.chat.completions.create({
    model: 'deepseek/deepseek-chat',
    messages: [{ role: 'user', content: 'Write a haiku about programming.' }],
  });
  console.log(r2.choices[0].message.content);

  // Example 3: Streaming
  console.log('\n=== Streaming ===');
  const stream = await client.chat.completions.create({
    model: 'deepseek/deepseek-chat',
    messages: [{ role: 'user', content: 'Count 1 to 5.' }],
    stream: true,
  });
  for await (const chunk of stream) {
    process.stdout.write(chunk.choices[0]?.delta?.content || '');
  }
  console.log('\n');

  // Example 4: Multiple models in parallel
  console.log('=== Parallel model comparison ===');
  const models = ['deepseek/deepseek-chat', 'anthropic/claude-sonnet', 'openai/gpt-5'];
  const question = 'Write a one-line definition of machine learning.';
  const responses = await Promise.all(
    models.map(m => client.chat.completions.create({
      model: m,
      messages: [{ role: 'user', content: question }],
    }))
  );
  responses.forEach((r, i) => {
    console.log(`\n[${models[i]}]`);
    console.log(r.choices[0].message.content);
  });
}

main().catch(console.error);
