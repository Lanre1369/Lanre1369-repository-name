from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

DARK_NAVY   = RGBColor(0x0D, 0x1B, 0x2A)
MID_BLUE    = RGBColor(0x1B, 0x4F, 0x72)
ACCENT_CYAN = RGBColor(0x00, 0xB4, 0xD8)
ACCENT_TEAL = RGBColor(0x0C, 0xB0, 0x9B)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY  = RGBColor(0xD0, 0xD8, 0xE4)
RED_ALERT   = RGBColor(0xE5, 0x3E, 0x3E)
GOLD        = RGBColor(0xF5, 0xA6, 0x23)


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, left, top, width, height, color):
    shape = slide.shapes.add_shape(1, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_tb(slide, text, left, top, width, height,
           size=16, bold=False, italic=False,
           color=WHITE, align=PP_ALIGN.LEFT, wrap=True):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tb.word_wrap = wrap
    tf = tb.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return tb


def base_slide(prs):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(sl, DARK_NAVY)
    add_rect(sl, 0, 0, 13.33, 0.08, ACCENT_CYAN)
    add_rect(sl, 0, 0.08, 0.06, 7.5, MID_BLUE)
    add_rect(sl, 0, 7.2, 13.33, 0.3, MID_BLUE)
    add_rect(sl, 0.06, 0.08, 13.27, 1.1, MID_BLUE)
    add_tb(sl, "Managing Cyber Risk | Financial Ecosystem 2026",
           0.3, 7.22, 10, 0.25, size=10, italic=True, color=LIGHT_GRAY)
    return sl


def bullet_slide(prs, title, bullets):
    sl = base_slide(prs)
    add_tb(sl, title, 0.3, 0.15, 12.7, 0.9, size=26, bold=True, color=ACCENT_CYAN)
    top = 1.45
    for b in bullets:
        add_rect(sl, 0.35, top + 0.14, 0.07, 0.07, ACCENT_TEAL)
        add_tb(sl, b, 0.58, top, 12.2, 0.58, size=15, color=LIGHT_GRAY)
        top += 0.68
    return sl


# ── SLIDE 1  TITLE ─────────────────────────────────────────────────────────
sl = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(sl, DARK_NAVY)
add_rect(sl, 0, 0, 13.33, 0.12, ACCENT_CYAN)
add_rect(sl, 0, 7.38, 13.33, 0.12, ACCENT_CYAN)
add_rect(sl, 9.6, 0.12, 3.73, 7.26, MID_BLUE)
add_rect(sl, 10.3, 0.12, 3.03, 7.26, RGBColor(0x11, 0x2B, 0x45))
add_rect(sl, 11.0, 0.12, 2.33, 7.26, RGBColor(0x15, 0x39, 0x5B))
add_tb(sl, "Managing Cyber Risk", 0.7, 1.5, 9.0, 1.1, size=44, bold=True, color=WHITE)
add_tb(sl, "in a Digitally Driven", 0.7, 2.65, 9.0, 0.9, size=36, bold=True, color=ACCENT_CYAN)
add_tb(sl, "Financial Ecosystem", 0.7, 3.5, 9.0, 0.9, size=36, bold=True, color=ACCENT_CYAN)
add_rect(sl, 0.7, 4.6, 4.2, 0.06, ACCENT_TEAL)
add_tb(sl, "7-Minute Executive Briefing  |  March 2026",
       0.7, 4.8, 8.5, 0.45, size=14, italic=True, color=LIGHT_GRAY)
add_tb(sl, "Cybersecurity & Financial Risk Management",
       0.7, 5.35, 8.5, 0.4, size=13, color=GOLD)

# ── SLIDE 2  AGENDA ────────────────────────────────────────────────────────
sl = base_slide(prs)
add_tb(sl, "Agenda", 0.3, 0.15, 12.7, 0.9, size=28, bold=True, color=ACCENT_CYAN)
agenda = [
    ("01", "The Digital Finance Landscape & Emerging Threats"),
    ("02", "Key Cyber Risks Facing Financial Institutions"),
    ("03", "Regulatory & Compliance Imperatives"),
    ("04", "Cyber Risk Management Framework"),
    ("05", "Building Cyber Resilience — Strategic Actions"),
    ("06", "Metrics, Governance & Board Oversight"),
]
for i, (num, label) in enumerate(agenda):
    col = i % 2
    row = i // 2
    lft = 0.4 + col * 6.5
    tp = 1.5 + row * 1.65
    add_rect(sl, lft, tp, 0.72, 0.72, ACCENT_CYAN)
    add_tb(sl, num, lft, tp, 0.72, 0.72, size=20, bold=True, color=DARK_NAVY, align=PP_ALIGN.CENTER)
    add_tb(sl, label, lft + 0.88, tp + 0.1, 5.5, 0.55, size=16, color=LIGHT_GRAY)

# ── SLIDE 3  LANDSCAPE & THREATS ───────────────────────────────────────────
bullet_slide(prs, "The Digital Finance Landscape & Emerging Threats", [
    "Financial services process $10T+ daily across cloud, mobile, and API ecosystems",
    "Expanded attack surface: Open Banking, real-time payments, embedded finance, DeFi",
    "Threat actors: nation-state APTs, ransomware groups, insider threats, supply chains",
    "AI-powered attacks — deepfake fraud, automated phishing, adversarial ML poisoning",
    "2025: 47% surge in financial sector cyberattacks (IBM X-Force Threat Index)",
    "Average cost of a financial data breach: $6.08M — highest of any industry (Ponemon)",
])

# ── SLIDE 4  KEY RISKS ─────────────────────────────────────────────────────
sl = base_slide(prs)
add_tb(sl, "Key Cyber Risks Facing Financial Institutions",
       0.3, 0.15, 12.7, 0.9, size=26, bold=True, color=ACCENT_CYAN)
risks = [
    (RED_ALERT,              "Ransomware & Extortion",   "Encrypts core banking systems;\navg. ransom demand $4M+"),
    (GOLD,                   "Third-Party / Supply Chain","95% of FIs rely on\nvulnerable third-party vendors"),
    (ACCENT_CYAN,            "API & Cloud Misconfiguration","Open Banking APIs expose\ncustomer data at scale"),
    (ACCENT_TEAL,            "Insider Threats",          "Privileged access abuse —\ncauses 34% of breaches"),
    (RGBColor(0xA0,0x60,0xF0),"Advanced Persistent Threats","State-sponsored long-dwell\nattacks on SWIFT & FX systems"),
    (RGBColor(0xF0,0x60,0xA0),"Fraud & Synthetic Identity","AI-generated identities\nbypass KYC/AML controls"),
]
for i, (clr, title, desc) in enumerate(risks):
    col = i % 3
    row = i // 3
    lft = 0.4 + col * 4.25
    tp = 1.45 + row * 2.55
    add_rect(sl, lft, tp, 3.9, 2.2, MID_BLUE)
    add_rect(sl, lft, tp, 3.9, 0.1, clr)
    add_tb(sl, title, lft + 0.15, tp + 0.2, 3.6, 0.75, size=14, bold=True, color=clr)
    add_tb(sl, desc,  lft + 0.15, tp + 0.95, 3.6, 0.95, size=12, color=LIGHT_GRAY)

# ── SLIDE 5  REGULATORY ────────────────────────────────────────────────────
bullet_slide(prs, "Regulatory & Compliance Imperatives", [
    "DORA (EU) — Digital Operational Resilience Act: mandatory ICT risk management from Jan 2025",
    "NIST CSF 2.0 — New Govern function: board-level accountability for cyber risk",
    "Basel III Pillar 2 — Regulators require cyber risk as operational risk capital buffer",
    "SEC Cyber Disclosure Rules — Material incidents disclosed within 4 business days",
    "PCI DSS v4.0 — Enhanced authentication, API security, and continuous monitoring",
    "Non-compliance: up to 2% global annual turnover under DORA + severe reputational damage",
])

# ── SLIDE 6  FRAMEWORK ─────────────────────────────────────────────────────
sl = base_slide(prs)
add_tb(sl, "Cyber Risk Management Framework — NIST CSF 2.0",
       0.3, 0.15, 12.7, 0.9, size=24, bold=True, color=ACCENT_CYAN)
phases = [
    (ACCENT_TEAL,              "IDENTIFY",  "Asset inventory\nThreat modeling\nRisk quantification (FAIR)"),
    (MID_BLUE,                 "PROTECT",   "Zero-trust arch.\nMFA & PAM\nData encryption at rest/transit"),
    (GOLD,                     "DETECT",    "SIEM / SOAR\nBehavioral analytics\n24/7 SOC monitoring"),
    (RED_ALERT,                "RESPOND",   "IR playbooks\nCrisis communications\nForensic containment"),
    (ACCENT_CYAN,              "RECOVER",   "BCP / DR testing\nRTO < 4 hrs target\nLessons-learned loop"),
]
box_w = 2.28
gap  = 0.2
start = 0.35
tb_top = 1.45
for i, (clr, phase, desc) in enumerate(phases):
    lft = start + i * (box_w + gap)
    add_rect(sl, lft, tb_top, box_w, 1.0, clr)
    add_tb(sl, phase, lft, tb_top, box_w, 1.0, size=15, bold=True,
           color=DARK_NAVY, align=PP_ALIGN.CENTER)
    add_rect(sl, lft, tb_top + 1.0, box_w, 3.6, RGBColor(0x12, 0x2B, 0x45))
    add_tb(sl, desc, lft + 0.1, tb_top + 1.15, box_w - 0.2, 3.2,
           size=12, color=LIGHT_GRAY)
    if i < len(phases) - 1:
        add_tb(sl, "►", lft + box_w + 0.02, tb_top + 0.3, 0.22, 0.4,
               size=16, bold=True, color=ACCENT_CYAN)
add_tb(sl, "Governs all five functions — embed into enterprise risk management framework",
       0.35, 6.85, 12.5, 0.3, size=11, italic=True, color=GOLD)

# ── SLIDE 7  STRATEGIC ACTIONS ─────────────────────────────────────────────
bullet_slide(prs, "Building Cyber Resilience — Strategic Actions", [
    "Zero Trust Architecture — never trust, always verify; micro-segment critical systems",
    "AI-driven threat detection — behavioural baselines and anomaly detection at wire speed",
    "Third-party risk — continuous vendor assessment, contractual security SLAs & right-to-audit",
    "Red team & TLPT exercises — Threat-Led Penetration Testing aligned with TIBER-EU",
    "Cyber talent & culture — 24/7 SOC, cross-trained IT/Risk/Compliance/Legal teams",
    "Cyber insurance — quantify residual risk with FAIR model; align coverage accordingly",
])

# ── SLIDE 8  METRICS & GOVERNANCE ─────────────────────────────────────────
sl = base_slide(prs)
add_tb(sl, "Metrics, Governance & Board Oversight",
       0.3, 0.15, 12.7, 0.9, size=26, bold=True, color=ACCENT_CYAN)

add_tb(sl, "Key Risk Indicators (KRIs)", 0.4, 1.4, 5.8, 0.5, size=16, bold=True, color=GOLD)
kris = [
    "MTTD (Mean Time to Detect) < 60 minutes",
    "MTTR (Mean Time to Respond) < 4 hours",
    "Critical patches applied within SLA: > 98%",
    "Phishing simulation click rate < 3%",
    "Third-party risk assessments completed on time",
    "Cyber losses as % of operational risk capital",
]
for j, k in enumerate(kris):
    add_rect(sl, 0.4, 1.98 + j * 0.73, 0.09, 0.09, ACCENT_TEAL)
    add_tb(sl, k, 0.62, 1.91 + j * 0.73, 5.5, 0.58, size=13, color=LIGHT_GRAY)

add_tb(sl, "Board & Governance Model", 6.8, 1.4, 6.0, 0.5, size=16, bold=True, color=GOLD)
gov = [
    "Board Risk Committee — quarterly cyber briefings",
    "CISO with direct reporting line to CEO & Board",
    "Cyber risk integrated into ERM framework",
    "Annual board cyber literacy training mandate",
    "Incident escalation matrix with clear thresholds",
    "External cyber audit & independent assurance",
]
for j, g in enumerate(gov):
    add_rect(sl, 6.8, 1.98 + j * 0.73, 0.09, 0.09, ACCENT_CYAN)
    add_tb(sl, g, 7.02, 1.91 + j * 0.73, 5.9, 0.58, size=13, color=LIGHT_GRAY)

# ── SLIDE 9  CLOSING ───────────────────────────────────────────────────────
sl = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(sl, DARK_NAVY)
add_rect(sl, 0, 0, 13.33, 0.12, ACCENT_CYAN)
add_rect(sl, 0, 7.38, 13.33, 0.12, ACCENT_CYAN)
add_rect(sl, 9.5, 0.12, 3.83, 7.26, MID_BLUE)
add_rect(sl, 10.3, 0.12, 3.03, 7.26, RGBColor(0x11, 0x2B, 0x45))

add_tb(sl, "Key Takeaways & Call to Action",
       0.7, 0.75, 8.5, 0.75, size=24, bold=True, color=ACCENT_CYAN)
add_rect(sl, 0.7, 1.5, 4.5, 0.06, ACCENT_TEAL)

takeaways = [
    "Cyber risk IS business risk — elevate it to a boardroom strategic priority.",
    "Regulations are tightening — compliance is a floor, not a ceiling.",
    "Resilience over prevention: assume breach; invest in rapid detection & recovery.",
    "Human element = #1 attack vector — security culture & awareness are non-negotiable.",
    "Measure what matters: KRIs must drive decisions, not just dashboard reports.",
]
for j, t in enumerate(takeaways):
    add_rect(sl, 0.65, 1.72 + j * 0.9, 0.09, 0.09, GOLD)
    add_tb(sl, t, 0.88, 1.65 + j * 0.9, 8.2, 0.75, size=14, color=WHITE)

add_rect(sl, 0.7, 6.3, 8.2, 0.06, ACCENT_TEAL)
add_tb(sl, '"In cyber security, the question is not IF you will be attacked, but WHEN — and how fast you recover."',
       0.7, 6.45, 8.2, 0.65, size=12, italic=True, color=GOLD, align=PP_ALIGN.CENTER)

out = r"C:\Users\WELCOME\Downloads\uigen\Cyber_Risk_Financial_Ecosystem.pptx"
prs.save(out)
print("Saved:", out)
