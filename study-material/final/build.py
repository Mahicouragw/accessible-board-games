# -*- coding: utf-8 -*-
"""Layout helpers for the TS Inter 2nd Year 2027 question-bank PDFs."""
import os
from fpdf import FPDF
from fpdf.enums import XPos, YPos

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")
LAT = os.path.join(FONT_DIR, "DejaVuSans.ttf")
LATB = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
TEL = os.path.join(FONT_DIR, "NotoSansTelugu.ttf")

PAGE_W = 210
PAGE_H = 297
MARGIN = 15
CONTENT_W = PAGE_W - 2 * MARGIN          # 180

NAVY = (16, 42, 84)
GREY = (95, 100, 110)
LIGHT = (241, 243, 247)
RULE = (205, 210, 220)
CREAM = (255, 249, 224)
CREAM_EDGE = (214, 186, 90)

_orig_multi_cell = FPDF.multi_cell


def _multi_cell_left(self, w, h=None, text="", *a, **kw):
    kw.setdefault("align", "L")
    return _orig_multi_cell(self, w, h, text, *a, **kw)


FPDF.multi_cell = _multi_cell_left

SUBJECT_COLOR = {
    "planner": (16, 42, 84),
    "accounts": (12, 86, 96),
    "commerce": (26, 60, 122),
    "civics": (96, 40, 110),
    "economics": (14, 88, 60),
    "english": (150, 62, 18),
    "telugu": (140, 30, 52),
}


def make_pdf(title, subtitle=""):
    pdf = FPDF(format="A4", unit="mm")
    pdf.set_auto_page_break(True, margin=16)
    pdf.set_text_shaping(True)
    pdf.add_font("lat", "", LAT)
    pdf.add_font("lat", "B", LATB)
    pdf.add_font("tel", "", TEL)
    pdf.set_margins(MARGIN, 15, MARGIN)
    pdf.set_title(title)
    pdf.set_subject(subtitle)
    return pdf


