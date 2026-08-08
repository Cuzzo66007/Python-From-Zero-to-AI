from pathlib import Path
from html import escape
import re
import keyword

from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    KeepTogether,
)
from reportlab.platypus.xpreformatted import XPreformatted


# =========================================================
# LEVELUP UNIVERSITY PDF DESIGN ENGINE
# =========================================================

ROOT = Path(__file__).parent
OUTPUT = ROOT / "output"

SOURCE = OUTPUT / "Python_From_Zero_to_AI_Complete_Course.md"
PDF_FILE = OUTPUT / "Python_From_Zero_to_AI_Complete_Course.pdf"


# =========================================================
# LEVELUP UNIVERSITY COLORS
# =========================================================

EMERALD = HexColor("#07966F")
EMERALD_LIGHT = HexColor("#12B886")
EMERALD_DARK = HexColor("#06765A")

NAVY = HexColor("#10182D")

TEXT = HexColor("#26364A")
MUTED = HexColor("#64748B")

LIGHT_GRAY = HexColor("#F3F6F9")
BORDER = HexColor("#D8E0E8")
WHITE = colors.white


# =========================================================
# DOCUMENT
# =========================================================

doc = SimpleDocTemplate(
    str(PDF_FILE),
    pagesize=letter,
    rightMargin=0.55 * inch,
    leftMargin=0.55 * inch,
    topMargin=0.62 * inch,
    bottomMargin=0.62 * inch,
    title="LevelUp University - Python From Zero to AI",
    author="LevelUp University",
)


# =========================================================
# STYLES
# =========================================================

styles = getSampleStyleSheet()

styles.add(
    ParagraphStyle(
        name="LU_Title",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=23,
        leading=28,
        textColor=WHITE,
        alignment=TA_LEFT,
        spaceAfter=6,
    )
)

styles.add(
    ParagraphStyle(
        name="LU_Subtitle",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=10.5,
        leading=15,
        textColor=HexColor("#D7FFF3"),
        alignment=TA_LEFT,
    )
)

styles.add(
    ParagraphStyle(
        name="LU_Heading1",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=17,
        leading=21,
        textColor=NAVY,
        spaceBefore=14,
        spaceAfter=8,
    )
)

styles.add(
    ParagraphStyle(
        name="LU_Heading2",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13.5,
        leading=17,
        textColor=EMERALD_DARK,
        spaceBefore=10,
        spaceAfter=6,
    )
)

styles.add(
    ParagraphStyle(
        name="LU_Heading3",
        parent=styles["Heading3"],
        fontName="Helvetica-Bold",
        fontSize=11.5,
        leading=15,
        textColor=NAVY,
        spaceBefore=7,
        spaceAfter=4,
    )
)

styles.add(
    ParagraphStyle(
        name="LU_Body",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=10,
        leading=15,
        textColor=TEXT,
        spaceAfter=6,
    )
)

styles.add(
    ParagraphStyle(
        name="LU_Bullet",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=10,
        leading=15,
        leftIndent=15,
        firstLineIndent=-8,
        textColor=TEXT,
        spaceAfter=3,
    )
)

styles.add(
    ParagraphStyle(
        name="LU_Code",
        fontName="Courier",
        fontSize=8.7,
        leading=12.5,
        textColor=WHITE,
        spaceBefore=0,
        spaceAfter=0,
    )
)


# =========================================================
# TEXT HELPERS
# =========================================================

def safe_text(text):
    text = escape(text)

    text = re.sub(
        r"\*\*(.+?)\*\*",
        r"<b>\1</b>",
        text,
    )

    text = re.sub(
        r"`([^`]+)`",
        r'<font name="Courier" color="#06765A">\1</font>',
        text,
    )

    return text


# =========================================================
# GREEN SECTION HEADING
# =========================================================

def section_heading(text):
    heading = Table(
        [
            [
                "",
                Paragraph(
                    safe_text(text),
                    styles["LU_Heading1"],
                ),
            ]
        ],
        colWidths=[5, 6.5 * inch],
    )

    heading.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), EMERALD_LIGHT),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (0, 0), 0),
                ("RIGHTPADDING", (0, 0), (0, 0), 0),
                ("TOPPADDING", (0, 0), (0, 0), 4),
                ("BOTTOMPADDING", (0, 0), (0, 0), 4),
                ("LEFTPADDING", (1, 0), (1, 0), 10),
                ("RIGHTPADDING", (1, 0), (1, 0), 0),
            ]
        )
    )

    return heading


