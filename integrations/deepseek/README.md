# Simplified Technical English (STE) for DeepSeek and OpenAI-Compatible APIs

This guide shows how to use STE with DeepSeek Chat, DeepSeek Reasoner, and any OpenAI-compatible API endpoint.

Compatible providers include:

- DeepSeek (`https://api.deepseek.com`)
- OpenRouter (`https://openrouter.ai/api/v1`)
- Ollama (`http://localhost:11434/v1`)
- LM Studio (`http://localhost:1234/v1`)
- vLLM (`http://localhost:8000/v1`)
- Groq (`https://api.groq.com/openai/v1`)
- Together (`https://api.together.xyz/v1`)

## Choose the Right Prompt

- Use [`prompts/SYSTEM_PROMPT.md`](../../prompts/SYSTEM_PROMPT.md) for full rule coverage, substitution guidance, and safety-notice structure.
- Use [`prompts/SYSTEM_PROMPT_COMPACT.md`](../../prompts/SYSTEM_PROMPT_COMPACT.md) for small-context models, local models, or high-volume API calls.

## Important Parameter Notes

- **Temperature:** Keep `temperature` low (`0.1` to `0.3`) on chat models when you need strict STE compliance. Higher values increase word-count drift and synonym variation.
- **Reasoning models:** For `deepseek-reasoner` and OpenAI o-series models, STE rules apply to the final visible answer, not the internal reasoning trace. Do not expect reasoning traces to obey sentence-length limits. Check provider documentation for reasoning models that ignore or restrict `temperature`.

## Example 1: `curl`

Set your API key, then call DeepSeek Chat:

```sh
export DEEPSEEK_API_KEY="your-api-key"

SYSTEM_PROMPT="$(cat prompts/SYSTEM_PROMPT_COMPACT.md)"

curl https://api.deepseek.com/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $DEEPSEEK_API_KEY" \
  -d "$(python3 -c '
import json, sys
print(json.dumps({
    "model": "deepseek-chat",
    "temperature": 0.2,
    "messages": [
        {"role": "system", "content": sys.stdin.read()},
        {"role": "user", "content": "Explain how to rotate an API key safely."}
    ]
}))
' <<< "$SYSTEM_PROMPT")"
```

## Example 2: Python (`openai` SDK)

Install the SDK with `pip install openai`, then run:

```python
import os
from pathlib import Path
from openai import OpenAI

system_prompt = Path("prompts/SYSTEM_PROMPT.md").read_text(encoding="utf-8")

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
)

response = client.chat.completions.create(
    model="deepseek-chat",
    temperature=0.2,
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "Rewrite this runbook step in ste strict mode: In order to initiate a rollback prior to database corruption, perform a manual execution of the revert script."},
    ],
)

print(response.choices[0].message.content)
```

For `deepseek-reasoner`, change `model` to `"deepseek-reasoner"` and omit `temperature` if your endpoint ignores or rejects it.

## Example 3: Node.js (`openai` SDK)

Install the SDK with `npm install openai`, then run:

```js
import fs from "node:fs";
import OpenAI from "openai";

const systemPrompt = fs.readFileSync("prompts/SYSTEM_PROMPT.md", "utf8");

const client = new OpenAI({
  apiKey: process.env.DEEPSEEK_API_KEY,
  baseURL: "https://api.deepseek.com",
});

const response = await client.chat.completions.create({
  model: "deepseek-chat",
  temperature: 0.2,
  messages: [
    { role: "system", content: systemPrompt },
    { role: "user", content: "Explain what a TLS handshake does in STE." },
  ],
});

console.log(response.choices[0].message.content);
```

## Using Other OpenAI-Compatible Endpoints

Replace `base_url`, `api_key`, and `model` in the examples above:

| Provider | `base_url` | Example `model` |
| --- | --- | --- |
| DeepSeek | `https://api.deepseek.com` | `deepseek-chat`, `deepseek-reasoner` |
| OpenRouter | `https://openrouter.ai/api/v1` | `deepseek/deepseek-chat` |
| Ollama | `http://localhost:11434/v1` | `qwen2.5:7b` |
| LM Studio | `http://localhost:1234/v1` | local loaded model ID |
| vLLM | `http://localhost:8000/v1` | served model name |
| Groq | `https://api.groq.com/openai/v1` | `llama-3.3-70b-versatile` |
| Together | `https://api.together.xyz/v1` | `meta-llama/Llama-3.3-70B-Instruct-Turbo` |

NOTE: Local Ollama and LM Studio servers accept any non-empty string for `api_key`, such as `"local"`.
