from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether
)
from xml.sax.saxutils import escape
import csv

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
OUTPUT = DOCS / "CyberSecurity_Namrata_Vishwakarma_Phase1_Report_FINAL.pdf"

def read_text(path, fallback="Source file not available."):
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return fallback

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="CoverTitle", parent=styles["Title"],
    fontName="Helvetica-Bold", fontSize=22, leading=28,
    alignment=TA_CENTER, textColor=colors.HexColor("#17365D"),
    spaceAfter=18
))
styles.add(ParagraphStyle(
    name="SubTitle", parent=styles["Normal"],
    fontSize=11, leading=16, alignment=TA_CENTER,
    textColor=colors.HexColor("#404040"), spaceAfter=8
))
styles.add(ParagraphStyle(
    name="Section", parent=styles["Heading1"],
    fontSize=15, leading=19, textColor=colors.HexColor("#17365D"),
    spaceBefore=12, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="SubSection", parent=styles["Heading2"],
    fontSize=11, leading=14, textColor=colors.HexColor("#2F5597"),
    spaceBefore=8, spaceAfter=4
))
styles.add(ParagraphStyle(
    name="BodySmall", parent=styles["BodyText"],
    fontSize=9, leading=13, spaceAfter=6
))
styles.add(ParagraphStyle(
    name="Cell", parent=styles["BodyText"],
    fontSize=8, leading=10
))

story = []

def para(text, style="BodySmall"):
    story.append(Paragraph(text, styles[style]))

def heading(text):
    para(escape(text), "Section")

def add_source_summary(filename, title, max_chars=6500):
    path = DOCS / filename
    content = read_text(path)
    heading(title)
    if content.startswith("Source file not available."):
        para(escape(content))
        return
    content = content[:max_chars]
    for line in content.splitlines():
        line = line.strip()
        if not line:
            story.append(Spacer(1, 3))
            continue
        if line.startswith("#"):
            text = line.lstrip("# ").strip()
            para(escape(text), "SubSection")
        elif line.startswith(("- ", "* ")):
            para("&bull; " + escape(line[2:]))
        elif len(line) > 3 and line[0].isdigit() and line[1:3] in (". ", ") "):
            para(escape(line))
        else:
            para(escape(line))

story.append(Spacer(1, 0.8 * inch))
para("CYBERSECURITY PROJECT REPORT", "CoverTitle")
para("Aura Workforce / Aegis Shield", "SubTitle")
story.append(Spacer(1, 0.25 * inch))
para("Phase 1: Foundation — Days 1 to 5", "SubTitle")
story.append(Spacer(1, 0.4 * inch))

cover_data = [
    ["Prepared by", "Namrata Vishwakarma"],
    ["Project track", "Cyber Security"],
    ["Report date", "23 October 2026"],
    ["Document status", "Draft for review — evidence validation pending"],
]
table = Table(cover_data, colWidths=[1.6 * inch, 3.8 * inch])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#D9EAF7")),
    ("TEXTCOLOR", (0, 0), (-1, -1), colors.HexColor("#202020")),
    ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
    ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
    ("FONTSIZE", (0, 0), (-1, -1), 10),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("TOPPADDING", (0, 0), (-1, -1), 8),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
]))
story.append(table)
story.append(Spacer(1, 0.35 * inch))
para(
    "Purpose: document Phase 1 data classification, threat modelling, "
    "security policy work, safe lab evidence and account-review status. "
    "This report distinguishes generated candidate findings from validated issues."
)
story.append(PageBreak())

heading("1. Executive Summary")
para(
    "Phase 1 establishes a foundation for security governance and risk review "
    "for the fictional Aura Workforce / Aegis Shield environment. Project files "
    "include a threat model, threat register, policy documents, local lab evidence "
    "and a draft account-audit report."
)
para(
    "The account-audit script generated 302 candidate findings from the supplied "
    "workbook. These are leads requiring owner validation, not confirmed security "
    "incidents. Validation-vault comparison and final evidence review remain pending."
)

heading("2. Scope and Assumptions")
para(
    "The documented design includes login and identity controls, a web application, "
    "API, database, payroll engine, ledger, AI layer and dashboards. The model assumes "
    "the internet is untrusted, HTTPS and strong identity controls are expected, "
    "and internal network location alone does not establish trust. The database may "
    "contain Confidential or Restricted data. The AI layer is advisory and must not "
    "directly execute payroll or ledger transactions."
)

