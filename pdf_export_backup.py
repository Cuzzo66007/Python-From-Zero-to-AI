from pathlib import Path
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Preformatted, Table, TableStyle
from reportlab.lib import colors
ROOT = Path(__file__).parent
OUTPUT = ROOT / "output"

SOURCE = OUTPUT / "Python_From_Zero_to_AI_Complete_Course.md"
PDF_FILE = OUTPUT / "Python_From_Zero_to_AI_Complete_Course.pdf"

styles = getSampleStyleSheet()
styles["Title"].alignment = TA_CENTER
styles["Title"].fontSize = 24
styles["Title"].spaceAfter = 24

styles["Heading1"].fontSize = 18
styles["Heading1"].spaceBefore = 18
styles["Heading1"].spaceAfter = 12

styles["Heading2"].fontSize = 15
styles["Heading2"].spaceBefore = 12
styles["Heading2"].spaceAfter = 8

styles["BodyText"].fontSize = 11
styles["BodyText"].leading = 18

code_style = ParagraphStyle(
    "Code",
    parent=styles["BodyText"],
    fontName="Courier",
    fontSize=9,
    leading=12,
    leftIndent=12,
    rightIndent=12,
    spaceBefore=6,
    spaceAfter=6,
)
code_style.backColor = colors.HexColor("#F4F4F4")
code_style.borderColor = colors.HexColor("#DDDDDD")
code_style.borderWidth = 1
code_style.borderPadding = 8
code_style.leftIndent = 18
code_style.rightIndent = 18
doc = SimpleDocTemplate(
    str(PDF_FILE),
    pagesize=letter,
    rightMargin=54,
    leftMargin=54,
    topMargin=54,
    bottomMargin=54,
)

story = []

story.append(Spacer(1, 120))
story.append(Paragraph("Python From Zero to AI", styles["Title"]))
story.append(Spacer(1, 20))
story.append(Paragraph("Complete Beginner Course", styles["Heading2"]))
story.append(Spacer(1, 12))
story.append(Paragraph("LevelUp University", styles["Heading3"]))
story.append(Paragraph("Version 1.0", styles["BodyText"]))
story.append(PageBreak())

if not SOURCE.exists():
    raise SystemExit(f"Course file not found: {SOURCE}")

lines = SOURCE.read_text(encoding="utf-8").splitlines()

in_code_block = False
code_lines = []

for line in lines:
    clean = line.strip()

    if clean.startswith("```"):
        if in_code_block:
            code_text = "\n".join(code_lines)

            story.append(
    Preformatted(
        code_text,
        code_style
    )
)

            code_lines = []
            in_code_block = False
        else:
            in_code_block = True

        continue

    if in_code_block:
        code_lines.append(
            line.replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
        )
        continue

    if not clean:
        story.append(Spacer(1, 6))
        continue

    if clean.startswith("#### "):
        story.append(Paragraph(clean[5:], styles["Heading3"]))

    elif clean.startswith("### "):
        story.append(Paragraph(clean[4:], styles["Heading3"]))

    elif clean.startswith("## "):
        story.append(Paragraph(clean[3:], styles["Heading2"]))

    elif clean.startswith("# "):
        story.append(Paragraph(clean[2:], styles["Title"]))

    elif clean.startswith("- "):
        story.append(Paragraph("• " + clean[2:], styles["BodyText"]))

    else:
        safe = (
            clean.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )

        story.append(Paragraph(safe, styles["BodyText"]))
doc.build(story)
print(f"PDF created: {PDF_FILE}")


