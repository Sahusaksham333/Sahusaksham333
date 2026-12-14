"""Cyfonii Ultra-Clear Animated SVG Generator for Saksham Sahu's GitHub Profile.

Designed specifically for GitHub's native ~896px README column (viewBox width = 900)
so typography renders at full 1:1 legibility with high-contrast text and generous height.

Generates 6 GitHub-safe animated SVGs inside assets/:
  1. cyfonii-hero.svg
  2. cyfonii-architecture.svg
  3. cyfonii-projects.svg
  4. cyfonii-languages.svg
  5. cyfonii-roadmap.svg
  6. cyfonii-footer.svg
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# High-contrast Cyfonii Cosmic Glass Palette
BG = "#090B1A"
SURFACE = "#131736"
SURFACE_HI = "#1B214D"
BORDER = "#353D7A"
BORDER_GLOW = "#7C4DFF"
VIOLET = "#7C3AED"
VIOLET_LIGHT = "#D8B4FE"
CYAN = "#38BDF8"
EMERALD = "#34D399"
AMBER = "#FB923C"
TEXT_MAIN = "#FFFFFF"
TEXT_BODY = "#E2E8F0"
TEXT_SUB = "#B8C2E0"

FONT_DISPLAY = "'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
FONT_BODY = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace"


def esc(val: str) -> str:
    return html.escape(str(val), quote=True)


def render_hero() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 430" width="900" height="430" role="img" aria-labelledby="h-title h-desc">
  <title id="h-title">Saksham Sahu — Software, AI/ML &amp; Full-Stack Developer</title>
  <desc id="h-desc">Cyfonii cosmic glass GitHub profile hero banner for Saksham Sahu at MITS Gwalior.</desc>
  <defs>
    <linearGradient id="hBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#090B1A"/>
      <stop offset="55%" stop-color="#11163A"/>
      <stop offset="100%" stop-color="#090B1A"/>
    </linearGradient>
    <linearGradient id="hAccent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{VIOLET}"/>
      <stop offset="55%" stop-color="{VIOLET_LIGHT}"/>
      <stop offset="100%" stop-color="{CYAN}"/>
    </linearGradient>
    <radialGradient id="hOrb1" cx="14%" cy="18%" r="48%">
      <stop offset="0%" stop-color="{VIOLET}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{VIOLET}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="hOrb2" cx="84%" cy="46%" r="45%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="hDots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{VIOLET_LIGHT}" opacity="0.16"/>
    </pattern>
    <style>
      .pulse {{ animation: pAnim 2.2s ease-in-out infinite; }}
      .spin1 {{ transform-origin: 736px 168px; animation: spinA 20s linear infinite; }}
      .spin2 {{ transform-origin: 736px 168px; animation: spinB 15s linear infinite; }}
      @keyframes pAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes spinA {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes spinB {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
      @media (prefers-reduced-motion: reduce) {{ .pulse, .spin1, .spin2 {{ animation: none; }} }}
    </style>
  </defs>

  <rect x="1" y="1" width="898" height="428" rx="22" fill="url(#hBg)" stroke="{BORDER}" stroke-width="1.6"/>
  <rect x="1" y="1" width="898" height="428" rx="22" fill="url(#hDots)"/>
  <rect x="1" y="1" width="898" height="428" rx="22" fill="url(#hOrb1)"/>
  <rect x="1" y="1" width="898" height="428" rx="22" fill="url(#hOrb2)"/>
  <rect x="24" y="1" width="852" height="4" rx="2" fill="url(#hAccent)"/>

  <!-- Status Pill -->
  <g transform="translate(36, 34)">
    <rect x="0" y="0" width="440" height="34" rx="17" fill="{SURFACE}" stroke="{BORDER_GLOW}" stroke-width="1.2"/>
    <circle cx="20" cy="17" r="5.5" fill="{EMERALD}" class="pulse"/>
    <text x="36" y="21.5" fill="{TEXT_MAIN}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="0.6">OPEN TO SOFTWARE · AI/ML · APPLIED RESEARCH</text>
  </g>

  <!-- Main Heading & Bio -->
  <text x="36" y="124" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="46" font-weight="800" letter-spacing="-0.5">SAKSHAM SAHU</text>
  <text x="36" y="160" fill="{CYAN}" font-family="{FONT_BODY}" font-size="20" font-weight="700">Software, AI/ML &amp; Full-Stack Developer</text>
  <text x="36" y="194" fill="{TEXT_BODY}" font-family="{FONT_BODY}" font-size="15">B.Tech, Mathematics &amp; Computing · MITS Gwalior (2023 – Present)</text>
  <text x="36" y="220" fill="{TEXT_SUB}" font-family="{FONT_BODY}" font-size="14">Building Agentic AI workflows, RAG pipelines, multilingual NLP &amp; cloud systems.</text>
  <text x="36" y="244" fill="{VIOLET_LIGHT}" font-family="{FONT_MONO}" font-size="13" font-weight="600">Indore, Madhya Pradesh, India · sahusaksham333@gmail.com</text>

  <!-- Right Orbital Core Showcase -->
  <g>
    <rect x="614" y="34" width="250" height="248" rx="20" fill="{SURFACE}" stroke="{BORDER_GLOW}" stroke-width="1.4"/>
    <ellipse cx="739" cy="148" rx="88" ry="40" fill="none" stroke="{VIOLET}" stroke-width="2.2" opacity="0.75" class="spin1"/>
    <ellipse cx="739" cy="148" rx="88" ry="40" fill="none" stroke="{CYAN}" stroke-width="2" opacity="0.75" class="spin2"/>
    <polygon points="739,94 784,121 784,175 739,202 694,175 694,121" fill="{SURFACE_HI}" stroke="url(#hAccent)" stroke-width="2.4"/>
    <circle cx="739" cy="148" r="14" fill="url(#hAccent)" class="pulse"/>
    <rect x="634" y="226" width="210" height="38" rx="10" fill="#0B0F29" stroke="{BORDER}" stroke-width="1"/>
    <text x="739" y="250" text-anchor="middle" fill="{VIOLET_LIGHT}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700">AGENTS != CHATBOTS</text>
  </g>

  <!-- Bottom 3 High-Contrast KPI Cards -->
  <g transform="translate(36, 306)">
    <rect x="0" y="0" width="262" height="90" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
    <rect x="0" y="0" width="262" height="4" rx="2" fill="{CYAN}"/>
    <text x="18" y="38" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="24" font-weight="800">9,881+</text>
    <text x="18" y="61" fill="{TEXT_BODY}" font-family="{FONT_BODY}" font-size="13.5" font-weight="600">Indexed Questions</text>
    <text x="18" y="79" fill="{TEXT_SUB}" font-family="{FONT_MONO}" font-size="11.5">riseahead333.in · Neon PG</text>

    <rect x="283" y="0" width="262" height="90" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
    <rect x="283" y="0" width="262" height="4" rx="2" fill="{VIOLET_LIGHT}"/>
    <text x="301" y="38" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="24" font-weight="800">4-Language</text>
    <text x="301" y="61" fill="{TEXT_BODY}" font-family="{FONT_BODY}" font-size="13.5" font-weight="600">Online Compiler Engine</text>
    <text x="301" y="79" fill="{TEXT_SUB}" font-family="{FONT_MONO}" font-size="11.5">Python · JS · C++17 · Java</text>

    <rect x="566" y="0" width="262" height="90" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
    <rect x="566" y="0" width="262" height="4" rx="2" fill="{EMERALD}"/>
    <text x="584" y="38" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="21" font-weight="800">AI Intern</text>
    <text x="584" y="61" fill="{TEXT_BODY}" font-family="{FONT_BODY}" font-size="13.5" font-weight="600">Infosys Springboard</text>
    <text x="584" y="79" fill="{TEXT_SUB}" font-family="{FONT_MONO}" font-size="11.5">SupportPilot · Multi-Agent RAG</text>
  </g>
</svg>
"""