# =========================================================
# PYTHON SYNTAX COLORING
# =========================================================

def colorize_code_line(line):
    text = escape(line)

    # Comments
    if text.lstrip().startswith("#"):
        return f'<font color="#64748B"><i>{text}</i></font>'

    # Strings
    text = re.sub(
        r'(&quot;.*?&quot;|&#x27;.*?&#x27;)',
        r'<font color="#34D399">\1</font>',
        text,
    )

    # Python keywords
    for word in sorted(keyword.kwlist, key=len, reverse=True):
        text = re.sub(
            rf"\b{word}\b",
            rf'<font color="#38BDF8"><b>{word}</b></font>',
            text,
        )

    # Numbers
    text = re.sub(
        r"\b(\d+(?:\.\d+)?)\b",
        r'<font color="#FBBF24">\1</font>',
        text,
    )

    # Common built-ins
    for name in [
        "print",
        "len",
        "range",
        "input",
        "int",
        "float",
        "str",
        "list",
        "dict",
        "set",
        "tuple",
        "open",
        "sum",
        "min",
        "max",
    ]:
        text = re.sub(
            rf"\b{name}\b",
            rf'<font color="#38BDF8">{name}</font>',
            text,
        )

    return text


# =========================================================
# NAVY CODE PANEL
# =========================================================

def code_panel(code_text, label="PYTHON"):
    highlighted = "\n".join(
        colorize_code_line(line)
        for line in code_text.splitlines()
    )

    label_style = ParagraphStyle(
        name="LU_CodeLabel",
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=9,
        textColor=HexColor("#9AA8C4"),
    )

    label_para = Paragraph(
        safe_text(label.upper()),
        label_style,
    )

    code = XPreformatted(
        highlighted,
        styles["LU_Code"],
    )

    box = Table(
        [
            [label_para],
            [code],
        ],
        colWidths=[6.45 * inch],
    )

    box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), NAVY),
                ("BOX", (0, 0), (-1, -1), 0.7, NAVY),

                ("LINEBELOW", (0, 0), (-1, 0), 0.5,
                 HexColor("#34405A")),

                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),

                ("TOPPADDING", (0, 0), (-1, 0), 8),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 6),

                ("TOPPADDING", (0, 1), (-1, 1), 8),
                ("BOTTOMPADDING", (0, 1), (-1, 1), 10),
            ]
        )
    )

    return KeepTogether(
        [
            Spacer(1, 5),
            box,
            Spacer(1, 10),
        ]
    )


# =========================================================
# LEVELUP HEADER BANNER
# =========================================================

def make_banner(title, subtitle):
    title_para = Paragraph(
        safe_text(title),
        styles["LU_Title"],
    )

    subtitle_para = Paragraph(
        safe_text(subtitle),
        styles["LU_Subtitle"],
    )

    banner = Table(
        [
            [title_para],
            [subtitle_para],
        ],
        colWidths=[7.4 * inch],
    )

    banner.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), EMERALD),
                ("LEFTPADDING", (0, 0), (-1, -1), 22),
                ("RIGHTPADDING", (0, 0), (-1, -1), 22),
                ("TOPPADDING", (0, 0), (-1, 0), 17),
                ("BOTTOMPADDING", (0, -1), (-1, -1), 17),
            ]
        )
    )

    return [
        banner,
        Spacer(1, 16),
    ]


# =========================================================
# PAGE HEADER + FOOTER
# =========================================================

def page_header_footer(canvas, doc):
    canvas.saveState()

    page_number = canvas.getPageNumber()

    if page_number > 1:
        canvas.setFont("Helvetica-Bold", 7.5)
        canvas.setFillColor(MUTED)

        canvas.drawString(
            0.55 * inch,
            10.55 * inch,
            "LEVELUP UNIVERSITY  |  PYTHON FROM ZERO TO AI",
        )

        canvas.setStrokeColor(EMERALD)
        canvas.setLineWidth(1.1)

        canvas.line(
            0.55 * inch,
            10.43 * inch,
            7.95 * inch,
            10.43 * inch,
        )

    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)

    canvas.drawString(
        0.55 * inch,
        0.35 * inch,
        "LevelUp University • Python From Zero to AI",
    )

    canvas.drawRightString(
        7.95 * inch,
        0.35 * inch,
        f"Page {page_number}",
    )

    canvas.restoreState()


# =========================================================
# LOAD COURSE
# =========================================================

if not SOURCE.exists():
    raise FileNotFoundError(
        f"Course markdown not found:\n{SOURCE}"
    )

