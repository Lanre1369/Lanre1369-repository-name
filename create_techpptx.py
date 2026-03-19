"""
Technology-Driven Innovation as a Tool for Market Expansion
PowerPoint generator — 9 slides, bold text, embedded PNG icons via Pillow
"""

import io
import math
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

# ── palette ──────────────────────────────────────────────────────────────────
DEEP_DARK   = RGBColor(0x06, 0x0E, 0x1A)
NAVY        = RGBColor(0x0A, 0x1F, 0x3D)
MID_BLUE    = RGBColor(0x0D, 0x3B, 0x6E)
ELECTRIC    = RGBColor(0x00, 0xC2, 0xFF)
VIOLET      = RGBColor(0x74, 0x3A, 0xD5)
GREEN_NEON  = RGBColor(0x00, 0xE6, 0x76)
AMBER       = RGBColor(0xFF, 0xB3, 0x00)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
SILVER      = RGBColor(0xC8, 0xD6, 0xE5)
CARD_BG     = RGBColor(0x0F, 0x2A, 0x50)

# ── Pillow icon builder ───────────────────────────────────────────────────────
def icon_png(symbol, bg_rgb, fg_rgb=(255,255,255), size=160):
    """Render a Unicode symbol onto a round coloured disc; return PNG bytes."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([0, 0, size-1, size-1], fill=bg_rgb)
    try:
        font = ImageFont.truetype("seguiemj.ttf", int(size * 0.48))
    except Exception:
        try:
            font = ImageFont.truetype("arial.ttf", int(size * 0.48))
        except Exception:
            font = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), symbol, font=font)
    tx = (size - (bbox[2] - bbox[0])) // 2 - bbox[0]
    ty = (size - (bbox[3] - bbox[1])) // 2 - bbox[1]
    draw.text((tx, ty), symbol, font=font, fill=fg_rgb)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf


def bar_chart_png(values, labels, colors, w=520, h=300):
    """Return a simple horizontal-bar-chart PNG."""
    img = Image.new("RGBA", (w, h), (0x0F, 0x2A, 0x50, 255))
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", 16)
        font_s = ImageFont.truetype("arial.ttf", 13)
    except Exception:
        font = font_s = ImageFont.load_default()
    mx = max(values)
    bar_h = 34
    gap   = 16
    lbl_w = 148
    pad   = 18
    for i, (val, lbl, col) in enumerate(zip(values, labels, colors)):
        y = pad + i * (bar_h + gap)
        bar_w = int((val / mx) * (w - lbl_w - pad - 20))
        draw.rounded_rectangle([lbl_w, y, lbl_w + bar_w, y + bar_h],
                                radius=6, fill=col)
        draw.text((8, y + 8), lbl, font=font_s, fill=(200, 214, 229))
        draw.text((lbl_w + bar_w + 6, y + 8), f"{val}%", font=font, fill=(255,255,255))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf


def globe_png(size=300):
    """Draw a stylised globe using concentric arcs."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx = cy = size // 2
    r  = size // 2 - 4
    # outer ring
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], outline=(0, 194, 255), width=4)
    # latitude lines
    for frac in [0.25, 0.5, 0.75]:
        ry = int(r * frac)
        x0 = int(cx - math.sqrt(max(0, r*r - ry*ry)))
        x1 = int(cx + math.sqrt(max(0, r*r - ry*ry)))
        draw.arc([x0, cy-ry, x1, cy+ry], start=180, end=360,
                 fill=(0, 194, 255), width=2)
        draw.arc([x0, cy-ry, x1, cy+ry], start=0, end=180,
                 fill=(0, 194, 255, 120), width=2)
    # meridian
    draw.ellipse([cx-4, cy-r, cx+4, cy+r], outline=(0, 194, 255, 140), width=2)
    draw.ellipse([cx-r//2, cy-r, cx+r//2, cy+r], outline=(0, 194, 255, 80), width=2)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf


def rocket_png(size=200):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx = size // 2
    # body
    draw.polygon([(cx-20,size-60),(cx+20,size-60),(cx+14,40),(cx,20),(cx-14,40)],
                 fill=(0, 194, 255))
    # fins
    draw.polygon([(cx-20,size-60),(cx-38,size-25),(cx-20,size-35)], fill=(116,58,213))
    draw.polygon([(cx+20,size-60),(cx+38,size-25),(cx+20,size-35)], fill=(116,58,213))
    # window
    draw.ellipse([cx-10,65,cx+10,85], fill=(255,255,255,200))
    # flame
    draw.polygon([(cx-12,size-55),(cx+12,size-55),(cx+6,size-20),(cx,size-8),(cx-6,size-20)],
                 fill=(255,179,0,220))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf


# ── pptx helpers ─────────────────────────────────────────────────────────────
prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def rect(slide, l, t, w, h, color, alpha_workaround=False):
    sh = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    sh.line.fill.background()
    return sh


def tb(slide, text, l, t, w, h,
       size=16, bold=True, italic=False,
       color=WHITE, align=PP_ALIGN.LEFT, wrap=True):
    box = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    box.word_wrap = wrap
    tf = box.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size  = Pt(size)
    run.font.bold  = bold
    run.font.italic = italic
    run.font.color.rgb = color
    return box


def add_img(slide, buf, l, t, w, h=None):
    if h:
        return slide.shapes.add_picture(buf, Inches(l), Inches(t),
                                        Inches(w), Inches(h))
    return slide.shapes.add_picture(buf, Inches(l), Inches(t), Inches(w))


def chrome(slide, title_text):
    """Standard chrome: top bar, side stripe, footer, title band."""
    set_bg(slide, DEEP_DARK)
    rect(slide, 0, 0, 13.33, 0.1,  ELECTRIC)
    rect(slide, 0, 0.1, 0.07, 7.5, MID_BLUE)
    rect(slide, 0.07, 0.1, 13.26, 1.15, NAVY)
    rect(slide, 0, 7.22, 13.33, 0.28, NAVY)
    tb(slide, title_text, 0.25, 0.18, 12.8, 0.9,
       size=26, bold=True, color=ELECTRIC)
    tb(slide, "Technology-Driven Innovation | Market Expansion 2026",
       0.25, 7.24, 10, 0.22, size=9, bold=False, italic=True, color=SILVER)


# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 1 — TITLE
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(sl, DEEP_DARK)

# Gradient-ish layered blocks
rect(sl, 0,    0,   13.33, 7.5,  DEEP_DARK)
rect(sl, 7.8,  0,   5.53,  7.5,  NAVY)
rect(sl, 9.0,  0,   4.33,  7.5,  MID_BLUE)
rect(sl, 10.2, 0,   3.13,  7.5,  RGBColor(0x0F, 0x2D, 0x5E))

# Top/bottom accent bars
rect(sl, 0, 0,    13.33, 0.13, ELECTRIC)
rect(sl, 0, 7.37, 13.33, 0.13, ELECTRIC)

# Rocket image
rocket_buf = rocket_png(240)
add_img(sl, rocket_buf, 9.8, 1.5, 2.2, 4.2)

# Globe
globe_buf = globe_png(280)
add_img(sl, globe_buf, 7.2, 2.8, 2.5, 2.5)

# Titles
tb(sl, "Technology-Driven", 0.7, 1.0, 8.5, 1.1,
   size=44, bold=True, color=WHITE)
tb(sl, "Innovation", 0.7, 2.05, 8.5, 0.9,
   size=44, bold=True, color=ELECTRIC)
tb(sl, "as a Tool for Market Expansion", 0.7, 2.95, 8.5, 0.9,
   size=28, bold=True, color=AMBER)

rect(sl, 0.7, 4.1, 4.5, 0.07, GREEN_NEON)

tb(sl, "7-Minute Executive Presentation  |  March 2026",
   0.7, 4.28, 8.5, 0.45, size=14, bold=True, italic=True, color=SILVER)
tb(sl, "Strategy & Innovation Leadership Forum",
   0.7, 4.88, 8.5, 0.4, size=13, bold=True, color=GREEN_NEON)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 2 — AGENDA
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
chrome(sl, "Agenda — A 7-Minute Roadmap")

items = [
    ("01", "The Innovation Imperative in a Digital Economy",  ELECTRIC),
    ("02", "Key Technologies Reshaping Markets",              VIOLET),
    ("03", "Pathways to Market Expansion via Technology",     GREEN_NEON),
    ("04", "Strategic Framework for Tech-Led Growth",         AMBER),
    ("05", "Real-World Success Stories",                      RGBColor(0xFF,0x6B,0x6B)),
    ("06", "Metrics, Investment & ROI",                       RGBColor(0x00,0xE5,0xFF)),
    ("07", "Risks, Barriers & Mitigation",                    RGBColor(0xB2,0xFF,0x59)),
    ("08", "Key Takeaways & Call to Action",                  AMBER),
]
for i, (num, label, col) in enumerate(items):
    c = i % 2
    r = i // 2
    lft = 0.35 + c * 6.55
    tp  = 1.45 + r * 1.35
    rect(sl, lft, tp, 0.75, 0.75, col)
    tb(sl, num, lft, tp, 0.75, 0.75, size=20, bold=True,
       color=DEEP_DARK, align=PP_ALIGN.CENTER)
    tb(sl, label, lft + 0.9, tp + 0.1, 5.5, 0.55, size=15, bold=True, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 3 — INNOVATION IMPERATIVE
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
chrome(sl, "The Innovation Imperative in a Digital Economy")

bullet_pts = [
    "Global digital economy projected to reach $20.8 TRILLION by 2025 — 25% of world GDP",
    "Companies that lead digitally grow revenues 2.7× faster than industry peers",
    "74% of executives say technology innovation is their #1 competitive differentiator",
    "Digital-first entrants capture new markets in months — legacy firms take years",
    "COVID-19 compressed 10 years of digital adoption into 18 months — pace is permanent",
    "Innovation is no longer optional: Adapt, Disrupt, or Be Displaced",
]

# Stat circle — big number visual
rect(sl, 0.3, 1.35, 3.5, 3.8, CARD_BG)
rect(sl, 0.3, 1.35, 3.5, 0.08, ELECTRIC)
tb(sl, "$20.8T", 0.3, 1.55, 3.5, 1.2, size=38, bold=True,
   color=ELECTRIC, align=PP_ALIGN.CENTER)
tb(sl, "Global Digital\nEconomy by 2025", 0.3, 2.75, 3.5, 0.85,
   size=14, bold=True, color=SILVER, align=PP_ALIGN.CENTER)
rect(sl, 0.3, 3.6, 3.5, 0.06, GREEN_NEON)
tb(sl, "2.7× Faster Revenue\nGrowth for Digital Leaders", 0.3, 3.72, 3.5, 0.75,
   size=13, bold=True, color=AMBER, align=PP_ALIGN.CENTER)

for j, b in enumerate(bullet_pts):
    rect(sl, 4.1, 1.45 + j*0.78, 0.09, 0.09, GREEN_NEON)
    tb(sl, b, 4.32, 1.38 + j*0.78, 8.7, 0.65, size=13, bold=True, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 4 — KEY TECHNOLOGIES  (icon cards)
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
chrome(sl, "Key Technologies Reshaping Markets")

tech_icons = [
    ("🤖", (0,194,255),   "Artificial\nIntelligence",  "Personalisation,\npredictive analytics,\nautomation at scale"),
    ("☁️",  (116,58,213), "Cloud\nComputing",          "Infinite scalability,\nglobal deployment,\ncost optimisation"),
    ("📊", (0,230,118),   "Big Data &\nAnalytics",     "Real-time insights,\ndemand forecasting,\ncustomer intelligence"),
    ("🔗", (255,179,0),   "Blockchain &\nWeb3",        "Trustless transactions,\nsupply-chain traceability,\nnew revenue rails"),
    ("📱", (255,107,107), "Mobile &\n5G Connectivity", "Hyper-connected users,\nIoT ecosystems,\nreal-time services"),
    ("🛡️", (0,229,255),   "Cybersecurity\n& Trust",   "Enables digital trust,\nregulatory compliance,\nmarket access"),
]
for i, (sym, bg, title, desc) in enumerate(tech_icons):
    col = i % 3
    row = i // 2
    lft = 0.3 + col * 4.3
    tp  = 1.35 + (i // 3) * 2.9
    # card background
    rect(sl, lft, tp, 3.95, 2.6, CARD_BG)
    rect(sl, lft, tp, 3.95, 0.08, RGBColor(*bg))
    # icon image
    ic = icon_png(sym, bg, size=120)
    add_img(sl, ic, lft + 0.12, tp + 0.18, 0.85, 0.85)
    # title + desc
    tb(sl, title, lft + 1.1, tp + 0.2, 2.75, 0.75, size=14, bold=True,
       color=RGBColor(*bg))
    tb(sl, desc, lft + 0.15, tp + 1.1, 3.65, 1.3, size=12, bold=True, color=SILVER)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 5 — PATHWAYS TO MARKET EXPANSION
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
chrome(sl, "Pathways to Market Expansion via Technology")

# Globe visual
gb = globe_png(320)
add_img(sl, gb, 9.2, 1.5, 3.7, 3.7)

pathways = [
    (ELECTRIC,   "🌍  Geographic Expansion",   "Cloud & digital platforms eliminate physical barriers;\nreach new markets overnight with zero brick-and-mortar cost"),
    (GREEN_NEON, "👥  New Customer Segments",  "AI-powered hyper-personalisation captures underserved\nniches; mobile-first reaches the unbanked and Gen Z"),
    (AMBER,      "🔄  Product/Service Innovation","Digital R&D cycles compress time-to-market from years to\nweeks; APIs enable rapid ecosystem monetisation"),
    (VIOLET,     "🤝  Platform & Ecosystem Play","Technology-enabled marketplaces create network effects;\npartner APIs multiply distribution channels exponentially"),
    (RGBColor(255,107,107), "⚡  Operational Scalability",  "Automation & cloud scale revenue without proportional\ncost growth; AI handles millions of transactions simultaneously"),
]
for j, (clr, heading, body) in enumerate(pathways):
    tp = 1.35 + j * 1.08
    rect(sl, 0.25, tp, 0.08, 0.55, clr)
    tb(sl, heading, 0.45, tp, 8.5, 0.38, size=14, bold=True, color=clr)
    tb(sl, body,    0.45, tp + 0.38, 8.5, 0.55, size=12, bold=True, color=SILVER)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 6 — STRATEGIC FRAMEWORK
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
chrome(sl, "Strategic Framework for Technology-Led Market Growth")

stages = [
    (ELECTRIC,   "SENSE",    "Identify\nmarket gaps\n& tech trends"),
    (GREEN_NEON, "DEVELOP",  "Build / acquire\ntechnology\ncapabilities"),
    (AMBER,      "PILOT",    "Test in\ncontrolled\nmarket segments"),
    (VIOLET,     "SCALE",    "Accelerate\nacross geographies\n& channels"),
    (RGBColor(255,107,107), "OPTIMISE", "Measure,\niterate &\nreinvest"),
]
bw = 2.18
gap = 0.22
sx  = 0.35
ty  = 1.45
for i, (clr, stage, desc) in enumerate(stages):
    lft = sx + i * (bw + gap)
    rect(sl, lft, ty, bw, 1.0, clr)
    tb(sl, stage, lft, ty, bw, 1.0, size=17, bold=True,
       color=DEEP_DARK, align=PP_ALIGN.CENTER)
    rect(sl, lft, ty + 1.0, bw, 3.65, CARD_BG)
    tb(sl, desc, lft + 0.12, ty + 1.2, bw - 0.22, 3.2,
       size=13, bold=True, color=WHITE)
    if i < len(stages) - 1:
        tb(sl, "►", lft + bw + 0.03, ty + 0.25, 0.22, 0.5,
           size=18, bold=True, color=ELECTRIC)

# Supporting pillars
tb(sl, "ENABLING PILLARS:", 0.35, 5.45, 3.0, 0.4, size=12, bold=True, color=AMBER)
pillars = ["Data & Analytics", "Agile Culture", "Strategic Partnerships", "Governance & Risk", "Investment & Talent"]
for i, p in enumerate(pillars):
    lft = 0.35 + i * 2.5
    rect(sl, lft, 5.88, 2.35, 0.55, MID_BLUE)
    tb(sl, p, lft + 0.08, 5.9, 2.2, 0.45, size=12, bold=True,
       color=WHITE, align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 7 — SUCCESS STORIES
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
chrome(sl, "Real-World Success Stories — Technology Expanding Markets")

cases = [
    (ELECTRIC,   "AMAZON",   "AWS & Marketplace",
     "Cloud services enabled entry into B2B tech market — AWS now contributes 74% of operating profit. Marketplace expanded seller reach to 300M+ customers globally."),
    (GREEN_NEON, "GRAB",     "Super-App Strategy",
     "Ride-hailing tech platform evolved into financial services, food delivery & healthcare across 8 Southeast Asian markets — now serves 35M+ monthly users."),
    (AMBER,      "MPESA",    "Mobile Money Innovation",
     "Mobile payment technology unlocked financial services for 51M+ unbanked Africans, expanding Safaricom's addressable market by 400% and generating $1.2B annually."),
    (VIOLET,     "SHOPIFY",  "Commerce-as-a-Service",
     "Platform technology empowered 4.4M merchants in 175 countries — turning SMEs into global retailers. Revenue grew 10× in 5 years powered by API ecosystem."),
]
CASE_ICON_COLORS = [
    (0, 194, 255), (0, 230, 118), (255, 179, 0), (116, 58, 213)
]
for i, (clr, co, sub, story) in enumerate(cases):
    c = i % 2
    r = i // 2
    lft = 0.3 + c * 6.5
    tp  = 1.4 + r * 2.75
    rect(sl, lft, tp, 6.15, 2.5, CARD_BG)
    rect(sl, lft, tp, 6.15, 0.1, clr)
    ic = icon_png("★", CASE_ICON_COLORS[i], size=80)
    add_img(sl, ic, lft + 0.12, tp + 0.2, 0.65, 0.65)
    tb(sl, co,  lft + 0.9, tp + 0.15, 3.0, 0.42, size=18, bold=True, color=clr)
    tb(sl, sub, lft + 0.9, tp + 0.52, 5.0, 0.38, size=12, bold=True, color=SILVER)
    tb(sl, story, lft + 0.15, tp + 1.0, 5.85, 1.35, size=12, bold=True, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 8 — METRICS & ROI
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
chrome(sl, "Metrics, Investment & ROI — Measuring Tech-Driven Growth")

# Bar chart
chart_colors = [
    (0, 194, 255), (0, 230, 118), (255, 179, 0),
    (116, 58, 213), (255, 107, 107)
]
chart = bar_chart_png(
    values=[87, 73, 68, 61, 54],
    labels=["Revenue Growth", "Customer Acquisition", "Market Share Gain",
            "Operational Efficiency", "Product Innovation Speed"],
    colors=chart_colors, w=560, h=310
)
add_img(sl, chart, 0.3, 1.35, 7.0, 3.85)

# KPI cards
kpis = [
    (ELECTRIC,   "3.2×",   "Avg. ROI on\nDigital Investment"),
    (GREEN_NEON, "58%",    "Cost Reduction\nvia Automation"),
    (AMBER,      "2.7×",   "Revenue Growth\nvs. Non-Digital Peers"),
    (VIOLET,     "40%",    "Faster Time-to-Market\nwith Agile + DevOps"),
]
for i, (clr, val, label) in enumerate(kpis):
    tp = 1.38 + i * 1.48
    rect(sl, 7.65, tp, 5.35, 1.3, CARD_BG)
    rect(sl, 7.65, tp, 0.1, 1.3, clr)
    tb(sl, val, 7.85, tp + 0.1, 1.8, 0.85, size=32, bold=True, color=clr)
    tb(sl, label, 9.6, tp + 0.22, 3.3, 0.75, size=13, bold=True, color=WHITE)

tb(sl, "Source: McKinsey Digital 2025 | Gartner Tech ROI Report | Accenture Innovation Index",
   0.3, 6.85, 12.8, 0.3, size=10, bold=False, italic=True, color=SILVER)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 9 — RISKS & MITIGATION
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
chrome(sl, "Risks, Barriers & Mitigation Strategies")

risks_mits = [
    (RGBColor(255,107,107), "⚠  Cybersecurity Threats",
     "➜  Zero-trust architecture, continuous monitoring, cyber insurance"),
    (AMBER,                  "⚠  Talent & Skills Gap",
     "➜  Invest in reskilling, strategic hiring, university partnerships"),
    (VIOLET,                 "⚠  Regulatory & Compliance Risk",
     "➜  RegTech solutions, proactive regulator engagement, compliance-by-design"),
    (RGBColor(0,229,255),    "⚠  Technology Obsolescence",
     "➜  Modular architecture, API-first design, continuous tech refresh cycle"),
    (GREEN_NEON,             "⚠  Digital Divide & Access",
     "➜  Mobile-first design, offline capability, inclusive UX strategies"),
    (ELECTRIC,               "⚠  Change Management Resistance",
     "➜  Executive sponsorship, cultural transformation, quick-win roadmaps"),
]
for j, (clr, risk, mit) in enumerate(risks_mits):
    tp = 1.38 + j * 0.93
    rect(sl, 0.3, tp, 0.1, 0.72, clr)
    tb(sl, risk, 0.55, tp, 5.5, 0.4, size=14, bold=True, color=clr)
    tb(sl, mit,  0.55, tp + 0.4, 12.2, 0.42, size=13, bold=True, color=WHITE)

# ══════════════════════════════════════════════════════════════════════════════
# SLIDE 10 — CLOSING / KEY TAKEAWAYS
# ══════════════════════════════════════════════════════════════════════════════
sl = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(sl, DEEP_DARK)
rect(sl, 0, 0, 13.33, 0.13, ELECTRIC)
rect(sl, 0, 7.37, 13.33, 0.13, ELECTRIC)
rect(sl, 9.3, 0.13, 4.03, 7.24, NAVY)
rect(sl, 10.2, 0.13, 3.13, 7.24, MID_BLUE)

rocket2 = rocket_png(260)
add_img(sl, rocket2, 9.6, 1.0, 3.2, 5.5)

tb(sl, "Key Takeaways &\nCall to Action",
   0.55, 0.55, 8.5, 1.2, size=30, bold=True, color=ELECTRIC)
rect(sl, 0.55, 1.72, 4.8, 0.07, GREEN_NEON)

takeaways = [
    (ELECTRIC,   "Technology IS the growth engine — not just a support function."),
    (GREEN_NEON, "Early movers gain compounding advantages: data, scale, ecosystem lock-in."),
    (AMBER,      "Market expansion requires a deliberate tech-first strategy, not ad-hoc adoption."),
    (VIOLET,     "ROI is measurable: align tech investment to specific market expansion KPIs."),
    (RGBColor(255,107,107), "People + Culture: technology without talent and mindset fails to scale."),
]
for j, (clr, msg) in enumerate(takeaways):
    rect(sl, 0.5, 1.9 + j*0.95, 0.1, 0.72, clr)
    tb(sl, msg, 0.75, 1.88 + j*0.95, 8.3, 0.72, size=14, bold=True, color=WHITE)

rect(sl, 0.55, 6.7, 8.3, 0.07, AMBER)
tb(sl, '"Innovate deliberately. Scale intelligently. Lead globally."',
   0.55, 6.82, 8.3, 0.45, size=13, bold=True, italic=True,
   color=AMBER, align=PP_ALIGN.CENTER)

# ── SAVE ─────────────────────────────────────────────────────────────────────
out = r"C:\Users\WELCOME\Downloads\uigen\Tech_Innovation_Market_Expansion.pptx"
prs.save(out)
print("Saved:", out)
