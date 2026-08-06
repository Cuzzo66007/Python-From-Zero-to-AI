import json
import urllib.request

MODEL = "qwen2.5-coder:14b"
OLLAMA_URL = "http://localhost:11434/api/generate"

print("=" * 60)
print("Python From Zero to AI - Interactive Tutor")
print("Type 'exit' to quit.")
print("=" * 60)

while True:
    question = input("\nAsk a question: ").strip()

    if question.lower() in ("exit", "quit"):
        print("Goodbye!")
        break

    request_body = {
        "model": MODEL,
        "prompt": (
            "You are an expert Python instructor. "
            "Explain clearly, teach step-by-step, and use simple examples.\n\n"
            f"Student question: {question}"
        ),
        "stream": False,
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(request_body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            result = json.loads(response.read().decode("utf-8"))

        answer = result.get("response", "").strip()

        if answer:
            print("\nTutor:\n")
            print(answer)
        else:
            print("\nOllama returned an empty answer.")

    except Exception as error:
        print(f"\nError: {error}")
