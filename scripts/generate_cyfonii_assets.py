"""Cyfonii Editorial Glass v3 — Senior Graphics Designer SVG Suite for GitHub Profile.

Designed at GitHub's native 900px README width with:
  - Deep obsidian-void canvas (#050714) + multi-stop aurora mesh gradients
  - Specular 1px glass-edge borders (top-left bright highlight fading to dark)
  - Asymmetric Apple/Linear/Vercel Bento layouts (breaking monotonous 2x2 grids)
  - Crisp 14px-54px high-contrast typography (#FFFFFF / #E2E8F0)
  - Zero CGPA and zero school entries
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Editorial Obsidian-Aurora Palette
VOID = "#050714"
CARD = "#0C1026"
CARD_HI = "#141A3B"
HAIRLINE = "#232B54"
VIOLET = "#7C3AED"
VIOLET_SOFT = "#C4B5FD"
MAGENTA = "#E879F9"
CYAN = "#38BDF8"
EMERALD = "#34D399"
AMBER = "#FBBF24"
WHITE = "#FFFFFF"
BODY = "#E2E8F0"
MUTED = "#A5B4D4"

FONT_DISPLAY = "'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
FONT_BODY = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace"


def esc(val: str) -> str:
    return html.escape(str(val), quote=True)


def render_hero() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 456" width="900" height="456" role="img" aria-labelledby="v3-hero-t v3-hero-d">
  <title id="v3-hero-t">Saksham Sahu — Software, AI/ML &amp; Full-Stack Developer</title>
  <desc id="v3-hero-d">Editorial aurora glass GitHub profile hero banner for Saksham Sahu, B.Tech Mathematics and Computing at MITS Gwalior.</desc>
  <defs>
    <linearGradient id="bgVoid" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050714"/>
      <stop offset="50%" stop-color="#0A0E29"/>
      <stop offset="100%" stop-color="#050714"/>
    </linearGradient>
    <radialGradient id="auroraA" cx="12%" cy="14%" r="55%">
      <stop offset="0%" stop-color="#7C3AED" stop-opacity="0.48"/>
      <stop offset="55%" stop-color="#4F46E5" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#050714" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="auroraB" cx="84%" cy="38%" r="48%">
      <stop offset="0%" stop-color="#0EA5E9" stop-opacity="0.34"/>
      <stop offset="50%" stop-color="#7C3AED" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#050714" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="auroraC" cx="55%" cy="98%" r="45%">
      <stop offset="0%" stop-color="#E879F9" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#050714" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="glassEdge" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#E9D5FF" stop-opacity="0.48"/>
      <stop offset="40%" stop-color="#6366F1" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.35"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="68%" stop-color="#E9D5FF"/>
      <stop offset="100%" stop-color="#7DD3FC"/>
    </linearGradient>
    <linearGradient id="prismFaceA" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#8B5CF6" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#1E1B4B" stop-opacity="0.85"/>
    </linearGradient>
    <linearGradient id="prismFaceB" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#0F172A" stop-opacity="0.9"/>
    </linearGradient>
    <linearGradient id="prismTop" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#DDD6FE" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#7DD3FC" stop-opacity="0.65"/>
    </linearGradient>
    <pattern id="fineGrid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="#C4B5FD" stroke-opacity="0.06" stroke-width="1"/>
    </pattern>
    <style>
      .pulse {{ animation: pGlow 2.4s ease-in-out infinite; }}
      .orbit1 {{ transform-origin: 734px 170px; animation: rotA 22s linear infinite; }}
      .orbit2 {{ transform-origin: 734px 170px; animation: rotB 16s linear infinite; }}
      .float {{ animation: flt 5s ease-in-out infinite; }}
      @keyframes pGlow {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.38; }} }}
      @keyframes rotA {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes rotB {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
      @keyframes flt {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-5px); }} }}
      @media (prefers-reduced-motion: reduce) {{ .pulse, .orbit1, .orbit2, .float {{ animation: none; }} }}
    </style>
  </defs>

  <!-- Canvas & Aurora Mesh -->
  <rect x="1" y="1" width="898" height="454" rx="26" fill="url(#bgVoid)" stroke="url(#glassEdge)" stroke-width="1.5"/>
  <rect x="1" y="1" width="898" height="454" rx="26" fill="url(#fineGrid)"/>
  <rect x="1" y="1" width="898" height="454" rx="26" fill="url(#auroraA)"/>
  <rect x="1" y="1" width="898" height="454" rx="26" fill="url(#auroraB)"/>
  <rect x="1" y="1" width="898" height="454" rx="26" fill="url(#auroraC)"/>

  <!-- Availability Eyebrow -->
  <g transform="translate(42, 38)">
    <rect x="0" y="0" width="430" height="32" rx="16" fill="#0F1433" fill-opacity="0.88" stroke="#7C3AED" stroke-opacity="0.65" stroke-width="1.1"/>
    <circle cx="18" cy="16" r="5" fill="{EMERALD}" class="pulse"/>
    <text x="34" y="20.5" fill="#F1F5F9" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="0.7">AVAILABLE · SOFTWARE · AI/ML · APPLIED RESEARCH</text>
  </g>

  <!-- Oversized Editorial Typography -->
  <text x="42" y="134" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="54" font-weight="900" letter-spacing="-1.2">SAKSHAM SAHU</text>
  <text x="42" y="174" fill="{CYAN}" font-family="{FONT_BODY}" font-size="21" font-weight="700">Software, AI/ML &amp; Full-Stack Developer</text>
  <text x="42" y="210" fill="{BODY}" font-family="{FONT_BODY}" font-size="15.5">Engineering autonomous multi-agent RAG workflows, multilingual NLP,</text>
  <text x="42" y="234" fill="{BODY}" font-family="{FONT_BODY}" font-size="15.5">and cloud-deployed backend infrastructure.</text>
  <text x="42" y="268" fill="{VIOLET_SOFT}" font-family="{FONT_MONO}" font-size="13" font-weight="600">B.Tech Mathematics &amp; Computing · MITS Gwalior · Indore, India</text>

  <!-- Right 3D Isometric Glass Neural Prism -->
  <g class="float">
    <ellipse cx="734" cy="170" rx="108" ry="44" fill="none" stroke="{VIOLET}" stroke-width="1.8" stroke-opacity="0.65" class="orbit1"/>
    <ellipse cx="734" cy="170" rx="108" ry="44" fill="none" stroke="{CYAN}" stroke-width="1.6" stroke-opacity="0.65" class="orbit2"/>
    <!-- Isometric Cube Facets -->
    <polygon points="734,88 802,126 734,164 666,126" fill="url(#prismTop)" stroke="#F5F3FF" stroke-opacity="0.6" stroke-width="1.2"/>
    <polygon points="666,126 734,164 734,244 666,206" fill="url(#prismFaceA)" stroke="#C4B5FD" stroke-opacity="0.45" stroke-width="1.2"/>
    <polygon points="802,126 734,164 734,244 802,206" fill="url(#prismFaceB)" stroke="#7DD3FC" stroke-opacity="0.45" stroke-width="1.2"/>
    <!-- Inner Glowing Core -->
    <polygon points="734,132 764,149 734,166 704,149" fill="#FFFFFF" fill-opacity="0.75"/>
    <circle cx="734" cy="166" r="11" fill="{CYAN}" class="pulse"/>
    <!-- Floating Nodes -->
    <circle cx="640" cy="116" r="4.5" fill="{VIOLET_SOFT}" class="pulse"/>
    <circle cx="826" cy="214" r="4.5" fill="{CYAN}" class="pulse"/>
    <circle cx="816" cy="108" r="3.5" fill="{EMERALD}"/>
  </g>

  <!-- Subtle Floating Tag under Prism -->
  <g transform="translate(626, 266)">
    <rect x="0" y="0" width="216" height="32" rx="16" fill="#0D1230" fill-opacity="0.9" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <text x="108" y="20.5" text-anchor="middle" fill="{VIOLET_SOFT}" font-family="{FONT_MONO}" font-size="12" font-weight="700">AGENTS != CHATBOTS</text>
  </g>

  <!-- Bottom Editorial Metric Dock (Hairline Dividers, Zero Box Fatigue) -->
  <g transform="translate(42, 330)">
    <rect x="0" y="0" width="816" height="92" rx="18" fill="#0B0F28" fill-opacity="0.82" stroke="url(#glassEdge)" stroke-width="1.1"/>
    <line x1="272" y1="18" x2="272" y2="74" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <line x1="544" y1="18" x2="544" y2="74" stroke="{HAIRLINE}" stroke-width="1.2"/>

    <text x="26" y="38" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="25" font-weight="800">9,881+</text>
    <text x="26" y="60" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5" font-weight="600">Indexed Questions</text>
    <text x="26" y="78" fill="{CYAN}" font-family="{FONT_MONO}" font-size="11.5">riseahead333.in · Neon PG</text>

    <text x="298" y="38" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="25" font-weight="800">4-Lang</text>
    <text x="298" y="60" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5" font-weight="600">Online Compiler Engine</text>
    <text x="298" y="78" fill="{VIOLET_SOFT}" font-family="{FONT_MONO}" font-size="11.5">Python 3 · JS · C++17 · Java</text>

    <text x="570" y="38" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="22" font-weight="800">AI Intern</text>
    <text x="570" y="60" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5" font-weight="600">Infosys Springboard</text>
    <text x="570" y="78" fill="{EMERALD}" font-family="{FONT_MONO}" font-size="11.5">SupportPilot · Multi-Agent RAG</text>
  </g>
</svg>
"""