def render_languages() -> str:
    """900x490 Most Used Languages & Core Stack with crisp vector language symbols."""
    # 6 primary languages in a 3x2 grid with custom vector icons + proficiency visual bars
    langs = [
        ("Python", "AI, ML, FastAPI & RAG", "#3776AB", "#FFD43B", 95, "PY"),
        ("C++", "DSA, Algorithms & Compilers", "#00599C", "#659AD2", 86, "C++"),
        ("JavaScript", "Full-Stack & Web UI", "#F7DF1E", "#FDE047", 82, "JS"),
        ("SQL", "Neon PostgreSQL & FTS5", "#336791", "#60A5FA", 84, "SQL"),
        ("C", "Core CS & Systems", "#5C6BC0", "#A5B4FC", 78, "C"),
        ("R", "Statistical Computing", "#276DC3", "#93C5FD", 72, "R"),
    ]

    def icon_svg(code: str, primary: str, glow: str) -> str:
        if code == "PY":
            return f"""
      <rect x="0" y="0" width="46" height="46" rx="12" fill="{primary}" fill-opacity="0.22" stroke="{glow}" stroke-width="1.4"/>
      <path d="M 23 10 C 16 10 16 13.5 16 16 L 23 16 L 23 18 L 13.5 18 C 11 18 10 20 10 23 C 10 26 11 28 13.5 28 L 16 28 L 16 25 C 16 22.5 18 20.5 20.5 20.5 L 27 20.5 C 29 20.5 30 19 30 17 L 30 13.5 C 30 11 28 10 23 10 Z" fill="#38BDF8"/>
      <path d="M 23 36 C 30 36 30 32.5 30 30 L 23 30 L 23 28 L 32.5 28 C 35 28 36 26 36 23 C 36 20 35 18 32.5 18 L 30 18 L 30 21 C 30 23.5 28 25.5 25.5 25.5 L 19 25.5 C 17 25.5 16 27 16 29 L 16 32.5 C 16 35 18 36 23 36 Z" fill="#FACC15"/>
      <circle cx="19.5" cy="13.5" r="1.4" fill="#090B1A"/>
      <circle cx="26.5" cy="32.5" r="1.4" fill="#090B1A"/>"""
        if code == "C++":
            return f"""
      <rect x="0" y="0" width="46" height="46" rx="12" fill="{primary}" fill-opacity="0.25" stroke="{glow}" stroke-width="1.4"/>
      <polygon points="23,7 37,15 37,31 23,39 9,31 9,15" fill="#1D4ED8" stroke="{glow}" stroke-width="1.3"/>
      <text x="23" y="27.5" text-anchor="middle" fill="#FFFFFF" font-family="{FONT_MONO}" font-size="12.5" font-weight="800">C++</text>"""
        if code == "JS":
            return f"""
      <rect x="0" y="0" width="46" height="46" rx="12" fill="#F7DF1E" stroke="#FEF08A" stroke-width="1.4"/>
      <text x="25" y="34" text-anchor="middle" fill="#090B1A" font-family="{FONT_DISPLAY}" font-size="20" font-weight="800">JS</text>"""
        if code == "SQL":
            return f"""
      <rect x="0" y="0" width="46" height="46" rx="12" fill="{primary}" fill-opacity="0.25" stroke="{glow}" stroke-width="1.4"/>
      <ellipse cx="23" cy="14" rx="11" ry="4.2" fill="none" stroke="{glow}" stroke-width="2"/>
      <path d="M 12 14 L 12 31 C 12 33.4 17 35.2 23 35.2 C 29 35.2 34 33.4 34 31 L 34 14" fill="none" stroke="{glow}" stroke-width="2"/>
      <path d="M 12 22.5 C 12 24.9 17 26.7 23 26.7 C 29 26.7 34 24.9 34 22.5" fill="none" stroke="{glow}" stroke-width="1.6"/>"""
        if code == "C":
            return f"""
      <rect x="0" y="0" width="46" height="46" rx="12" fill="{primary}" fill-opacity="0.25" stroke="{glow}" stroke-width="1.4"/>
      <polygon points="23,7 37,15 37,31 23,39 9,31 9,15" fill="#3730A3" stroke="{glow}" stroke-width="1.3"/>
      <text x="23" y="29" text-anchor="middle" fill="#FFFFFF" font-family="{FONT_DISPLAY}" font-size="18" font-weight="800">C</text>"""
        return f"""
      <rect x="0" y="0" width="46" height="46" rx="12" fill="{primary}" fill-opacity="0.25" stroke="{glow}" stroke-width="1.4"/>
      <ellipse cx="21" cy="24" rx="13" ry="9" fill="none" stroke="{glow}" stroke-width="2"/>
      <text x="25" y="30" text-anchor="middle" fill="#FFFFFF" font-family="{FONT_DISPLAY}" font-size="18" font-weight="800">R</text>"""

    cw, ch, gx, gy, sx, sy = 264, 128, 22, 20, 32, 92
    cards = []
    for idx, (name, role, primary, glow, pct, code) in enumerate(langs):
        col, row = idx % 3, idx // 3
        x = sx + col * (cw + gx)
        y = sy + row * (ch + gy)
        bar_w = int((cw - 36) * (pct / 100.0))
        cards.append(f"""  <g transform="translate({x}, {y})">
    <rect x="0" y="0" width="{cw}" height="{ch}" rx="16" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
    <g transform="translate(18, 18)">{icon_svg(code, primary, glow)}
    </g>
    <text x="78" y="38" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="19" font-weight="700">{esc(name)}</text>
    <text x="78" y="59" fill="{TEXT_SUB}" font-family="{FONT_BODY}" font-size="12.5">{esc(role)}</text>
    <rect x="18" y="88" width="{cw - 36}" height="10" rx="5" fill="#0B0F29"/>
    <rect x="18" y="88" width="{bar_w}" height="10" rx="5" fill="{glow}"/>
    <text x="{cw - 18}" y="115" text-anchor="end" fill="{TEXT_BODY}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">Core Stack</text>
    <circle cx="24" cy="111" r="4" fill="{glow}"/>
    <text x="34" y="115" fill="{TEXT_SUB}" font-family="{FONT_MONO}" font-size="11.5">Active Production</text>
  </g>""")

    stack_tags = [
        ("FastAPI", CYAN), ("ChromaDB", VIOLET_LIGHT), ("Ollama", EMERALD),
        ("Hugging Face", AMBER), ("Scikit-learn", CYAN), ("Pandas & NumPy", VIOLET_LIGHT),
        ("Docker", CYAN), ("Kubernetes", VIOLET_LIGHT), ("GitHub Actions", EMERALD),
        ("Neon PostgreSQL", CYAN), ("SQLite FTS5", AMBER), ("Jira & Render", VIOLET_LIGHT),
    ]
    pill_svg = []
    px, py = 32, 398
    for label, col in stack_tags:
        pw = max(92, len(label) * 8.4 + 26)
        if px + pw > 868:
            px = 32
            py += 38
        pill_svg.append(
            f'  <rect x="{px}" y="{py}" width="{pw:.0f}" height="28" rx="8" fill="{SURFACE_HI}" stroke="{BORDER}" stroke-width="1.1"/>\n'
            f'  <circle cx="{px + 13}" cy="{py + 14}" r="3.5" fill="{col}"/>\n'
            f'  <text x="{px + 24}" y="{py + 18.5}" fill="{TEXT_MAIN}" font-family="{FONT_MONO}" font-size="12" font-weight="600">{esc(label)}</text>'
        )
        px += int(pw) + 10

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 492" width="900" height="492" role="img" aria-labelledby="l-title l-desc">
  <title id="l-title">Languages &amp; Engineering Stack</title>
  <desc id="l-desc">Visual grid of Saksham Sahu's programming languages with custom language symbols and AI/Backend/DevOps stack.</desc>

  <rect x="1" y="1" width="898" height="490" rx="22" fill="{BG}" stroke="{BORDER}" stroke-width="1.6"/>
  <text x="32" y="38" fill="{VIOLET_LIGHT}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="1.2">PROGRAMMING LANGUAGES &amp; CORE STACK</text>
  <text x="32" y="68" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="25" font-weight="800">Most Used Languages &amp; Frameworks</text>

