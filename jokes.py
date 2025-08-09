# jokes.py
import os
from google import genai

# (If GEMINI_API_KEY is set in env, the client will pick it up automatically)
# Otherwise, you can pass the key (not recommended to hardcode in real projects).

client = genai.Client()  # picks up GEMINI_API_KEY from the environment

prompt = "Write 3 short, silly programming jokes (each 1-2 lines)."

resp = client.models.generate_content(
    model="gemini-2.5-flash",   # model name may vary based on your access
    contents=prompt
)

# Print output to terminal
print("=== Gemini output ===")
print(resp.text)
