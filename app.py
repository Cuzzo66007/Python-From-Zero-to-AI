import streamlit as st
from pathlib import Path

ROOT = Path(__file__).parent
OUTPUT = ROOT / "output"

st.set_page_config(
    page_title="LevelUp University",
    page_icon="📘",
    layout="wide",
)

st.title("📘 LevelUp University")
st.subheader("Python From Zero to AI")

lesson_files = sorted(OUTPUT.glob("[0-9][0-9]_*.md"))

if not lesson_files:
    st.error("No course lessons were found.")
    st.stop()

lesson_names = [file.stem.replace("_", " ") for file in lesson_files]

selected_name = st.sidebar.selectbox(
    "Choose a lesson",
    lesson_names,
)

selected_file = lesson_files[lesson_names.index(selected_name)]

st.sidebar.success(f"{len(lesson_files)} lessons available")
st.markdown(selected_file.read_text(encoding="utf-8"))