{chr(10).join(cards)}

  <text x="32" y="384" fill="{CYAN}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1">AI, BACKEND &amp; DEVOPS ECOSYSTEM</text>
{chr(10).join(pill_svg)}
</svg>
"""


def render_architecture() -> str:
    """900x430 Two-row spacious SupportPilot Multi-Agent RAG Architecture."""
    row1 = [
        ("01", "Ingest & Classify", "FastAPI + Scikit-learn", "Ticket classification & priority triage", VIOLET_LIGHT),
        ("02", "RAG Retrieval", "ChromaDB + Ollama", "Knowledge-base semantic troubleshooting", CYAN),
        ("03", "Multi-Agent Core", "Diagnosis Router", "Root-cause diagnosis & drafting", VIOLET),
    ]
    row2 = [
        ("04", "Validation Guardrails", "Verification & Escalation", "Validates responses & escalates uncertain tickets", AMBER),
        ("05", "Action Dispatch", "Jira + Email Automation", "End-to-end ticket sync & customer notifications", EMERALD),
    ]

    nodes = []
    # Row 1: 3 wide cards (256px each)
    for i, (num, title, tech, desc, accent) in enumerate(row1):
        x = 32 + i * 290
        y = 94
        nodes.append(f"""  <g transform="translate({x}, {y})">
    <rect x="0" y="0" width="256" height="128" rx="16" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.4"/>
    <rect x="0" y="0" width="256" height="4" rx="2" fill="{accent}"/>
    <circle cx="20" cy="26" r="5" fill="{accent}" class="pulse"/>
    <text x="34" y="31" fill="{accent}" font-family="{FONT_MONO}" font-size="12" font-weight="700">STAGE {num}</text>
    <text x="18" y="58" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="17" font-weight="700">{esc(title)}</text>
    <rect x="18" y="69" width="220" height="25" rx="7" fill="{SURFACE_HI}" stroke="{BORDER}" stroke-width="1"/>
    <text x="28" y="86" fill="{CYAN}" font-family="{FONT_MONO}" font-size="12" font-weight="600">{esc(tech)}</text>
    <text x="18" y="114" fill="{TEXT_BODY}" font-family="{FONT_BODY}" font-size="12.2">{esc(desc)}</text>
  </g>""")

    # Row 2: 2 extra-wide cards (396px each)
    for i, (num, title, tech, desc, accent) in enumerate(row2):
        x = 32 + i * 440
        y = 256
        nodes.append(f"""  <g transform="translate({x}, {y})">
    <rect x="0" y="0" width="396" height="128" rx="16" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.4"/>
    <rect x="0" y="0" width="396" height="4" rx="2" fill="{accent}"/>
    <circle cx="20" cy="26" r="5" fill="{accent}" class="pulse"/>
    <text x="34" y="31" fill="{accent}" font-family="{FONT_MONO}" font-size="12" font-weight="700">STAGE {num}</text>
    <text x="18" y="58" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="17.5" font-weight="700">{esc(title)}</text>
    <rect x="18" y="69" width="360" height="25" rx="7" fill="{SURFACE_HI}" stroke="{BORDER}" stroke-width="1"/>
    <text x="28" y="86" fill="{VIOLET_LIGHT}" font-family="{FONT_MONO}" font-size="12" font-weight="600">{esc(tech)}</text>
    <text x="18" y="114" fill="{TEXT_BODY}" font-family="{FONT_BODY}" font-size="13">{esc(desc)}</text>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 416" width="900" height="416" role="img" aria-labelledby="a-title a-desc">
  <title id="a-title">SupportPilot Multi-Agent RAG Architecture</title>
  <desc id="a-desc">Spacious 5-stage animated multi-agent architecture for SupportPilot at Infosys Springboard.</desc>
  <defs>
    <style>
      .flow {{ stroke-dasharray: 8 6; animation: dashFlow 1.3s linear infinite; }}
      .pulse {{ animation: pAnim 2.2s ease-in-out infinite; }}
      @keyframes dashFlow {{ from {{ stroke-dashoffset: 28; }} to {{ stroke-dashoffset: 0; }} }}
      @keyframes pAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @media (prefers-reduced-motion: reduce) {{ .flow, .pulse {{ animation: none; }} }}
    </style>
  </defs>

  <rect x="1" y="1" width="898" height="414" rx="22" fill="{BG}" stroke="{BORDER}" stroke-width="1.6"/>
  <text x="32" y="38" fill="{VIOLET_LIGHT}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="1.2">LIVE SYSTEM BLUEPRINT · INFOSYS SPRINGBOARD (ONGOING)</text>
  <text x="32" y="68" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="25" font-weight="800">SupportPilot Multi-Agent RAG Pipeline</text>

  <!-- Animated Row 1 Connectors -->
  <line x1="288" y1="158" x2="316" y2="158" stroke="{VIOLET_LIGHT}" stroke-width="2.6" class="flow"/>
  <polygon points="315,152 323,158 315,164" fill="{VIOLET_LIGHT}"/>
  <line x1="578" y1="158" x2="606" y2="158" stroke="{CYAN}" stroke-width="2.6" class="flow"/>
  <polygon points="605,152 613,158 605,164" fill="{CYAN}"/>

  <!-- Animated Connector from Row 1 to Row 2 -->
  <path d="M 740 222 L 740 239 L 230 239 L 230 250" fill="none" stroke="{AMBER}" stroke-width="2.4" class="flow"/>
  <polygon points="224,248 230,256 236,248" fill="{AMBER}"/>

  <!-- Animated Row 2 Connector -->
  <line x1="428" y1="320" x2="466" y2="320" stroke="{EMERALD}" stroke-width="2.6" class="flow"/>
  <polygon points="464,314 472,320 464,326" fill="{EMERALD}"/>