def cover(pdf, subject, title, subtitle, lines, toc, telugu=False):
    color = SUBJECT_COLOR.get(subject, NAVY)
    pdf.add_page()
    pdf.set_fill_color(*color)
    pdf.rect(0, 0, PAGE_W, 78, style="F")
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("lat", "B", 9.5)
    pdf.set_xy(MARGIN, 15)
    pdf.cell(CONTENT_W, 5, "TELANGANA INTERMEDIATE  |  SECOND YEAR  |  PUBLIC EXAM 2027")
    pdf.set_xy(MARGIN, 24)
    pdf.set_font("lat", "B", 27)
    pdf.multi_cell(CONTENT_W, 11, title)
    pdf.set_xy(MARGIN, 58)
    pdf.set_font("tel" if telugu else "lat", "", 12.4 if telugu else 11.5)
    pdf.multi_cell(CONTENT_W, 7.0 if telugu else 6.4, subtitle)
    pdf.set_text_color(0, 0, 0)

    y = 88
    pdf.set_xy(MARGIN, y)
    pdf.set_font("lat", "B", 10)
    pdf.set_text_color(*color)
    pdf.cell(CONTENT_W, 5.5, "WHAT THIS PDF CONTAINS", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("tel" if telugu else "lat", "", 9.6 if telugu else 9.4)
    for ln in lines:
        pdf.set_x(MARGIN + 1)
        pdf.multi_cell(CONTENT_W - 1, 5.2, "-   " + ln)

    y = pdf.get_y() + 6
    pdf.set_xy(MARGIN, y)
    pdf.set_font("lat", "B", 10)
    pdf.set_text_color(*color)
    pdf.cell(CONTENT_W, 5.5, "CONTENTS", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("tel" if telugu else "lat", "", 9.6 if telugu else 9.4)
    for t in toc:
        pdf.set_x(MARGIN + 1)
        pdf.multi_cell(CONTENT_W - 1, 5.2, "-   " + t)

    pdf.set_y(-34)
    pdf.set_draw_color(*RULE)
    pdf.set_line_width(0.2)
    pdf.line(MARGIN, pdf.get_y(), PAGE_W - MARGIN, pdf.get_y())
    pdf.set_y(pdf.get_y() + 2)
    pdf.set_font("lat", "", 7.6)
    pdf.set_text_color(*GREY)
    pdf.multi_cell(CONTENT_W, 3.9,
                   "Compiled 10 December 2026, for the February-March 2027 public examinations. "
                   "Every question in this series is taken from publicly available TS board textbook "
                   "answers, model papers, question banks and previous question papers on the open web "
                   "(tsboardsolutions.in and other public study sites). No private file and no Drive "
                   "material has been used. Exact figures must be checked against your own textbook "
                   "and the latest official statistics before the examination.")
    pdf.set_text_color(0, 0, 0)


def subject_page(pdf, subject, label, heading, note="", telugu=False):
    color = SUBJECT_COLOR.get(subject, NAVY)
    pdf.add_page()
    # band
    pdf.set_fill_color(*color)
    pdf.rect(0, 0, PAGE_W, 24, style="F")
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("lat", "B", 7.6)
    pdf.set_xy(MARGIN, 7)
    tag = "   |   HIGH-PRIORITY QUESTION BANK"
    lab = label.upper() + tag
    if not telugu:
        pdf.multi_cell(CONTENT_W, 4.2, lab)
    else:
        pdf.cell(pdf.get_string_width(lab) + 1, 4.2, lab)
        pdf.set_font("tel", "", 9.0)
        pdf.cell(CONTENT_W, 4.2, "   |   \u0c2a\u0c4d\u0c30\u0c27\u0c3e\u0c28 \u0c2a\u0c4d\u0c30\u0c36\u0c4d\u0c28\u0c32\u0c41")
    pdf.set_xy(MARGIN, 13.4)
    if telugu:
        pdf.set_font("tel", "", 13.2)
        pdf.multi_cell(CONTENT_W, 8.6, heading)
    else:
        pdf.set_font("lat", "B", 14.5)
        pdf.multi_cell(CONTENT_W, 8, heading)
    pdf.set_text_color(0, 0, 0)
    pdf.set_y(30)
    if note:
        pdf.set_font("tel" if telugu else "lat", "", 9.6 if telugu else 9)
        pdf.set_text_color(*GREY)
        pdf.multi_cell(CONTENT_W, 6.0 if telugu else 4.7, note)
        pdf.set_text_color(0, 0, 0)
        pdf.ln(1)


def h2(pdf, text, subject="commerce", telugu=False):
    color = SUBJECT_COLOR.get(subject, NAVY)
    pdf.set_font("tel" if telugu else "lat", "", 11.4 if telugu else 11)
    hh = pdf.multi_cell(CONTENT_W, 6.2 if telugu else 5.6, text, dry_run=True, output="HEIGHT")
    if pdf.get_y() + hh + 6 > 252:
        pdf.add_page()
    pdf.ln(2)
    pdf.set_text_color(*color)
    pdf.multi_cell(CONTENT_W, 6.2 if telugu else 5.6, text)
    y = pdf.get_y()
    pdf.set_draw_color(*color)
    pdf.set_line_width(0.5)
    pdf.line(MARGIN, y + 0.4, MARGIN + 30, y + 0.4)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(2.2)


def question(pdf, num, marks, text, subject="commerce", telugu=False):
    color = SUBJECT_COLOR.get(subject, NAVY)
    pdf.set_font("tel" if telugu else "lat", "", 9.8)
    h = pdf.multi_cell(CONTENT_W - 9, 5.3, text, dry_run=True, output="HEIGHT")
    box_h = h + 8
    if pdf.get_y() + box_h > 272:
        pdf.add_page()
    pdf.ln(1.5)
    y = pdf.get_y()
    pdf.set_fill_color(*LIGHT)
    pdf.set_draw_color(*color)
    pdf.set_line_width(0.2)
    pdf.rect(MARGIN, y, CONTENT_W, box_h, style="F")
    pdf.set_fill_color(*color)
    pdf.rect(MARGIN, y, 1.6, box_h, style="F")
    pdf.set_xy(MARGIN + 4, y + 2)
    pdf.set_font("lat", "B", 7.8)
    pdf.set_text_color(*color)
    pdf.cell(CONTENT_W - 8, 3.6, "Q%s    %s MARKS" % (num, marks))
    pdf.set_text_color(0, 0, 0)
    pdf.set_xy(MARGIN + 4, y + 6)
    pdf.set_font("tel" if telugu else "lat", "", 9.8)
    pdf.multi_cell(CONTENT_W - 9, 5.3, text)
    pdf.set_y(y + box_h + 1.2)


def para(pdf, text, size=9.3, telugu=False, color=(0, 0, 0), indent=0):
    if telugu:
        pdf.set_font("tel", "", size + 1.6)
        lead = 6.2
        text = text.replace("**", "")
    else:
        pdf.set_font("lat", "", size)
        lead = 4.65
    pdf.set_text_color(*color)
    pdf.set_x(MARGIN + indent)
    pdf.multi_cell(CONTENT_W - indent, lead, text, markdown=not telugu)
    pdf.set_text_color(0, 0, 0)


def bullets(pdf, items, size=9.0, telugu=False, indent=3):
    for it in items:
        if pdf.get_y() > 268:
            pdf.add_page()
        if telugu:
            pdf.set_font("tel", "", size + 1.6)
            pdf.set_x(MARGIN + indent)
            pdf.multi_cell(CONTENT_W - indent, 6.1, "-  " + it.replace("**", ""))
        else:
            pdf.set_font("lat", "", size)
            pdf.set_x(MARGIN + indent)
            pdf.cell(3.2, 4.55, chr(0x2022))
            pdf.set_x(MARGIN + indent + 4)
            pdf.multi_cell(CONTENT_W - indent - 4, 4.55, it, markdown=True)


def trick(pdf, text, subject="commerce", telugu=False):
    fsize = 9.6 if telugu else 8.9
    lead = 5.9 if telugu else 4.5
    pdf.set_font("tel" if telugu else "lat", "", fsize)
    h = pdf.multi_cell(CONTENT_W - 8, lead, text, dry_run=True, output="HEIGHT")
    if pdf.get_y() + h + 7 > 272:
        pdf.add_page()
    pdf.ln(1.4)
    y = pdf.get_y()
    pdf.set_fill_color(*CREAM)
    pdf.set_draw_color(*CREAM_EDGE)
    pdf.set_line_width(0.25)
    pdf.rect(MARGIN, y, CONTENT_W, h + 6.4, style="DF")
    pdf.set_xy(MARGIN + 3.5, y + 1.8)
    pdf.set_font("lat", "B", 7.6)
    pdf.set_text_color(128, 90, 0)
    pdf.cell(0, 3.4, "MEMORY TRICK" if not telugu else "\u0c1c\u0c4d\u0c1e\u0c3e\u0c2a\u0c15 \u0c38\u0c42\u0c24\u0c4d\u0c30\u0c02", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(0, 0, 0)
    pdf.set_xy(MARGIN + 3.5, y + 5.4)
    pdf.set_font("tel" if telugu else "lat", "", fsize)
    pdf.multi_cell(CONTENT_W - 7, lead, text.replace("**", "") if telugu else text, markdown=not telugu)
    pdf.set_y(y + h + 7)


def words(pdf, items, telugu=False):
    if not items:
        return
    fam = "tel" if telugu else "lat"
    # estimate the height of the whole block; move it as a unit if it will not fit
    total = 6.0
    for w, m in items:
        pdf.set_font(fam, "", 9.4 if telugu else 8.3)
        if telugu:
            total += pdf.multi_cell(CONTENT_W - 4, 5.6, "-  " + w + " = " + m,
                                    dry_run=True, output="HEIGHT")
        else:
            pdf.set_font("lat", "B", 8.3)
            ww = min(pdf.get_string_width(w) + 2.4, 46)
            total += max(4.3, pdf.multi_cell(CONTENT_W - 4 - ww, 4.3, "- " + m,
                                             dry_run=True, output="HEIGHT"))
    if pdf.get_y() + total > 272:
        pdf.add_page()
    pdf.set_font("lat", "B", 7.8)
    pdf.set_text_color(*GREY)
    pdf.cell(0, 4, "DIFFICULT WORDS - MEANINGS", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(0.6)
    for w, m in items:
        if pdf.get_y() > 268:
            pdf.add_page()
        if telugu:
            pdf.set_font("tel", "", 9.4)
            pdf.set_x(MARGIN + 2)
            pdf.multi_cell(CONTENT_W - 4, 5.6, "-  " + w + " = " + m)
        else:
            pdf.set_font("lat", "B", 8.3)
            pdf.set_x(MARGIN + 2)
            ww = min(pdf.get_string_width(w) + 2.4, 46)
            pdf.cell(ww, 4.3, w)
            pdf.set_font("lat", "", 8.3)
            pdf.multi_cell(CONTENT_W - 4 - ww, 4.3, "- " + m)
    pdf.ln(1.4)


def table(pdf, headers, rows, widths, size=8.3, head_color=None, subject="commerce", telugu=False):
    """Simple table. widths must sum to CONTENT_W."""
    color = head_color or SUBJECT_COLOR.get(subject, NAVY)
    assert abs(sum(widths) - CONTENT_W) < 0.6, (sum(widths), CONTENT_W)
    fam, fsz, lead = ("tel", size + 1.0, 5.4) if telugu else ("lat", size, 4.2)

    def draw_head():
        pdf.set_font(fam, "" if telugu else "B", fsz)
        pdf.set_fill_color(*color)
        pdf.set_text_color(255, 255, 255)
        y = pdf.get_y()
        hmax = 0
        heights = []
        for w, h in zip(widths, headers):
            heights.append(pdf.multi_cell(w, lead, h, dry_run=True, output="HEIGHT", align="L"))
        hmax = max(heights) + 2.4
        x = MARGIN
        for w, h in zip(widths, headers):
            pdf.set_xy(x, y)
            pdf.cell(w, hmax, "", border=0, fill=True)
            pdf.set_xy(x + 1.2, y + 1.2)
            pdf.multi_cell(w - 2.4, lead, h, align="L")
            x += w
        pdf.set_y(y + hmax)
        pdf.set_text_color(0, 0, 0)

    if pdf.get_y() > 258:
        pdf.add_page()
    draw_head()
    for i, row in enumerate(rows):
        if pdf.get_y() > 262:
            pdf.add_page()
            draw_head()
        y = pdf.get_y()
        pdf.set_font(fam, "", fsz)
        hs = []
        for w, cell in zip(widths, row):
            hs.append(pdf.multi_cell(w - 2.4, lead, str(cell), dry_run=True, output="HEIGHT", align="L"))
        hmax = max(hs) + 1.8
        if i % 2 == 1:
            pdf.set_fill_color(248, 249, 251)
            pdf.rect(MARGIN, y, CONTENT_W, hmax, style="F")
        x = MARGIN
        for w, cell in zip(widths, row):
            pdf.set_xy(x + 1.2, y + 0.9)
            pdf.multi_cell(w - 2.4, lead, str(cell), align="L")
            x += w
        pdf.set_draw_color(*RULE)
        pdf.set_line_width(0.15)
        pdf.line(MARGIN, y + hmax, MARGIN + CONTENT_W, y + hmax)
        pdf.set_y(y + hmax)
    pdf.ln(2)


def one_liners(pdf, rows, wq=112, size=8.6, telugu=False):
    """rows: (question, answer) compact 2-mark pairs."""
    fam = "tel" if telugu else "lat"
    fs, lead = (size + 1.4, 6.0) if telugu else (size, 4.4)
    for q, a in rows:
        pdf.set_font(fam, "", fs)
        hq = pdf.multi_cell(wq, lead, q, dry_run=True, output="HEIGHT")
        ha = pdf.multi_cell(CONTENT_W - wq - 3, lead, a, dry_run=True, output="HEIGHT")
        h = max(hq, ha, lead) + 1.4
        if pdf.get_y() + h > 270:
            pdf.add_page()
        y = pdf.get_y()
        pdf.set_font(fam, "", fs)
        pdf.set_xy(MARGIN, y)
        pdf.multi_cell(wq, lead, q)
        pdf.set_xy(MARGIN + wq + 3, y)
        pdf.multi_cell(CONTENT_W - wq - 3, lead, a)
        pdf.set_y(y + h)
    pdf.ln(1.6)


def numbered(pdf, items, size=9.0, start=1):
    n = start
    for it in items:
        if pdf.get_y() > 268:
            pdf.add_page()
        pdf.set_font("lat", "", size)
        pdf.set_x(MARGIN + 2)
        pdf.cell(6, 4.55, "%d." % n)
        pdf.set_x(MARGIN + 8)
        pdf.multi_cell(CONTENT_W - 8, 4.55, it, markdown=True)
        n += 1


def footer(pdf, left):
    pdf.set_y(-11)
    pdf.set_draw_color(*RULE)
    pdf.set_line_width(0.2)
    y = pdf.get_y()
    pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
    pdf.set_y(y + 0.8)
    pdf.set_font("lat", "", 7)
    pdf.set_text_color(*GREY)
    pdf.cell(CONTENT_W - 18, 4, left)
    pdf.cell(18, 4, "%d" % pdf.page_no(), align="R")
    pdf.set_text_color(0, 0, 0)
