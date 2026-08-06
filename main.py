from pathlib import Path

ROOT = Path.home() / "Documents" / "Python-From-Zero-to-AI"
module = ROOT / "01_Getting_Started"
name = "Lesson_01_Introduction_to_Python"

files = {
    "Scripts": ("md", "# Introduction to Python\n\n## Learning Objectives\n- Understand what Python is\n- Run your first program\n\n## Narration\nWelcome to Python From Zero to AI.\n\nPython is used for automation, AI, websites, and data analysis.\n\nYour first program is:\n\nprint(\"Hello, World!\")\n"),
    "Slides": ("md", "# Slide 1\nPython From Zero to AI\n\n# Slide 2\nWhat is Python?\n\n# Slide 3\nprint(\"Hello, World!\")\n"),
    "Exercises": ("md", "# Exercises\n\n1. Print your name.\n2. Print your favorite movie.\n3. Print your age.\n"),
    "Source_Code": ("py", "print(\"Hello, World!\")\n"),
    "Audio": ("txt", "Narration source is in the Scripts folder.\n"),
    "Videos": ("txt", "Video plan: title, explanation, coding demo, practice, recap.\n"),
}

for folder, (ext, text) in files.items():
    path = module / folder
    path.mkdir(parents=True, exist_ok=True)
    (path / f"{name}.{ext}").write_text(text, encoding="utf-8")

print("Lesson 1 content created successfully.")

from kokoro_mlx import KokoroTTS
script = module / "Scripts" / f"{name}.md"
audio = module / "Audio" / f"{name}.wav"
narration = script.read_text(encoding="utf-8").replace("#", "").replace("`", "").replace("- ", "")
KokoroTTS.from_pretrained().save(narration, str(audio), voice="af_heart", sample_rate=48000)
print("Narration created:", audio)

