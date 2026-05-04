#!/usr/bin/env bash
# AIPower Anthropic Messages API passthrough — curl examples.
#
# Endpoint:  POST https://api.aipower.me/anthropic/v1/messages
# Auth:      x-api-key: sk-aipower-...   (Anthropic style)
#       OR   Authorization: Bearer sk-aipower-...   (OpenAI style — both work)
#
# Set ANTHROPIC_API_KEY to your AIPower key (sk-aipower-...) before running.

set -e

if [ -z "$ANTHROPIC_API_KEY" ]; then
  echo "Error: ANTHROPIC_API_KEY env var not set."
  echo "Get a key at https://aipower.me/register, then:"
  echo "  export ANTHROPIC_API_KEY=sk-aipower-..."
  exit 1
fi

API_BASE="https://api.aipower.me/anthropic"

echo "==> 1. Simple message (non-streaming)"
curl -sS -X POST "$API_BASE/v1/messages" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-sonnet-4-20250514",
    "max_tokens": 128,
    "messages": [{"role": "user", "content": "Reply with exactly: pong"}]
  }' | jq '{stop_reason, usage, text: .content[0].text}'

echo
echo "==> 2. Streaming (SSE)"
curl -sS -N -X POST "$API_BASE/v1/messages" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-sonnet-4-20250514",
    "max_tokens": 64,
    "stream": true,
    "messages": [{"role": "user", "content": "Count from 1 to 5, comma-separated."}]
  }' | head -50

echo
echo "==> 3. Bearer-style auth (also accepted)"
curl -sS -X POST "$API_BASE/v1/messages" \
  -H "Authorization: Bearer $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-sonnet-4-20250514",
    "max_tokens": 32,
    "messages": [{"role": "user", "content": "Say hi"}]
  }' | jq '.content[0].text'
