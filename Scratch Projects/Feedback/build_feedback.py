"""Create printable student feedback slips for the lower-level coding classes.

Run with the Codex bundled Python (or any Python with ReportLab):
    python3 'Scratch Projects/Feedback/build_feedback.py'
"""

from pathlib import Path
from math import cos, sin, pi

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


HERE = Path(__file__).resolve().parent
NAVY = colors.HexColor("#19335B")
BLUE = colors.HexColor("#2F6FDE")
GOLD = colors.HexColor("#E7AD26")
PALE = colors.HexColor("#C7D5EA")
INK = colors.HexColor("#21324B")
MUTED = colors.HexColor("#56677F")

QUESTIONS = [
    "What was your favorite part of coding class?",
    "What is one new thing you learned?",
    "What do you wish we could make or do next?",
    "Was anything tricky? What was it?",
]


def star(c, x, y, radius=12):
    path = c.beginPath()
    for point in range(10):
        angle = pi / 2 + point * pi / 5
        r = radius if point % 2 == 0 else radius * 0.48
        px, py = x + r * cos(angle), y + r * sin(angle)
        if point == 0:
            path.moveTo(px, py)
        else:
            path.lineTo(px, py)
    path.close()
    c.setFillColor(GOLD)
    c.drawPath(path, fill=1, stroke=0)


def response_lines(c, x1, x2, ys, width=0.8):
    c.setStrokeColor(PALE)
    c.setLineWidth(width)
    for y in ys:
        c.line(x1, y, x2, y)


def question(c, number, prompt, x, y, right, line_count, line_gap):
    c.setFillColor(BLUE)
    c.circle(x + 12, y + 2, 12, stroke=0, fill=1)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 10 if line_count == 2 else 12)
    c.drawCentredString(x + 12, y - 2, str(number))
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 11.2 if line_count == 2 else 15)
    c.drawString(x + 33, y - 2, prompt)
    first_line = y - (18 if line_count == 2 else 27)
    response_lines(c, x + 33, right, [first_line - i * line_gap for i in range(line_count)])


def compact_slip(c, bottom):
    width, height = letter
    top = bottom + height / 2
    left, right = 34, width - 34

    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(left, top - 24, "WISE ACADEMY  |  CODING CLASS")
    star(c, right - 9, top - 30, 11)
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 21)
    c.drawString(left, top - 51, "Tell us about class!")
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 9.5)
    c.drawString(left, top - 68, "You can write or draw. There are no wrong answers.")

    c.setFillColor(INK)
    c.setFont("Helvetica", 10)
    c.drawString(left, top - 92, "First name (optional):")
    response_lines(c, left + 102, left + 295, [top - 94])
    c.drawString(left + 315, top - 92, "Class:")
    response_lines(c, left + 348, right, [top - 94])

    for index, prompt in enumerate(QUESTIONS, 1):
        question(c, index, prompt, left, top - (124 + (index - 1) * 59), right, 2, 16)

    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 10)
    c.drawString(left, bottom + 20, "Thank you! Your ideas help us plan our next classes.")


def large_slip(c):
    width, height = letter
    left, right = 50, width - 50

    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(left, 752, "WISE ACADEMY  |  CODING CLASS")
    star(c, right - 10, 728, 17)
    c.setFillColor(NAVY)
    c.setFont("Helvetica-Bold", 32)
    c.drawString(left, 710, "Tell us about class!")
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 12)
    c.drawString(left, 685, "You can write words or draw pictures. There are no wrong answers.")

    c.setFillColor(INK)
    c.setFont("Helvetica", 12)
    c.drawString(left, 647, "First name (optional):")
    response_lines(c, left + 132, left + 305, [645])
    c.drawString(left + 324, 647, "Class:")
    response_lines(c, left + 360, right, [645])

    for index, prompt in enumerate(QUESTIONS, 1):
        question(c, index, prompt, left, 596 - (index - 1) * 128, right, 3, 24)

    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(left, 49, "Thank you! Your ideas help us plan our next classes.")


def main():
    width, height = letter
    two_up = HERE / "class-feedback-two-per-page.pdf"
    c = canvas.Canvas(str(two_up), pagesize=letter)
    c.setTitle("WISE Academy Coding Class Feedback - Two Per Page")
    compact_slip(c, height / 2)
    compact_slip(c, 0)
    c.setDash(5, 4)
    c.setLineWidth(0.7)
    c.setStrokeColor(colors.HexColor("#AAB6C9"))
    c.line(20, height / 2, width - 20, height / 2)
    c.setDash()
    c.showPage()
    c.save()

    large = HERE / "class-feedback-large-print.pdf"
    c = canvas.Canvas(str(large), pagesize=letter)
    c.setTitle("WISE Academy Coding Class Feedback - Large Print")
    large_slip(c)
    c.showPage()
    c.save()

    print(two_up)
    print(large)


if __name__ == "__main__":
    main()
