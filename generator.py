from pathlib import Path
import json
import urllib.error
import urllib.request

ROOT = Path.home() / "Documents" / "Python-From-Zero-to-AI"
PROMPTS = ROOT / "CourseBuilder" / "prompts"
OUTPUT = ROOT / "CourseBuilder" / "output"

MODEL = "qwen2.5-coder:14b"
OLLAMA_URL = "http://localhost:11434/api/generate"

OUTPUT.mkdir(parents=True, exist_ok=True)

prompt_files = sorted(PROMPTS.glob("*.md"))

if not prompt_files:
    raise SystemExit("No Markdown prompt files found.")

for prompt_file in prompt_files:
    prompt = prompt_file.read_text(encoding="utf-8")
    request_body = {
        "model": MODEL,
        "prompt": (
            "Create a polished beginner-friendly Python lesson in Markdown.\n"
            "Include clear explanations, examples, exercises, a quiz, "
            "homework, and correct Python code.\n\n"
            f"{prompt}"
        ),
        "stream": False,
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(request_body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    print(f"Generating lesson with {MODEL}...")

    try:
        with urllib.request.urlopen(request, timeout=1800) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.URLError as error:
        raise SystemExit(
            "Could not connect to Ollama. Make sure the Ollama app is running."
        ) from error

    lesson = result.get("response", "").strip()
    lesson = lesson.replace("```markdown", "")
    lesson = lesson.replace("```", "")
    lesson = lesson.strip()

# Remove AI conversational intro before the first Markdown heading
if "#" in lesson:
    lesson = lesson[lesson.find("#"):]

    if not lesson:
        raise SystemExit("Ollama returned an empty response.")

    output_file = OUTPUT / prompt_file.name
    output_file.write_text(lesson, encoding="utf-8")

    print(f"Created: {output_file}")
    print("-" * 60)

    # Combine all generated lessons into one complete course
master_file = OUTPUT / "Python_From_Zero_to_AI_Complete_Course.md"
lesson_files = sorted(OUTPUT.glob("[0-9][0-9]_*.md"))

course_parts = [
    "# Python From Zero to AI\n",
    "## Complete Beginner Course\n",
    "---\n",
]

for lesson_file in lesson_files:
    lesson_text = lesson_file.read_text(encoding="utf-8").strip()
    course_parts.append(lesson_text)
    course_parts.append("\n\n---\n")

master_file.write_text(
    "\n\n".join(course_parts),
    encoding="utf-8",
)

print(f"Created complete course: {master_file}")