{chr(10).join(nodes)}
</svg>
"""


def render_projects() -> str:
    """900x570 Spacious 2x2 Bento Grid of Projects with large readable text."""
    cards = [
        (
            "PRODUCTION · OPEN SOURCE", "riseahead333.in", "RiseAhead Platform", CYAN,
            [
                "4-language online compiler (Python 3, JS, C++17, Java)",
                "9,881+ chapter-indexed questions on Neon PostgreSQL",
                "FastAPI, Docker, Render, HTTPS/TLS & GitHub Actions CI",
                "Leaderboard scoring & Brevo email OTP verification",
            ],
            ["FastAPI", "Docker", "PostgreSQL", "CI/CD"],
        ),
        (
            "INFOSYS SPRINGBOARD · ONGOING", "Multi-Agent RAG", "SupportPilot Agent", VIOLET_LIGHT,
            [
                "Ticket classification & priority triage engine",
                "ChromaDB + Ollama RAG knowledge troubleshooting",
                "Multi-agent diagnosis, validation & escalation flows",
                "Automated Jira sync & customer email workflows",
            ],
            ["Python", "FastAPI", "ChromaDB", "Ollama"],
        ),
        (
            "NLP PROTOTYPE", "Localized AI", "Multilingual Disease Prediction", EMERALD,
            [
                "Multilingual NLP diagnostic prototype in Python",
                "Processes diverse regional & linguistic symptom inputs",
                "Designed for accessible early-stage triage guidance",
            ],
            ["Python", "NLP", "Multilingual"],
        ),
        (
            "LLMS & DATA ANALYTICS", "Hugging Face · Pandas", "AI Chatbot & Solar Analytics", AMBER,
            [
                "Real-time Hugging Face LLM interactive chatbot",
                "Evaluated prompt consistency across varied inputs",
                "Solar plant & weather pipeline for efficiency trends",
            ],
            ["Hugging Face", "LLMs", "Pandas"],
        ),
    ]

    cw, ch, gx, gy, sx, sy = 408, 218, 20, 20, 32, 92
    blocks = []
    for idx, (badge, sub, title, accent, bullets, tags) in enumerate(cards):
        col, row = idx % 2, idx // 2
        x = sx + col * (cw + gx)
        y = sy + row * (ch + gy)

        b_svg = []
        for bi, b in enumerate(bullets):
            by = 88 + bi * 22
            b_svg.append(
                f'    <circle cx="22" cy="{by - 4}" r="3" fill="{accent}"/>\n'
                f'    <text x="34" y="{by}" fill="{TEXT_BODY}" font-family="{FONT_BODY}" font-size="13">{esc(b)}</text>'
            )

        t_svg, tx = [], 18
        for tag in tags:
            pw = max(68, len(tag) * 8.2 + 20)
            t_svg.append(
                f'    <rect x="{tx}" y="178" width="{pw:.0f}" height="26" rx="7" fill="{SURFACE_HI}" stroke="{BORDER}" stroke-width="1"/>\n'
                f'    <text x="{tx + pw / 2:.1f}" y="195.5" text-anchor="middle" fill="{TEXT_MAIN}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">{esc(tag)}</text>'
            )
            tx += int(pw) + 8

        blocks.append(f"""  <g transform="translate({x}, {y})">
    <rect x="0" y="0" width="{cw}" height="{ch}" rx="16" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.4"/>
    <rect x="0" y="0" width="{cw}" height="4" rx="2" fill="{accent}"/>
    <text x="18" y="28" fill="{accent}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(badge)}</text>
    <text x="{cw - 18}" y="28" text-anchor="end" fill="{TEXT_SUB}" font-family="{FONT_MONO}" font-size="11">{esc(sub)}</text>
    <text x="18" y="58" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="19.5" font-weight="800">{esc(title)}</text>
{chr(10).join(b_svg)}
{chr(10).join(t_svg)}
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 572" width="900" height="572" role="img" aria-labelledby="p-title p-desc">
  <title id="p-title">Selected Engineering &amp; AI Projects</title>
  <desc id="p-desc">High-contrast Cyfonii Bento grid of RiseAhead, SupportPilot, Multilingual Disease Prediction, AI Chatbot, and Solar Analytics.</desc>

  <rect x="1" y="1" width="898" height="570" rx="22" fill="{BG}" stroke="{BORDER}" stroke-width="1.6"/>
  <text x="32" y="38" fill="{CYAN}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="1.2">SHIPPED PLATFORMS &amp; RESEARCH PROTOTYPES</text>
  <text x="32" y="68" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="25" font-weight="800">Selected Engineering Work</text>

