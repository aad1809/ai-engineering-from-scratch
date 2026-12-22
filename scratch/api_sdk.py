import os
from google import genai

client = genai.Client()

MODEL = os.environ.get("LLM_MODEL", "gemini-helium")

interaction = client.interactions.create(
    model=MODEL,
    input="What is a neural network in one sentence?",
)

print(interaction.output_text)
