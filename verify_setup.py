"""Day 0 auth test.

Confirms:
  1. .env exists and has a real Anthropic key
  2. anthropic SDK installed and importable
  3. Opus 4.8 reachable
  4. Token + cost accounting works

Run after pasting your real key into .env.
"""
import os
import sys
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("ANTHROPIC_API_KEY", "")
if not key or "REPLACE_ME" in key or not key.startswith("sk-ant-"):
    print("❌ ANTHROPIC_API_KEY missing or still the template value.")
    print("   Edit .env and paste your real key from console.anthropic.com.")
    sys.exit(1)

try:
    from anthropic import Anthropic
except ImportError:
    print("❌ anthropic SDK not installed.")
    print("   Did you `source .venv/bin/activate` and `pip install anthropic pydantic instructor python-dotenv`?")
    sys.exit(1)

client = Anthropic()
resp = client.messages.create(
    model="claude-opus-4-8",
    max_tokens=64,
    messages=[{"role": "user", "content": "Reply with exactly the three words: SETUP IS OK"}],
)
text = resp.content[0].text.strip()
in_tokens = resp.usage.input_tokens
out_tokens = resp.usage.output_tokens
cost_usd = (in_tokens / 1_000_000) * 5 + (out_tokens / 1_000_000) * 25

print(f"Model response: {text}")
print(f"Tokens: in={in_tokens} out={out_tokens}")
print(f"Cost this call: ${cost_usd:.6f}")

if "SETUP IS OK" in text:
    print("\n✅ Auth works. Opus 4.8 reachable. Ready for Day 1 tomorrow 7:50 AM.")
else:
    print("\n⚠️  Got a response but not the expected phrase.")
    print("   Auth probably works — investigate the model name or key permissions before Day 1.")
    sys.exit(2)
