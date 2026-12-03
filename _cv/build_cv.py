"""Build the EN and TR CV PDFs in assets/.

Usage: python3 _cv/build_cv.py
Needs: reportlab, and the Carlito font (metric-compatible with Calibri;
Debian/Ubuntu package fonts-crosextra-carlito).
The _cv folder starts with an underscore so GitHub Pages does not publish it.
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable, KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

from content import CV

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = Path("/usr/share/fonts/truetype/crosextra")
for name, file in [("Body", "Carlito-Regular.ttf"), ("Body-Bold", "Carlito-Bold.ttf"),
                   ("Body-Italic", "Carlito-Italic.ttf"), ("Body-BoldItalic", "Carlito-BoldItalic.ttf")]:
    pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / file)))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bold",
                              italic="Body-Italic", boldItalic="Body-BoldItalic")

NAVY = colors.HexColor("#1F3A5F")
GREY = colors.HexColor("#444444")
MARGIN = 51.4  # text edge; the frame adds 6 pt padding inside the page margin
WIDTH = A4[0] - 2 * MARGIN

S = {
    "name": ParagraphStyle("name", fontName="Body-Bold", fontSize=22, leading=26,
                           textColor=NAVY, alignment=TA_CENTER),
    "title": ParagraphStyle("title", fontName="Body", fontSize=11.5, leading=15,
                            textColor=GREY, alignment=TA_CENTER, spaceBefore=2),
    "contact": ParagraphStyle("contact", fontName="Body", fontSize=9.5, leading=13,
                              textColor=GREY, alignment=TA_CENTER, spaceBefore=3),
    "h": ParagraphStyle("h", fontName="Body-Bold", fontSize=11.5, leading=14,
                        textColor=NAVY, spaceBefore=9),
    "body": ParagraphStyle("body", fontName="Body", fontSize=10, leading=13),
    "skill": ParagraphStyle("skill", fontName="Body", fontSize=10, leading=13, spaceAfter=1.5),
    "entry": ParagraphStyle("entry", fontName="Body-Bold", fontSize=10.5, leading=13),
    "date": ParagraphStyle("date", fontName="Body", fontSize=9.5, leading=13,
                           textColor=GREY, alignment=TA_RIGHT),
    "link": ParagraphStyle("link", fontName="Body", fontSize=9.5, leading=13,
                           textColor=NAVY, alignment=TA_RIGHT),
    "tech": ParagraphStyle("tech", fontName="Body-Italic", fontSize=9.5, leading=13, textColor=GREY),
    "bullet": ParagraphStyle("bullet", fontName="Body", fontSize=10, leading=13, leftIndent=11.5,
                             bulletIndent=2, bulletFontName="Helvetica", bulletFontSize=10,
                             spaceAfter=1.5),
}


def esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def link(text, url):
    return f'<a href="{url}" color="#1F3A5F">{esc(text)}</a>'


def section(title):
    return [Paragraph(esc(title), S["h"]),
            HRFlowable(width="100%", thickness=0.8, color=NAVY, spaceBefore=2, spaceAfter=6)]


def entry(e):
    """Title row (left) + date or link (right), tech line, bullets."""
    right = e.get("date", "")
    right_p = (Paragraph(link(e["link"][0], e["link"][1]), S["link"]) if "link" in e
               else Paragraph(esc(right), S["date"]))
    row = Table([[Paragraph(esc(e["title"]), S["entry"]), right_p]],
                colWidths=[WIDTH - 130, 130])
    row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
                             ("LEFTPADDING", (0, 0), (-1, -1), 0),
                             ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                             ("TOPPADDING", (0, 0), (-1, -1), 0),
                             ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    head = [row]
    if e.get("tech"):
        head.append(Paragraph(esc(e["tech"]), S["tech"]))
    bullets = [Paragraph(esc(b), S["bullet"], bulletText="•") for b in e.get("bullets", [])]
    # never split an entry across pages
    return [KeepTogether(head + bullets), Spacer(1, 6)]


def build(lang):
    c = CV[lang]
    h = c["header"]
    story = [
        Paragraph("Melih Pak", S["name"]),
        Paragraph(esc(h["title"]), S["title"]),
        Paragraph(f'{esc(h["location"])} | {link("melih200081@gmail.com", "mailto:melih200081@gmail.com")}'
                  f' | {link("melihpak.me", "https://melihpak.me")} |<br/>'
                  f'{link("linkedin.com/in/melih-pak-ab0359195", "https://www.linkedin.com/in/melih-pak-ab0359195")}'
                  f' | {link("github.com/MelihPAK", "https://github.com/MelihPAK")}', S["contact"]),
        Spacer(1, 4),
    ]
    sec = c["sections"]

    story += section(sec["summary"])
    story.append(Paragraph(esc(c["summary"]), S["body"]))

    story += section(sec["skills"])
    for label, items in c["skills"]:
        story.append(Paragraph(f"<b>{esc(label)}:</b> {esc(items)}", S["skill"]))

    story += section(sec["experience"])
    for e in c["experience"]:
        story += entry(e)

    story += section(sec["projects"])
    for e in c["projects"]:
        story += entry(e)

    story += section(sec["education"])
    story += entry(c["education"])

    story += section(sec["certifications"])
    for cert in c["certifications"]:
        story.append(Paragraph(esc(cert), S["bullet"], bulletText="•"))

    out = ROOT / "assets" / f"Melih_Pak_CV_{lang}.pdf"
    doc = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=MARGIN - 6, rightMargin=MARGIN - 6,
                            topMargin=40, bottomMargin=40, title="Melih Pak - CV", author="Melih Pak")
    doc.build(story)
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    for lang in ("EN", "TR"):
        build(lang)