{chr(10).join(blocks)}
</svg>
"""


def render_roadmap() -> str:
    """900x430 Experience, Leadership & Certifications (zero CGPA, zero school)."""
    cards = [
        (
            "ONGOING · AI, ML & AGENTIC AI", "Infosys Springboard", "AI Intern — SupportPilot", VIOLET_LIGHT,
            [
                "Building AI customer support platform in Python & FastAPI",
                "Multi-agent RAG (ChromaDB + Ollama), Jira & email ops",
            ],
        ),
        (
            "NOV 2025 – JAN 2026", "SmaranAI.in", "Junior Agentic AI Developer", CYAN,
            [
                "Developed applied Agentic AI workflows & LLM pipelines",
                "Collaborated on context-aware reasoning systems",
            ],
        ),
        (
            "2023 – PRESENT · MITS GWALIOR", "Education & Campus Leadership", "B.Tech Mathematics & Computing", EMERALD,
            [
                "Startup Cell, MITS — Executive (2024 – Present)",
                "Soft Civil Club, MITS — Technical Lead (2024 – Present)",
            ],
        ),
        (
            "VERIFIED CREDENTIALS", "Technical Certifications", "AI, LLMs & GPU Computing", AMBER,
            [
                "5-Day Generative AI Intensive · Applied Accelerated AI",
                "Intro to Large Language Models · GPU Architectures",
            ],
        ),
    ]

    cw, ch, gx, gy, sx, sy = 408, 148, 20, 20, 32, 92
    blocks = []
    for idx, (date, title, sub, accent, lines) in enumerate(cards):
        col, row = idx % 2, idx // 2
        x = sx + col * (cw + gx)
        y = sy + row * (ch + gy)
        l_svg = []
        for li, line in enumerate(lines):
            ly = 104 + li * 22
            l_svg.append(
                f'    <circle cx="22" cy="{ly - 4}" r="3" fill="{accent}"/>\n'
                f'    <text x="34" y="{ly}" fill="{TEXT_BODY}" font-family="{FONT_BODY}" font-size="13">{esc(line)}</text>'
            )
        blocks.append(f"""  <g transform="translate({x}, {y})">
    <rect x="0" y="0" width="{cw}" height="{ch}" rx="16" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.4"/>
    <rect x="0" y="0" width="{cw}" height="4" rx="2" fill="{accent}"/>
    <text x="18" y="28" fill="{accent}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">{esc(date)}</text>
    <text x="18" y="56" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="19" font-weight="800">{esc(title)}</text>
    <text x="18" y="78" fill="{VIOLET_LIGHT}" font-family="{FONT_BODY}" font-size="13.5" font-weight="600">{esc(sub)}</text>
{chr(10).join(l_svg)}
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 434" width="900" height="434" role="img" aria-labelledby="r-title r-desc">
  <title id="r-title">Experience, Leadership &amp; Certifications</title>
  <desc id="r-desc">Cyfonii high-contrast roadmap of Infosys Springboard, SmaranAI.in, MITS Gwalior leadership, and certifications.</desc>

  <rect x="1" y="1" width="898" height="432" rx="22" fill="{BG}" stroke="{BORDER}" stroke-width="1.6"/>
  <text x="32" y="38" fill="{VIOLET_LIGHT}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="1.2">EXPERIENCE · LEADERSHIP · CREDENTIALS</text>
  <text x="32" y="68" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="25" font-weight="800">Engineering Journey</text>