add_source_summary("threat_model.md", "3. Threat Model")
add_source_summary("threat_policy_mapping.csv", "4. Threat-to-Policy Mapping", 4000)
add_source_summary("data_classification_summary.csv", "5. Data Classification Summary", 2000)

heading("6. Threat Register Overview")
register = DOCS / "threat_register.csv"
try:
    with register.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    if rows:
        para("The project threat register contains the following columns and sample entries:")
        for row in rows[:9]:
            para(escape(" | ".join(row[:7])))
        para("Only a sample is reproduced here; refer to the project threat_register.csv for the full register.")
except (OSError, csv.Error) as e:
    para("Threat register could not be read: " + escape(str(e)))

heading("7. Security Policies")
policy_dir = DOCS / "policies"
policy_names = [
    "acceptable-use-awareness.md", "access-control.md",
    "backup-recovery.md", "data-classification-handling.md",
    "encryption.md", "incident-response.md", "logging-monitoring.md",
    "passwords-mfa.md", "secure-development.md", "third-parties-cloud.md"
]
for name in policy_names:
    path = policy_dir / name
    if path.exists():
        para(escape(name), "SubSection")
        content = read_text(path, "")
        lines = [x.strip() for x in content.splitlines() if x.strip()]
        for line in lines[:5]:
            para(escape(line.lstrip("# ").strip()))
    else:
        para(escape(name + " — file not found in expected location."))

add_source_summary("Day5_IAM_Account_Review_Report.md", "8. Day 5 — IAM Account Review")
add_source_summary("evidence_log.md", "9. Evidence Log")

heading("10. Local Lab Status")
para(
    "The project evidence log records local Docker lab checks for OWASP Juice Shop "
    "and DVWA, including HTTP 200 response checks. The screenshot file is present in "
    "the evidence folder, but its visual contents must be reviewed manually before "
    "the evidence can be considered verified."
)
para(
    "Do not run attacks against public systems. Keep testing limited to the authorised "
    "local lab and document the scope of each test."
)

heading("11. Findings and Limitations")
for item in [
    "302 total candidate account-audit findings were generated by the local audit script.",
    "290 candidates relate to no login for 90 or more days.",
    "7 candidates are High severity and 5 are Critical severity in the generated draft output.",
    "Some candidate categories concern exit-date activity, administrator accounts without MFA, and a possible shared/generic account.",
    "Candidate results must be compared with the original source workbook, validated with the data owner and checked against the programme validation vault.",
    "No candidate finding should be described as a confirmed incident until validation is complete.",
]:
    para("&bull; " + escape(item))

heading("12. Pending Actions Before Submission")
for item in [
    "Review the screenshot visually and confirm it shows the intended local lab state.",
    "Validate account-audit candidates against source records and document decisions.",
    "Compare the findings with the official validation vault if it is available in the programme portal.",
    "Obtain peer review of the policies and record changes.",
    "Check every evidence file and remove any unintended secrets or personal data.",
    "Follow the programme instructions for the required final PDF and any repository link.",
]:
    para("&bull; " + escape(item))

heading("13. Conclusion")
para(
    "Phase 1 project materials provide a starting point for data classification, "
    "threat modelling, policy development, local lab verification and IAM review. "
    "The report remains a draft for review until outstanding evidence and validation "
    "steps are completed."
)

para("Prepared by: Namrata Vishwakarma")
para("Status: Draft for review; not a confirmation of programme submission.")

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(0.65 * inch, 0.4 * inch, "Aura Workforce / Aegis Shield — Phase 1")
    canvas.drawRightString(7.85 * inch, 0.4 * inch, f"Page {doc.page}")
    canvas.restoreState()

doc = SimpleDocTemplate(
    str(OUTPUT), pagesize=A4,
    rightMargin=0.65 * inch, leftMargin=0.65 * inch,
    topMargin=0.65 * inch, bottomMargin=0.65 * inch,
    title="Cybersecurity Phase 1 Report - Namrata Vishwakarma",
    author="Namrata Vishwakarma"
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("PDF CREATED:", OUTPUT)
print("SIZE:", OUTPUT.stat().st_size, "bytes")
