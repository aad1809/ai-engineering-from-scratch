import json
import os
import urllib.request

url = "https://generativelanguage.googleapis.com/v1beta/interactions"

headers = {
    "Content-Type": "application/json",
    "x-goog-api-key": os.environ["GEMINI_API_KEY"],
}

body = json.dumps({
    "model": os.environ.get("LLM_MODEL", "gemini-helium"),
    "input": "What is a neural network in one sentence?",
}).encode("utf-8")

req = urllib.request.Request(url, data=body, headers=headers, method="POST")

with urllib.request.urlopen(req) as resp:
    result = json.loads(resp.read())

text = "".join(
    part["text"]
    for step in result.get("steps", [])
    if step.get("type") == "model_output"
    for part in step.get("content", [])
    if part.get("type") == "text"
)
print(text)
