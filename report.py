"""Builds the downloadable PDF report for the Personal Security Checkup."""

from datetime import date

from fpdf import FPDF

INK = (31, 42, 68)
CORAL = (228, 87, 46)
MUTED = (94, 102, 120)
LINE = (233, 225, 212)
PAPER = (251, 246, 238)

GUIDANCE = [
    ("CISA Secure Our World (United States)", "https://www.cisa.gov/secure-our-world"),
    ("NCSC Cyber Aware (United Kingdom)", "https://www.ncsc.gov.uk/cyberaware"),
    ("Get Cyber Safe (Canada)", "https://www.getcybersafe.gc.ca/"),
    ("Australian Cyber Security Centre", "https://www.cyber.gov.au/"),
    ("Have I Been Pwned (check your email)", "https://haveibeenpwned.com/"),
]


def _rgb(score):
    return (46, 125, 91) if score >= 70 else ((199, 129, 26) if score >= 50 else CORAL)


def _safe(text):
    """Core PDF fonts support Latin-1 only."""
    return (text.replace("\u2013", "-").replace("\u2014", "-").replace("\u2019", "'")
            .replace("\u201c", '"').replace("\u201d", '"').encode("latin-1", "replace").decode("latin-1"))


class _PDF(FPDF):
    def __init__(self, version, repo):
        super().__init__(format="Letter")
        self.version, self.repo = version, repo
        self.set_margins(18, 16, 18)
        self.set_auto_page_break(True, 18)

    def footer(self):
        self.set_y(-13)
        self.set_font("Helvetica", "", 7.5)
        self.set_text_color(*MUTED)
        self.cell(0, 4, _safe(f"Personal Security Checkup v{self.version} - built by Edward Owusu, CISA - {self.repo}"),
                  align="L")
        self.cell(0, 4, f"Page {self.page_no()}", align="R")


def build_pdf(score, label, message, areas, plan, version, repo):
    """Return the report as bytes. areas: [(title, score)], plan: [{'area','action'}]."""
    pdf = _PDF(version, repo)
    pdf.add_page()
    w = pdf.epw

    # header band
    pdf.set_fill_color(*INK)
    pdf.rect(0, 0, pdf.w, 34, "F")
    pdf.set_fill_color(*CORAL)
    pdf.rect(0, 34, pdf.w, 1.6, "F")
    pdf.set_xy(18, 9)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 9, "My Security Checkup Report")
    pdf.set_xy(18, 20)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 6, _safe(f"Personal Security Checkup  |  {date.today():%B %d, %Y}"))

    # score panel
    y = 44
    pdf.set_fill_color(*PAPER)
    pdf.set_draw_color(*LINE)
    pdf.rect(18, y, w, 38, "DF")
    c = _rgb(score)
    pdf.set_xy(22, y + 4)
    pdf.set_text_color(*c)
    pdf.set_font("Helvetica", "B", 40)
    pdf.cell(40, 18, str(score), align="C")
    pdf.set_xy(22, y + 22)
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(*MUTED)
    pdf.cell(40, 5, "out of 100", align="C")
    pdf.set_xy(22, y + 28)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(*c)
    pdf.cell(40, 6, _safe(label), align="C")
    pdf.set_xy(70, y + 8)
    pdf.set_text_color(*INK)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 6, "Overall security score")
    pdf.set_xy(70, y + 15)
    pdf.set_font("Helvetica", "", 10.5)
    pdf.multi_cell(w - 56, 5.5, _safe(message), align="L")

    # area scores
    pdf.set_xy(18, y + 46)
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(*INK)
    pdf.cell(0, 7, "Scores by area", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    bar_x, bar_w = 75, w - 75 + 18 - 14
    for title, s in areas:
        yy = pdf.get_y()
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(*INK)
        pdf.cell(55, 6, _safe(title))
        pdf.set_fill_color(*LINE)
        pdf.rect(bar_x, yy + 1.6, bar_w, 3, "F")
        pdf.set_fill_color(*_rgb(s))
        pdf.rect(bar_x, yy + 1.6, max(bar_w * s / 100, 0.8), 3, "F")
        pdf.set_xy(bar_x + bar_w + 2, yy)
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(12, 6, str(s), align="R", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(1.2)

    # action plan
    pdf.ln(4)
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(*INK)
    pdf.cell(0, 7, "Your action plan, most important first", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    if not plan:
        pdf.set_font("Helvetica", "", 10.5)
        pdf.multi_cell(w, 5.5, "You are following best practice in every area checked. Re-take the checkup every few months.")
    for n, p in enumerate(plan, 1):
        if pdf.get_y() > pdf.h - 40:
            pdf.add_page()
        yy = pdf.get_y()
        pdf.set_fill_color(*(CORAL if n <= 5 else INK))
        pdf.ellipse(18, yy + 0.5, 6, 6, "F")
        pdf.set_xy(18, yy + 0.5)
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Helvetica", "B", 8)
        pdf.cell(6, 6, str(n), align="C")
        pdf.set_xy(27, yy)
        pdf.set_text_color(*MUTED)
        pdf.set_font("Helvetica", "B", 7.5)
        pdf.cell(0, 4, _safe(p["area"].upper() + ("   |   DO THIS FIRST" if n <= 5 else "")),
                 new_x="LMARGIN", new_y="NEXT")
        pdf.set_x(27)
        pdf.set_text_color(*INK)
        pdf.set_font("Helvetica", "", 10.5)
        pdf.multi_cell(w - 9, 5.3, _safe(p["action"]), align="L", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2.2)

    # guidance
    if pdf.get_y() > pdf.h - 60:
        pdf.add_page()
    pdf.ln(3)
    pdf.set_draw_color(*LINE)
    pdf.line(18, pdf.get_y(), 18 + w, pdf.get_y())
    pdf.ln(4)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(*INK)
    pdf.cell(0, 6, "Trusted guidance", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9.5)
    for name, url in GUIDANCE:
        pdf.set_text_color(*INK)
        pdf.cell(78, 5.5, _safe(name))
        pdf.set_text_color(*CORAL)
        pdf.cell(0, 5.5, url, link=url, new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 8.5)
    pdf.set_text_color(*MUTED)
    pdf.multi_cell(w, 4.5, _safe(
        "This report is an educational self-assessment based on your own answers. It is not a professional security "
        "audit, and a good score does not guarantee you are safe. Your answers were not stored or sent anywhere; this "
        "report was created only for you."))
    return bytes(pdf.output())