lines = SOURCE.read_text(
    encoding="utf-8",
    errors="replace",
).splitlines()

story = []

story.extend(
    make_banner(
        "LevelUp University Python From Zero to AI",
        "Complete Course • Fundamentals • Data Structures • OOP • AI Development",
    )
)


# =========================================================
# MARKDOWN → LEVELUP PDF
# =========================================================

in_code_block = False
code_lines = []
code_language = "PYTHON"

i = 0

while i < len(lines):
    raw = lines[i]
    clean = raw.strip()

    # CODE BLOCK
    if clean.startswith("```"):
        if not in_code_block:
            in_code_block = True
            code_language = clean[3:].strip() or "PYTHON"
            code_lines = []

        else:
            story.append(
                code_panel(
                    "\n".join(code_lines),
                    code_language,
                )
            )

            code_lines = []
            in_code_block = False

        i += 1
        continue

    if in_code_block:
        code_lines.append(raw)
        i += 1
        continue

    # EMPTY LINE
    if not clean:
        story.append(Spacer(1, 5))
        i += 1
        continue

    # MARKDOWN TABLE
    if "|" in clean and i + 1 < len(lines):
        next_line = lines[i + 1].strip()

        if "|" in next_line and re.search(r"-{3,}", next_line):
            table_rows = []

            header = [
                cell.strip()
                for cell in clean.strip("|").split("|")
            ]

            table_rows.append(
                [
                    Paragraph(
                        f"<b>{safe_text(cell)}</b>",
                        styles["LU_Body"],
                    )
                    for cell in header
                ]
            )

            i += 2

            while i < len(lines):
                candidate = lines[i].strip()

                if not candidate or "|" not in candidate:
                    break

                row = [
                    cell.strip()
                    for cell in candidate.strip("|").split("|")
                ]

                table_rows.append(
                    [
                        Paragraph(
                            safe_text(cell),
                            styles["LU_Body"],
                        )
                        for cell in row
                    ]
                )

                i += 1

            column_count = len(header)
            usable_width = 6.45 * inch

            table = Table(
                table_rows,
                colWidths=[
                    usable_width / column_count
                ] * column_count,
                repeatRows=1,
            )

            commands = [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]

            for row_index in range(1, len(table_rows)):
                if row_index % 2 == 0:
                    commands.append(
                        (
                            "BACKGROUND",
                            (0, row_index),
                            (-1, row_index),
                            LIGHT_GRAY,
                        )
                    )

            table.setStyle(TableStyle(commands))

            story.append(Spacer(1, 6))
            story.append(table)
            story.append(Spacer(1, 10))

            continue

    # HEADINGS
    if clean.startswith("#### "):
        story.append(
            Paragraph(
                safe_text(clean[5:]),
                styles["LU_Heading3"],
            )
        )

    elif clean.startswith("### "):
        story.append(
            Paragraph(
                safe_text(clean[4:]),
                styles["LU_Heading2"],
            )
        )

    elif clean.startswith("## "):
        story.append(
            section_heading(clean[3:])
        )

    elif clean.startswith("# "):
        story.append(Spacer(1, 6))
        story.append(
            section_heading(clean[2:])
        )
        story.append(Spacer(1, 3))

    # BULLETS
    elif clean.startswith("- ") or clean.startswith("* "):
        story.append(
            Paragraph(
                "• " + safe_text(clean[2:]),
                styles["LU_Bullet"],
            )
        )

    # NORMAL TEXT
    else:
        paragraph_lines = [clean]
        j = i + 1

        while j < len(lines):
            candidate = lines[j].strip()

            if (
                not candidate
                or candidate.startswith("#")
                or candidate.startswith("```")
                or candidate.startswith("- ")
                or candidate.startswith("* ")
                or "|" in candidate
            ):
                break

            paragraph_lines.append(candidate)
            j += 1

        paragraph = " ".join(paragraph_lines)

        story.append(
            Paragraph(
                safe_text(paragraph),
                styles["LU_Body"],
            )
        )

        i = j
        continue

    i += 1


# Protect against an unfinished code fence
if code_lines:
    story.append(
        code_panel(
            "\n".join(code_lines),
            code_language,
        )
    )


# =========================================================
# CREATE PDF
# =========================================================

doc.build(
    story,
    onFirstPage=page_header_footer,
    onLaterPages=page_header_footer,
)

print()
print("✅ LEVELUP UNIVERSITY COLOR PDF CREATED")
print(f"📘 {PDF_FILE}")
print()