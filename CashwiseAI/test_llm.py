import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).parent / ".env", override=True)

key = os.getenv("OPENAI_API_KEY", "").strip()
model = os.getenv("OPENAI_MODEL", "").strip()
url = os.getenv("OPENAI_BASE_URL", "").strip()

print("API key loaded:", bool(key))
print("Model:", model)
print("Base URL:", url)

try:
    client = OpenAI(
        api_key=key,
        base_url=url,
        timeout=30,
        max_retries=0
    )

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": "Reply with: Cashwise AI is connected."
            }
        ]
    )

    print("\nSUCCESS: LLM connected")
    print(response.choices[0].message.content)

except Exception as e:
    error = str(e)

    if key:
        error = error.replace(key, "[REDACTED]")

    print("\nCONNECTION FAILED")
    print(type(e).__name__, error)