def render_languages() -> str:
    """900x504 Sculpted Glass Language Symbols + 3-Lane Ecosystem Dock."""
    langs = [
        ("Python", "AI, FastAPI & RAG", "#38BDF8", "#FACC15", "PY"),
        ("C++", "DSA & Compilers", "#60A5FA", "#2563EB", "C++"),
        ("JavaScript", "Web UI & Tooling", "#FACC15", "#F59E0B", "JS"),
        ("SQL", "Neon PG & FTS5", "#38BDF8", "#818CF8", "SQL"),
        ("C", "Systems & Core CS", "#A5B4FC", "#6366F1", "C"),
        ("R", "Data & Statistics", "#93C5FD", "#3B82F6", "R"),
    ]

    def emblem(code: str, c1: str, c2: str) -> str:
        if code == "PY":
            return f"""
      <rect x="0" y="0" width="52" height="52" rx="14" fill="#0F172A" stroke="{c1}" stroke-opacity="0.55" stroke-width="1.3"/>
      <path d="M 26 11 C 18.5 11 18.5 14.8 18.5 17.5 L 26 17.5 L 26 19.5 L 15.5 19.5 C 12.5 19.5 11 22 11 25.5 C 11 29 12.5 31.5 15.5 31.5 L 18.5 31.5 L 18.5 28 C 18.5 25 21 22.8 24 22.8 L 31 22.8 C 33 22.8 34.5 21.2 34.5 19 L 34.5 14.8 C 34.5 12 32 11 26 11 Z" fill="#38BDF8"/>
      <path d="M 26 41 C 33.5 41 33.5 37.2 33.5 34.5 L 26 34.5 L 26 32.5 L 36.5 32.5 C 39.5 32.5 41 30 41 26.5 C 41 23 39.5 20.5 36.5 20.5 L 33.5 20.5 L 33.5 24 C 33.5 27 31 29.2 28 29.2 L 21 29.2 C 19 29.2 17.5 30.8 17.5 33 L 17.5 37.2 C 17.5 40 20 41 26 41 Z" fill="#FACC15"/>
      <circle cx="22" cy="14.8" r="1.6" fill="#050714"/>
      <circle cx="30" cy="37.2" r="1.6" fill="#050714"/>"""
        if code == "C++":
            return f"""
      <rect x="0" y="0" width="52" height="52" rx="14" fill="#0F172A" stroke="{c1}" stroke-opacity="0.55" stroke-width="1.3"/>
      <polygon points="26,8 42,17 42,35 26,44 10,35 10,17" fill="#1D4ED8" stroke="#93C5FD" stroke-width="1.3"/>
      <text x="26" y="31" text-anchor="middle" fill="#FFFFFF" font-family="{FONT_MONO}" font-size="13.5" font-weight="800">C++</text>"""
        if code == "JS":
            return f"""
      <rect x="0" y="0" width="52" height="52" rx="14" fill="#FACC15" stroke="#FEF08A" stroke-width="1.3"/>
      <text x="29" y="38" text-anchor="middle" fill="#050714" font-family="{FONT_DISPLAY}" font-size="22" font-weight="900">JS</text>"""
        if code == "SQL":
            return f"""
      <rect x="0" y="0" width="52" height="52" rx="14" fill="#0F172A" stroke="{c1}" stroke-opacity="0.55" stroke-width="1.3"/>
      <ellipse cx="26" cy="15.5" rx="12.5" ry="4.8" fill="none" stroke="#38BDF8" stroke-width="2.1"/>
      <path d="M 13.5 15.5 L 13.5 35 C 13.5 37.8 19.1 40 26 40 C 32.9 40 38.5 37.8 38.5 35 L 38.5 15.5" fill="none" stroke="#38BDF8" stroke-width="2.1"/>
      <path d="M 13.5 25.2 C 13.5 28 19.1 30.2 26 30.2 C 32.9 30.2 38.5 28 38.5 25.2" fill="none" stroke="#818CF8" stroke-width="1.8"/>"""
        if code == "C":
            return f"""
      <rect x="0" y="0" width="52" height="52" rx="14" fill="#0F172A" stroke="{c1}" stroke-opacity="0.55" stroke-width="1.3"/>
      <polygon points="26,8 42,17 42,35 26,44 10,35 10,17" fill="#4338CA" stroke="#C7D2FE" stroke-width="1.3"/>
      <text x="26" y="32.5" text-anchor="middle" fill="#FFFFFF" font-family="{FONT_DISPLAY}" font-size="20" font-weight="900">C</text>"""
        return f"""
      <rect x="0" y="0" width="52" height="52" rx="14" fill="#0F172A" stroke="{c1}" stroke-opacity="0.55" stroke-width="1.3"/>
      <ellipse cx="23" cy="26" rx="14.5" ry="10" fill="none" stroke="#93C5FD" stroke-width="2.2"/>
      <text x="28" y="33" text-anchor="middle" fill="#FFFFFF" font-family="{FONT_DISPLAY}" font-size="20" font-weight="900">R</text>"""

    cw, ch, gx, gy, sx, sy = 262, 92, 18, 16, 39, 98
    tiles = []
    for idx, (name, role, c1, c2, code) in enumerate(langs):
        col, row = idx % 3, idx // 3
        x = sx + col * (cw + gx)
        y = sy + row * (ch + gy)
        tiles.append(f"""  <g transform="translate({x}, {y})">
    <rect x="0" y="0" width="{cw}" height="{ch}" rx="18" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <rect x="18" y="0" width="90" height="2.5" rx="1.25" fill="{c1}"/>
    <g transform="translate(18, 20)">{emblem(code, c1, c2)}
    </g>
    <text x="84" y="42" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="20" font-weight="800">{esc(name)}</text>
    <text x="84" y="65" fill="{MUTED}" font-family="{FONT_BODY}" font-size="13.5">{esc(role)}</text>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 492" width="900" height="492" role="img" aria-labelledby="v3-lang-t v3-lang-d">
  <title id="v3-lang-t">Most Used Languages &amp; Engineering Ecosystem</title>
  <desc id="v3-lang-d">Sculpted dark glass showcase of Python, C++, JavaScript, SQL, C, R with vector language symbols and AI, Backend, and DevOps stack lanes.</desc>
  <defs>
    <linearGradient id="lEdge" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#DDD6FE" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.28"/>
    </linearGradient>
    <radialGradient id="lGlow" cx="85%" cy="15%" r="50%">
      <stop offset="0%" stop-color="#7C3AED" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#050714" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect x="1" y="1" width="898" height="490" rx="26" fill="{VOID}" stroke="url(#lEdge)" stroke-width="1.4"/>
  <rect x="1" y="1" width="898" height="490" rx="26" fill="url(#lGlow)"/>

  <text x="39" y="42" fill="{VIOLET_SOFT}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.4">LANGUAGE MASTERY &amp; TECH STACK</text>
  <text x="39" y="74" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="27" font-weight="800">Most Used Languages &amp; Core Tools</text>

{chr(10).join(tiles)}

  <!-- 3-Lane Ecosystem Dock -->
  <g transform="translate(39, 326)">
    <rect x="0" y="0" width="822" height="132" rx="18" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <line x1="274" y1="20" x2="274" y2="112" stroke="{HAIRLINE}" stroke-width="1.1"/>
    <line x1="548" y1="20" x2="548" y2="112" stroke="{HAIRLINE}" stroke-width="1.1"/>

    <!-- Lane 1 -->
    <circle cx="26" cy="30" r="4.5" fill="{VIOLET_SOFT}"/>
    <text x="38" y="34.5" fill="{VIOLET_SOFT}" font-family="{FONT_MONO}" font-size="12" font-weight="700">AI, AGENTS &amp; CORE CS</text>
    <text x="22" y="64" fill="{WHITE}" font-family="{FONT_BODY}" font-size="13.5" font-weight="600">Agentic AI · RAG · LLMs · NLP</text>
    <text x="22" y="88" fill="{BODY}" font-family="{FONT_BODY}" font-size="13">ChromaDB · Ollama · Hugging Face</text>
    <text x="22" y="110" fill="{MUTED}" font-family="{FONT_BODY}" font-size="12.5">ML · DL · DSA · DBMS · GPU Basics</text>

    <!-- Lane 2 -->
    <circle cx="300" cy="30" r="4.5" fill="{CYAN}"/>
    <text x="312" y="34.5" fill="{CYAN}" font-family="{FONT_MONO}" font-size="12" font-weight="700">BACKEND &amp; DATA</text>
    <text x="296" y="64" fill="{WHITE}" font-family="{FONT_BODY}" font-size="13.5" font-weight="600">FastAPI · REST APIs</text>
    <text x="296" y="88" fill="{BODY}" font-family="{FONT_BODY}" font-size="13">PostgreSQL (Neon) · SQLite FTS5</text>
    <text x="296" y="110" fill="{MUTED}" font-family="{FONT_BODY}" font-size="12.5">Scikit-learn · Pandas · NumPy</text>

    <!-- Lane 3 -->
    <circle cx="574" cy="30" r="4.5" fill="{EMERALD}"/>
    <text x="586" y="34.5" fill="{EMERALD}" font-family="{FONT_MONO}" font-size="12" font-weight="700">CLOUD &amp; DEVOPS</text>
    <text x="570" y="64" fill="{WHITE}" font-family="{FONT_BODY}" font-size="13.5" font-weight="600">Docker · Kubernetes (Basic)</text>
    <text x="570" y="88" fill="{BODY}" font-family="{FONT_BODY}" font-size="13">GitHub Actions CI · Render · Git</text>
    <text x="570" y="110" fill="{MUTED}" font-family="{FONT_BODY}" font-size="12.5">Jira · DNS · HTTPS/TLS</text>
  </g>
</svg>
"""


def render_architecture() -> str:
    """900x436 Linear/Stripe-inspired glowing schematic for SupportPilot."""
    row1 = [
        ("01", "Ingest & Classify", "FastAPI + Scikit-learn", "Priority prediction & auto-triage", VIOLET_SOFT),
        ("02", "RAG Retrieval", "ChromaDB + Ollama", "Semantic knowledge lookup", CYAN),
        ("03", "Multi-Agent Core", "Diagnosis Router", "Root-cause reasoning & draft", MAGENTA),
    ]
    row2 = [
        ("04", "Validation Guardrails", "Verification & Escalation", "Checks grounding & escalates edge cases", AMBER),
        ("05", "Action Dispatch", "Jira + Automated Email", "End-to-end ticket lifecycle sync", EMERALD),
    ]

    nodes = []
    for i, (num, title, tech, desc, col) in enumerate(row1):
        x = 39 + i * 282
        nodes.append(f"""  <g transform="translate({x}, 102)">
    <rect x="0" y="0" width="258" height="128" rx="18" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <rect x="20" y="0" width="76" height="3" rx="1.5" fill="{col}"/>
    <circle cx="22" cy="26" r="4.5" fill="{col}" class="pulse"/>
    <text x="36" y="30.5" fill="{col}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">STEP {num}</text>
    <text x="18" y="58" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="17.5" font-weight="800">{esc(title)}</text>
    <text x="18" y="82" fill="{CYAN}" font-family="{FONT_MONO}" font-size="12" font-weight="600">{esc(tech)}</text>
    <text x="18" y="108" fill="{BODY}" font-family="{FONT_BODY}" font-size="13">{esc(desc)}</text>
  </g>""")

    for i, (num, title, tech, desc, col) in enumerate(row2):
        x = 39 + i * 428
        nodes.append(f"""  <g transform="translate({x}, 270)">
    <rect x="0" y="0" width="394" height="126" rx="18" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <rect x="20" y="0" width="96" height="3" rx="1.5" fill="{col}"/>
    <circle cx="22" cy="26" r="4.5" fill="{col}" class="pulse"/>
    <text x="36" y="30.5" fill="{col}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">STEP {num}</text>
    <text x="18" y="58" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="18" font-weight="800">{esc(title)}</text>
    <text x="18" y="82" fill="{VIOLET_SOFT}" font-family="{FONT_MONO}" font-size="12.5" font-weight="600">{esc(tech)}</text>
    <text x="18" y="108" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">{esc(desc)}</text>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 432" width="900" height="432" role="img" aria-labelledby="v3-arch-t v3-arch-d">
  <title id="v3-arch-t">SupportPilot Multi-Agent RAG Architecture</title>
  <desc id="v3-arch-d">Glowing animated 5-stage system blueprint for SupportPilot at Infosys Springboard.</desc>
  <defs>
    <linearGradient id="aEdge" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#DDD6FE" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.28"/>
    </linearGradient>
    <radialGradient id="aGlow" cx="15%" cy="85%" r="55%">
      <stop offset="0%" stop-color="#0EA5E9" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#050714" stop-opacity="0"/>
    </radialGradient>
    <style>
      .flow {{ stroke-dasharray: 7 6; animation: dFlow 1.2s linear infinite; }}
      .pulse {{ animation: pA 2.2s ease-in-out infinite; }}
      @keyframes dFlow {{ from {{ stroke-dashoffset: 26; }} to {{ stroke-dashoffset: 0; }} }}
      @keyframes pA {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @media (prefers-reduced-motion: reduce) {{ .flow, .pulse {{ animation: none; }} }}
    </style>
  </defs>

  <rect x="1" y="1" width="898" height="430" rx="26" fill="{VOID}" stroke="url(#aEdge)" stroke-width="1.4"/>
  <rect x="1" y="1" width="898" height="430" rx="26" fill="url(#aGlow)"/>

  <text x="39" y="42" fill="{CYAN}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.4">SYSTEM ARCHITECTURE · INFOSYS SPRINGBOARD (ONGOING)</text>
  <text x="39" y="74" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="27" font-weight="800">SupportPilot Multi-Agent RAG Pipeline</text>

  <!-- Animated Flow Connectors -->
  <line x1="297" y1="166" x2="314" y2="166" stroke="{VIOLET_SOFT}" stroke-width="2.4" class="flow"/>
  <polygon points="313,161 321,166 313,171" fill="{VIOLET_SOFT}"/>
  <line x1="579" y1="166" x2="596" y2="166" stroke="{CYAN}" stroke-width="2.4" class="flow"/>
  <polygon points="595,161 603,166 595,171" fill="{CYAN}"/>

  <path d="M 732 230 L 732 249 L 236 249 L 236 263" fill="none" stroke="{AMBER}" stroke-width="2.2" class="flow"/>
  <polygon points="231,261 236,269 241,261" fill="{AMBER}"/>

  <line x1="433" y1="333" x2="460" y2="333" stroke="{EMERALD}" stroke-width="2.4" class="flow"/>
  <polygon points="459,328 467,333 459,338" fill="{EMERALD}"/>

{chr(10).join(nodes)}
</svg>
"""


def render_projects() -> str:
    """900x670 Asymmetric Editorial Bento Showcase — 1 Hero Spotlight + 4 Dedicated Cards."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 668" width="900" height="668" role="img" aria-labelledby="v3-proj-t v3-proj-d">
  <title id="v3-proj-t">Featured Engineering Projects — Asymmetric Bento Showcase</title>
  <desc id="v3-proj-d">Editorial Bento grid featuring RiseAhead Platform spotlight, SupportPilot, Multilingual Disease Prediction, AI Chatbot, and Solar Analytics.</desc>
  <defs>
    <linearGradient id="pEdge" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#DDD6FE" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.28"/>
    </linearGradient>
    <linearGradient id="spotBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#141A42"/>
      <stop offset="100%" stop-color="#0B112B"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="898" height="666" rx="26" fill="{VOID}" stroke="url(#pEdge)" stroke-width="1.4"/>
  <text x="39" y="42" fill="{VIOLET_SOFT}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.4">FEATURED WORK · PRODUCTION &amp; APPLIED AI</text>
  <text x="39" y="74" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="27" font-weight="800">Selected Engineering Projects</text>

  <!-- ROW 1: FULL-WIDTH HERO SPOTLIGHT — RISEAHEAD -->
  <g transform="translate(39, 98)">
    <rect x="0" y="0" width="822" height="184" rx="20" fill="url(#spotBg)" stroke="#38BDF8" stroke-opacity="0.45" stroke-width="1.3"/>
    <rect x="24" y="0" width="140" height="3.5" rx="1.75" fill="{CYAN}"/>

    <text x="24" y="30" fill="{CYAN}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="0.9">FLAGSHIP PLATFORM · OPEN SOURCE · LIVE</text>
    <text x="24" y="62" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="24" font-weight="800">RiseAhead Platform</text>
    <text x="24" y="88" fill="{BODY}" font-family="{FONT_BODY}" font-size="14">Deployed on a custom .IN domain (riseahead333.in) with FastAPI, Docker,</text>
    <text x="24" y="109" fill="{BODY}" font-family="{FONT_BODY}" font-size="14">Render, DNS records, HTTPS/TLS, and automated GitHub Actions CI.</text>

    <!-- Tags -->
    <rect x="24" y="136" width="84" height="28" rx="8" fill="#0B1029" stroke="{HAIRLINE}" stroke-width="1"/>
    <text x="66" y="154.5" text-anchor="middle" fill="{WHITE}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">FastAPI</text>
    <rect x="116" y="136" width="76" height="28" rx="8" fill="#0B1029" stroke="{HAIRLINE}" stroke-width="1"/>
    <text x="154" y="154.5" text-anchor="middle" fill="{WHITE}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">Docker</text>
    <rect x="200" y="136" width="136" height="28" rx="8" fill="#0B1029" stroke="{HAIRLINE}" stroke-width="1"/>
    <text x="268" y="154.5" text-anchor="middle" fill="{WHITE}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">Neon PostgreSQL</text>
    <rect x="344" y="136" width="96" height="28" rx="8" fill="#0B1029" stroke="{HAIRLINE}" stroke-width="1"/>
    <text x="392" y="154.5" text-anchor="middle" fill="{WHITE}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">Brevo OTP</text>

    <!-- Right Mini-Terminal Spec Panel -->
    <g transform="translate(526, 22)">
      <rect x="0" y="0" width="274" height="140" rx="14" fill="#06091B" stroke="{HAIRLINE}" stroke-width="1.2"/>
      <circle cx="18" cy="18" r="4" fill="#EF4444"/>
      <circle cx="31" cy="18" r="4" fill="#F59E0B"/>
      <circle cx="44" cy="18" r="4" fill="#10B981"/>
      <text x="62" y="22" fill="{MUTED}" font-family="{FONT_MONO}" font-size="10.5">riseahead333.in</text>
      <text x="16" y="52" fill="{CYAN}" font-family="{FONT_MONO}" font-size="12" font-weight="700">▸ 4-Language Compiler</text>
      <text x="26" y="72" fill="{BODY}" font-family="{FONT_MONO}" font-size="11.5">Python 3 · JS · C++17 · Java</text>
      <text x="16" y="100" fill="{EMERALD}" font-family="{FONT_MONO}" font-size="12" font-weight="700">▸ 9,881+ Chapter Questions</text>
      <text x="26" y="120" fill="{BODY}" font-family="{FONT_MONO}" font-size="11.5">Leaderboard + OTP Auth</text>
    </g>
  </g>

  <!-- ROW 2: ASYMMETRIC SPLIT (58% SupportPilot / 42% Multilingual Disease Prediction) -->
  <g transform="translate(39, 300)">
    <rect x="0" y="0" width="474" height="176" rx="20" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <rect x="22" y="0" width="110" height="3.5" rx="1.75" fill="{VIOLET_SOFT}"/>
    <text x="22" y="30" fill="{VIOLET_SOFT}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">INFOSYS SPRINGBOARD · ONGOING</text>
    <text x="22" y="60" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="21" font-weight="800">SupportPilot Agent</text>
    <text x="22" y="86" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">AI customer support &amp; ticket resolution platform using</text>
    <text x="22" y="106" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">FastAPI, ML classification, ChromaDB + Ollama RAG,</text>
    <text x="22" y="126" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">Jira integration, and automated email communication.</text>
    <text x="22" y="156" fill="{CYAN}" font-family="{FONT_MONO}" font-size="12" font-weight="600">Python · FastAPI · ChromaDB · Ollama · Jira</text>
  </g>

  <g transform="translate(531, 300)">
    <rect x="0" y="0" width="330" height="176" rx="20" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <rect x="22" y="0" width="90" height="3.5" rx="1.75" fill="{EMERALD}"/>
    <text x="22" y="30" fill="{EMERALD}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">NLP PROTOTYPE</text>
    <text x="22" y="60" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="20" font-weight="800">Multilingual Disease</text>
    <text x="22" y="84" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="20" font-weight="800">Prediction System</text>
    <text x="22" y="112" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">Multilingual NLP diagnostic prototype</text>
    <text x="22" y="131" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">improving localized accessibility.</text>
    <text x="22" y="158" fill="{EMERALD}" font-family="{FONT_MONO}" font-size="12" font-weight="600">Python · NLP · Multilingual</text>
  </g>

  <!-- ROW 3: 50/50 SPLIT (AI-Powered Chatbot / Solar Power Plant Data Analysis) -->
  <g transform="translate(39, 494)">
    <rect x="0" y="0" width="402" height="142" rx="20" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <rect x="22" y="0" width="90" height="3.5" rx="1.75" fill="{MAGENTA}"/>
    <text x="22" y="28" fill="{MAGENTA}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">LLMS · INFERENCE EVALUATION</text>
    <text x="22" y="56" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="20" font-weight="800">AI-Powered Chatbot</text>
    <text x="22" y="82" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">Interactive real-time chatbot on Hugging Face APIs</text>
    <text x="22" y="102" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">with output consistency eval across varied prompts.</text>
    <text x="22" y="126" fill="{VIOLET_SOFT}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">Hugging Face APIs · LLMs · Python</text>
  </g>

  <g transform="translate(459, 494)">
    <rect x="0" y="0" width="402" height="142" rx="20" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <rect x="22" y="0" width="90" height="3.5" rx="1.75" fill="{AMBER}"/>
    <text x="22" y="28" fill="{AMBER}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">DATA PIPELINE · ANALYTICS</text>
    <text x="22" y="56" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="20" font-weight="800">Solar Power Plant Analysis</text>
    <text x="22" y="82" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">Python data pipeline analyzing solar generation</text>
    <text x="22" y="102" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">and weather datasets for efficiency &amp; trends.</text>
    <text x="22" y="126" fill="{AMBER}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">Python · Pandas · Data Visualization</text>
  </g>
</svg>
"""


def render_journey() -> str:
    """900x404 Editorial Experience Timeline + Leadership & Certifications (zero CGPA/school)."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 404" width="900" height="404" role="img" aria-labelledby="v3-j-t v3-j-d">
  <title id="v3-j-t">Experience, Leadership &amp; Certifications</title>
  <desc id="v3-j-d">Editorial timeline of Infosys Springboard, SmaranAI.in, MITS Gwalior leadership, and AI certifications.</desc>
  <defs>
    <linearGradient id="jEdge" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#DDD6FE" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.28"/>
    </linearGradient>
    <linearGradient id="railGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{VIOLET_SOFT}"/>
      <stop offset="100%" stop-color="{CYAN}"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="898" height="402" rx="26" fill="{VOID}" stroke="url(#jEdge)" stroke-width="1.4"/>
  <text x="39" y="42" fill="{CYAN}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="1.4">EXPERIENCE · LEADERSHIP · CERTIFICATIONS</text>
  <text x="39" y="74" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="27" font-weight="800">Engineering Journey</text>

  <!-- Left Vertical Luminous Timeline (Experience) -->
  <line x1="56" y1="118" x2="56" y2="338" stroke="url(#railGrad)" stroke-width="2.5" opacity="0.8"/>

  <!-- Node 1: Infosys -->
  <circle cx="56" cy="126" r="7" fill="{VIOLET_SOFT}" stroke="{VOID}" stroke-width="3"/>
  <g transform="translate(80, 100)">
    <rect x="0" y="0" width="388" height="126" rx="18" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <text x="20" y="28" fill="{VIOLET_SOFT}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">ONGOING · AI, ML &amp; AGENTIC AI</text>
    <text x="20" y="54" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="18.5" font-weight="800">Infosys Springboard — AI Intern</text>
    <text x="20" y="80" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">Developing SupportPilot in Python &amp; FastAPI</text>
    <text x="20" y="102" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">with ChromaDB + Ollama RAG, Jira &amp; email ops.</text>
  </g>

  <!-- Node 2: SmaranAI -->
  <circle cx="56" cy="272" r="7" fill="{CYAN}" stroke="{VOID}" stroke-width="3"/>
  <g transform="translate(80, 244)">
    <rect x="0" y="0" width="388" height="124" rx="18" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <text x="20" y="28" fill="{CYAN}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">NOV 2025 – JAN 2026</text>
    <text x="20" y="54" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="18.5" font-weight="800">SmaranAI.in — Agentic AI Dev</text>
    <text x="20" y="80" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">Built applied Agentic AI workflows and LLM</text>
    <text x="20" y="102" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">integration pipelines in a collaborative team.</text>
  </g>

  <!-- Right Panel: Leadership & Certifications -->
  <g transform="translate(490, 100)">
    <rect x="0" y="0" width="371" height="126" rx="18" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <rect x="20" y="0" width="90" height="3" rx="1.5" fill="{EMERALD}"/>
    <text x="20" y="28" fill="{EMERALD}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">MITS GWALIOR · 2023 – PRESENT</text>
    <text x="20" y="54" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="18.5" font-weight="800">Degree &amp; Campus Leadership</text>
    <text x="20" y="80" fill="{BODY}" font-family="{FONT_BODY}" font-size="13.5">B.Tech, Mathematics &amp; Computing</text>
    <text x="20" y="102" fill="{MUTED}" font-family="{FONT_BODY}" font-size="13">Startup Cell (Exec) · Soft Civil (Tech Lead)</text>
  </g>

  <g transform="translate(490, 244)">
    <rect x="0" y="0" width="371" height="124" rx="18" fill="{CARD}" stroke="{HAIRLINE}" stroke-width="1.2"/>
    <rect x="20" y="0" width="90" height="3" rx="1.5" fill="{AMBER}"/>
    <text x="20" y="28" fill="{AMBER}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700">VERIFIED CREDENTIALS</text>
    <text x="20" y="54" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="18.5" font-weight="800">Certifications</text>
    <text x="20" y="80" fill="{BODY}" font-family="{FONT_BODY}" font-size="13">▸ 5-Day Generative AI · Accelerated AI</text>
    <text x="20" y="102" fill="{BODY}" font-family="{FONT_BODY}" font-size="13">▸ Intro to LLMs · GPU Architectures</text>
  </g>
</svg>
"""


def render_footer() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 134" width="900" height="134" role="img" aria-labelledby="v3-f-t v3-f-d">
  <title id="v3-f-t">Build, Experiment, Evaluate, Contribute</title>
  <desc id="v3-f-d">Aurora wave signature footer for Saksham Sahu.</desc>
  <defs>
    <linearGradient id="fEdge" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7C3AED" stop-opacity="0.4"/>
      <stop offset="50%" stop-color="#C4B5FD" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.6"/>
    </linearGradient>
    <style>
      .wave {{ stroke-dasharray: 16 8; animation: wMove 9s linear infinite; }}
      @keyframes wMove {{ from {{ stroke-dashoffset: 240; }} to {{ stroke-dashoffset: 0; }} }}
      @media (prefers-reduced-motion: reduce) {{ .wave {{ animation: none; }} }}
    </style>
  </defs>

  <rect x="1" y="1" width="898" height="132" rx="22" fill="{VOID}" stroke="{HAIRLINE}" stroke-width="1.3"/>
  <text x="450" y="44" text-anchor="middle" fill="{WHITE}" font-family="{FONT_DISPLAY}" font-size="16" font-weight="800" letter-spacing="2.4">BUILD  ·  EXPERIMENT  ·  EVALUATE  ·  CONTRIBUTE</text>
  <text x="450" y="70" text-anchor="middle" fill="{MUTED}" font-family="{FONT_BODY}" font-size="13.5">Indore, Madhya Pradesh, India  ·  sahusaksham333@gmail.com  ·  riseahead333.in</text>
  <path d="M 36 104 Q 165 86 294 104 T 552 104 T 810 104 L 864 104" fill="none" stroke="url(#fEdge)" stroke-width="2.6" class="wave"/>
  <path d="M 36 112 Q 165 96 294 112 T 552 112 T 810 112 L 864 112" fill="none" stroke="{HAIRLINE}" stroke-width="1.1"/>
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
        "cyfonii-roadmap.svg": render_journey(),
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