{chr(10).join(blocks)}
</svg>
"""


def render_footer() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 132" width="900" height="132" role="img" aria-labelledby="f-title f-desc">
  <title id="f-title">Build, Experiment, Evaluate, Contribute, Repeat</title>
  <desc id="f-desc">Cyfonii animated neon signal wave footer.</desc>
  <defs>
    <linearGradient id="fWave" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{VIOLET}" stop-opacity="0.35"/>
      <stop offset="35%" stop-color="{VIOLET_LIGHT}" stop-opacity="0.95"/>
      <stop offset="70%" stop-color="{CYAN}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{VIOLET}" stop-opacity="0.35"/>
    </linearGradient>
    <style>
      .wave {{ stroke-dasharray: 14 8; animation: wSlide 10s linear infinite; }}
      @keyframes wSlide {{ from {{ stroke-dashoffset: 220; }} to {{ stroke-dashoffset: 0; }} }}
      @media (prefers-reduced-motion: reduce) {{ .wave {{ animation: none; }} }}
    </style>
  </defs>

  <rect x="1" y="1" width="898" height="130" rx="18" fill="{BG}" stroke="{BORDER}" stroke-width="1.6"/>
  <text x="450" y="42" text-anchor="middle" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="15.5" font-weight="800" letter-spacing="1.8">BUILD  →  EXPERIMENT  →  EVALUATE  →  CONTRIBUTE  →  REPEAT</text>
  <text x="450" y="68" text-anchor="middle" fill="{TEXT_BODY}" font-family="{FONT_BODY}" font-size="13.5">Indore, Madhya Pradesh, India · sahusaksham333@gmail.com · riseahead333.in</text>
  <path d="M 32 102 Q 160 84 288 102 T 544 102 T 800 102 L 868 102" fill="none" stroke="url(#fWave)" stroke-width="2.8" class="wave"/>
  <path d="M 32 110 Q 160 94 288 110 T 544 110 T 800 110 L 868 110" fill="none" stroke="{BORDER}" stroke-width="1.2" opacity="0.7"/>
</svg>
"""


def generate_all(root: Path = ROOT) -> list[Path]:
    assets_dir = root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        "cyfonii-hero.svg": render_hero(),
        "cyfonii-languages.svg": render_languages(),
        "cyfonii-architecture.svg": render_architecture(),
        "cyfonii-projects.svg": render_projects(),
        "cyfonii-roadmap.svg": render_roadmap(),
        "cyfonii-footer.svg": render_footer(),
    }
    written = []
    for name, content in outputs.items():
        p = assets_dir / name
        p.write_text(content, encoding="utf-8")
        written.append(p)
    return written


if __name__ == "__main__":
    for p in generate_all():
        print(f"Generated {p.relative_to(ROOT)} ({p.stat().st_size} bytes)")
