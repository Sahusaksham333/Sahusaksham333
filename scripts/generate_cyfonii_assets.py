"""Cyfonii Cosmic Glass Animated SVG Generator for Saksham Sahu's GitHub Profile README.

Palette & Visual DNA matched directly to the Cyfonii HTML template:
  - Deep Cosmic Background: #070A29
  - Primary Electric Violet: #5C27FE -> #DEC7FF
  - Secondary Cyan Accent:   #58A6FF
  - Signal Emerald:          #3FB950
  - Glass Surface:           rgba(255, 255, 255, 0.045) / #11153B
  - Glass Border:            rgba(222, 199, 255, 0.22) / #2A2E63
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

BG = "#070A29"
SURFACE = "#10143A"
SURFACE_HI = "#171C4B"
BORDER = "#2B3068"
BORDER_GLOW = "#6E44FF"
VIOLET = "#5C27FE"
VIOLET_LIGHT = "#DEC7FF"
CYAN = "#58A6FF"
EMERALD = "#3FB950"
AMBER = "#F0883E"
TEXT_MAIN = "#FFFFFF"
TEXT_MUTED = "#B6BBD9"
TEXT_DIM = "#8890B5"

FONT_DISPLAY = "'Orbitron', 'Segoe UI', 'Inter', -apple-system, sans-serif"
FONT_BODY = "'Readex Pro', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace"


def esc(val: str) -> str:
    return html.escape(str(val), quote=True)


def render_hero() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 356" width="1200" height="356" role="img" aria-labelledby="c-hero-title c-hero-desc">
  <title id="c-hero-title">Saksham Sahu — Software, AI/ML &amp; Full-Stack Developer</title>
  <desc id="c-hero-desc">Cyfonii cosmic glass animated GitHub profile hero banner for Saksham Sahu, B.Tech Mathematics and Computing undergraduate at MITS Gwalior.</desc>
  <defs>
    <linearGradient id="cyfBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070A29"/>
      <stop offset="52%" stop-color="#0E1242"/>
      <stop offset="100%" stop-color="#070A29"/>
    </linearGradient>
    <linearGradient id="cyfGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{VIOLET}"/>
      <stop offset="60%" stop-color="{VIOLET_LIGHT}"/>
      <stop offset="100%" stop-color="{CYAN}"/>
    </linearGradient>
    <radialGradient id="orbViolet" cx="15%" cy="20%" r="48%">
      <stop offset="0%" stop-color="{VIOLET}" stop-opacity="0.42"/>
      <stop offset="100%" stop-color="{VIOLET}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbCyan" cx="84%" cy="55%" r="44%">
      <stop offset="0%" stop-color="{CYAN}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{CYAN}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="cosmicDots" width="28" height="28" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{VIOLET_LIGHT}" opacity="0.16"/>
    </pattern>
    <style>
      .pulse {{ animation: pulseAnim 2.2s ease-in-out infinite; }}
      .orbit-a {{ transform-origin: 992px 178px; animation: spinSlow 22s linear infinite; }}
      .orbit-b {{ transform-origin: 992px 178px; animation: spinRev 16s linear infinite; }}
      .trace {{ stroke-dasharray: 8 6; animation: dashMove 12s linear infinite; }}
      @keyframes pulseAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
      @keyframes spinSlow {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes spinRev {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
      @keyframes dashMove {{ from {{ stroke-dashoffset: 140; }} to {{ stroke-dashoffset: 0; }} }}
      @media (prefers-reduced-motion: reduce) {{
        .pulse, .orbit-a, .orbit-b, .trace {{ animation: none; }}
      }}
    </style>
  </defs>

  <!-- Canvas -->
  <rect x="1" y="1" width="1198" height="354" rx="20" fill="url(#cyfBg)" stroke="{BORDER}" stroke-width="1.5"/>
  <rect x="1" y="1" width="1198" height="354" rx="20" fill="url(#cosmicDots)"/>
  <rect x="1" y="1" width="1198" height="354" rx="20" fill="url(#orbViolet)"/>
  <rect x="1" y="1" width="1198" height="354" rx="20" fill="url(#orbCyan)"/>
  <rect x="24" y="1" width="1152" height="3.5" rx="1.75" fill="url(#cyfGrad)"/>

  <!-- Left Content -->
  <g transform="translate(46, 36)">
    <rect x="0" y="0" width="404" height="30" rx="15" fill="{SURFACE}" stroke="{BORDER_GLOW}" stroke-width="1"/>
    <circle cx="18" cy="15" r="5" fill="{EMERALD}" class="pulse"/>
    <text x="32" y="19.5" fill="{VIOLET_LIGHT}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="0.8">OPEN TO SOFTWARE · AI/ML · APPLIED RESEARCH</text>
  </g>

  <text x="46" y="126" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="48" font-weight="800" letter-spacing="0.5">SAKSHAM SAHU</text>
  <text x="46" y="162" fill="{CYAN}" font-family="{FONT_BODY}" font-size="19.5" font-weight="600">Software, AI/ML &amp; Full-Stack Developer</text>
  <text x="46" y="192" fill="{TEXT_MUTED}" font-family="{FONT_BODY}" font-size="14">B.Tech Mathematics &amp; Computing @ MITS Gwalior (CGPA 7.04 · 2023 – Present)</text>
  <text x="46" y="216" fill="{TEXT_DIM}" font-family="{FONT_BODY}" font-size="13.5">Indore, Madhya Pradesh, India · Agentic AI, RAG Pipelines, Multilingual NLP &amp; Cloud Systems</text>

  <!-- Stat Strip -->
  <g transform="translate(46, 244)">
    <rect x="0" y="0" width="212" height="72" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2"/>
    <rect x="0" y="0" width="212" height="3" rx="1.5" fill="{VIOLET}"/>
    <text x="18" y="34" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="22" font-weight="700">9,881+</text>
    <text x="18" y="55" fill="{TEXT_MUTED}" font-family="{FONT_BODY}" font-size="12">Questions on RiseAhead</text>

    <rect x="228" y="0" width="212" height="72" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2"/>
    <rect x="228" y="0" width="212" height="3" rx="1.5" fill="{CYAN}"/>
    <text x="246" y="34" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="22" font-weight="700">4-LANG</text>
    <text x="246" y="55" fill="{TEXT_MUTED}" font-family="{FONT_BODY}" font-size="12">Online Compiler Engine</text>

    <rect x="456" y="0" width="232" height="72" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2"/>
    <rect x="456" y="0" width="232" height="3" rx="1.5" fill="{EMERALD}"/>
    <text x="474" y="34" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="18" font-weight="700">INFOSYS AI INTERN</text>
    <text x="474" y="55" fill="{TEXT_MUTED}" font-family="{FONT_BODY}" font-size="12">SupportPilot · Multi-Agent RAG</text>
  </g>

  <!-- Right Cyfonii Orbital Neural Core Card -->
  <g>
    <rect x="820" y="34" width="336" height="288" rx="22" fill="{SURFACE}" stroke="{BORDER_GLOW}" stroke-width="1.4"/>
    <!-- Animated Concentric Orbits -->
    <ellipse cx="988" cy="178" rx="112" ry="52" fill="none" stroke="{VIOLET}" stroke-width="2" opacity="0.65" class="orbit-a"/>
    <ellipse cx="988" cy="178" rx="112" ry="52" fill="none" stroke="{CYAN}" stroke-width="1.8" opacity="0.65" class="orbit-b"/>
    <!-- Geometric Crystal Core -->
    <polygon points="988,110 1044,144 1044,212 988,246 932,212 932,144" fill="{SURFACE_HI}" stroke="url(#cyfGrad)" stroke-width="2.2"/>
    <polygon points="988,132 1024,154 1024,202 988,224 952,202 952,154" fill="{VIOLET}" fill-opacity="0.22" stroke="{VIOLET_LIGHT}" stroke-width="1.3"/>
    <circle cx="988" cy="178" r="14" fill="url(#cyfGrad)" class="pulse"/>

    <!-- Floating Glass Pill Top -->
    <g transform="translate(838, 48)">
      <rect x="0" y="0" width="222" height="44" rx="12" fill="#0A0E33" stroke="{BORDER_GLOW}" stroke-width="1"/>
      <text x="14" y="19" fill="{VIOLET_LIGHT}" font-family="{FONT_MONO}" font-size="10" font-weight="700">RISEAHEAD333.IN · LIVE</text>
      <text x="14" y="35" fill="{TEXT_MUTED}" font-family="{FONT_BODY}" font-size="11">FastAPI · Docker · Neon PG</text>
    </g>

    <!-- Floating Glass Pill Bottom -->
    <g transform="translate(918, 264)">
      <rect x="0" y="0" width="220" height="44" rx="12" fill="#0A0E33" stroke="{CYAN}" stroke-opacity="0.55" stroke-width="1"/>
      <text x="14" y="19" fill="{CYAN}" font-family="{FONT_MONO}" font-size="10" font-weight="700">MITS GWALIOR · LEAD</text>
      <text x="14" y="35" fill="{TEXT_MUTED}" font-family="{FONT_BODY}" font-size="11">Startup Cell &amp; Soft Civil Club</text>
    </g>
  </g>

  <!-- Subtle connector -->
  <path d="M 756 178 L 818 178" fill="none" stroke="url(#cyfGrad)" stroke-width="2" class="trace"/>
</svg>
"""


def render_architecture() -> str:
    stages = [
        ("01", "INGEST & CLASSIFY", "FastAPI + ML", "Priority & auto-triage", VIOLET),
        ("02", "RAG RETRIEVAL", "ChromaDB + Ollama", "Knowledge lookup", CYAN),
        ("03", "MULTI-AGENT", "Diagnosis Router", "Root-cause reasoning", VIOLET_LIGHT),
        ("04", "GUARDRAILS", "Validation Gate", "Check & escalation", AMBER),
        ("05", "ACTION OPS", "Jira + Email", "End-to-end closure", EMERALD),
    ]
    w, h, gap, sx, sy = 198, 138, 32, 41, 96
    nodes, links = [], []
    for i, (num, title, tech, detail, accent) in enumerate(stages):
        x = sx + i * (w + gap)
        if i < len(stages) - 1:
            x1, x2, cy = x + w, x + w + gap, sy + h // 2
            links.append(
                f'  <line x1="{x1}" y1="{cy}" x2="{x2 - 6}" y2="{cy}" stroke="{BORDER}" stroke-width="2"/>\n'
                f'  <line x1="{x1}" y1="{cy}" x2="{x2 - 6}" y2="{cy}" stroke="{accent}" stroke-width="2.4" class="flow"/>\n'
                f'  <polygon points="{x2 - 7},{cy - 5} {x2},{cy} {x2 - 7},{cy + 5}" fill="{accent}"/>'
            )
        nodes.append(f"""  <g transform="translate({x}, {sy})">
    <rect x="0" y="0" width="{w}" height="{h}" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
    <rect x="0" y="0" width="{w}" height="4" rx="2" fill="{accent}"/>
    <circle cx="20" cy="26" r="4.5" fill="{accent}" class="pulse" style="animation-delay:{i*0.3:.1f}s;"/>
    <text x="32" y="30" fill="{accent}" font-family="{FONT_MONO}" font-size="11" font-weight="700">STAGE {num}</text>
    <text x="16" y="58" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="13.5" font-weight="700">{esc(title)}</text>
    <rect x="16" y="70" width="{w - 32}" height="24" rx="7" fill="{SURFACE_HI}" stroke="{BORDER}" stroke-width="1"/>
    <text x="24" y="86" fill="{VIOLET_LIGHT}" font-family="{FONT_MONO}" font-size="11" font-weight="600">{esc(tech)}</text>
    <text x="16" y="116" fill="{TEXT_MUTED}" font-family="{FONT_BODY}" font-size="12">{esc(detail)}</text>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 318" width="1200" height="318" role="img" aria-labelledby="c-arch-title c-arch-desc">
  <title id="c-arch-title">SupportPilot Multi-Agent RAG Architecture</title>
  <desc id="c-arch-desc">Five-stage animated multi-agent architecture for SupportPilot at Infosys Springboard.</desc>
  <defs>
    <style>
      .flow {{ stroke-dasharray: 7 6; animation: flowAnim 1.3s linear infinite; }}
      .pulse {{ animation: pAnim 2.2s ease-in-out infinite; }}
      @keyframes flowAnim {{ from {{ stroke-dashoffset: 26; }} to {{ stroke-dashoffset: 0; }} }}
      @keyframes pAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
      @media (prefers-reduced-motion: reduce) {{ .flow, .pulse {{ animation: none; }} }}
    </style>
  </defs>

  <rect x="1" y="1" width="1198" height="316" rx="18" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>
  <text x="41" y="40" fill="{VIOLET_LIGHT}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="1.2">LIVE SYSTEM BLUEPRINT · INFOSYS SPRINGBOARD (ONGOING)</text>
  <text x="41" y="68" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="22" font-weight="700">SupportPilot Multi-Agent RAG Pipeline</text>

  <g transform="translate(968, 28)">
    <rect x="0" y="0" width="190" height="30" rx="15" fill="{SURFACE}" stroke="{BORDER_GLOW}" stroke-width="1"/>
    <text x="95" y="19.5" text-anchor="middle" fill="{EMERALD}" font-family="{FONT_MONO}" font-size="11" font-weight="700">AGENTS != CHATBOTS</text>
  </g>

{chr(10).join(links)}
{chr(10).join(nodes)}

  <g transform="translate(41, 256)">
    <rect x="0" y="0" width="1118" height="38" rx="10" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
    <text x="140" y="23.5" text-anchor="middle" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="11.5"><tspan fill="{VIOLET_LIGHT}" font-weight="700">01</tspan> Explicit State</text>
    <text x="418" y="23.5" text-anchor="middle" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="11.5"><tspan fill="{CYAN}" font-weight="700">02</tspan> Observable Actions</text>
    <text x="698" y="23.5" text-anchor="middle" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="11.5"><tspan fill="{AMBER}" font-weight="700">03</tspan> Evaluatable Outcomes</text>
    <text x="978" y="23.5" text-anchor="middle" fill="{TEXT_MUTED}" font-family="{FONT_MONO}" font-size="11.5"><tspan fill="{EMERALD}" font-weight="700">04</tspan> Controlled Autonomy</text>
  </g>
</svg>
"""


def render_projects() -> str:
    cards = [
        (
            "PRODUCTION · OPEN SOURCE",
            "riseahead333.in",
            "RiseAhead Platform",
            CYAN,
            [
                "4-language online compiler (Python 3, JS, C++17, Java)",
                "9,881+ chapter-indexed questions on Neon PostgreSQL + leaderboard",
                "FastAPI, Docker, Render, DNS, HTTPS/TLS, Brevo OTP & GitHub Actions CI",
            ],
            ["FastAPI", "Docker", "PostgreSQL", "CI/CD"],
        ),
        (
            "INFOSYS SPRINGBOARD · ONGOING",
            "Multi-Agent RAG",
            "SupportPilot Agent",
            VIOLET_LIGHT,
            [
                "ML ticket classification, priority prediction & auto-categorization",
                "ChromaDB + Ollama RAG across diagnosis, validation & escalation agents",
                "Jira integration and automated email communication modules",
            ],
            ["Python", "FastAPI", "ChromaDB", "Ollama"],
        ),
        (
            "NLP PROTOTYPE",
            "Localized Accessibility",
            "Multilingual Disease Prediction",
            EMERALD,
            [
                "Multilingual NLP diagnostic prototype for diverse symptom inputs",
                "Improves localized healthcare triage accessibility across languages",
            ],
            ["Python", "NLP", "Multilingual"],
        ),
        (
            "LLMS & DATA ANALYTICS",
            "Hugging Face · Pandas",
            "AI Chatbot & Solar Analytics",
            AMBER,
            [
                "Real-time Hugging Face LLM chatbot with prompt consistency evaluation",
                "Solar plant & weather data pipeline visualizing efficiency trends",
            ],
            ["Hugging Face", "LLMs", "Pandas"],
        ),
    ]

    cw, ch, gx, gy, sx, sy = 550, 170, 24, 20, 38, 78
    items = []
    for idx, (badge, sub, title, accent, bullets, tags) in enumerate(cards):
        col, row = idx % 2, idx // 2
        x = sx + col * (cw + gx)
        y = sy + row * (ch + gy)

        b_svg = []
        for bi, b in enumerate(bullets):
            by = 82 + bi * 20
            b_svg.append(
                f'    <circle cx="24" cy="{by - 4}" r="2.5" fill="{accent}"/>\n'
                f'    <text x="36" y="{by}" fill="{TEXT_MUTED}" font-family="{FONT_BODY}" font-size="12.3">{esc(b)}</text>'
            )

        t_svg, tx = [], 20
        for tag in tags:
            pw = max(64, len(tag) * 7.6 + 20)
            t_svg.append(
                f'    <rect x="{tx}" y="136" width="{pw:.0f}" height="22" rx="6" fill="{SURFACE_HI}" stroke="{BORDER}" stroke-width="1"/>\n'
                f'    <text x="{tx + pw / 2:.1f}" y="150.5" text-anchor="middle" fill="{TEXT_MAIN}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600">{esc(tag)}</text>'
            )
            tx += int(pw) + 8

        items.append(f"""  <g transform="translate({x}, {y})">
    <rect x="0" y="0" width="{cw}" height="{ch}" rx="16" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.3"/>
    <rect x="0" y="0" width="{cw}" height="3.5" rx="1.75" fill="{accent}"/>
    <text x="20" y="25" fill="{accent}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.8">{esc(badge)}</text>
    <text x="{cw - 20}" y="25" text-anchor="end" fill="{TEXT_DIM}" font-family="{FONT_MONO}" font-size="10.5">{esc(sub)}</text>
    <text x="20" y="54" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="18.5" font-weight="700">{esc(title)}</text>
{chr(10).join(b_svg)}
{chr(10).join(t_svg)}
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 460" width="1200" height="460" role="img" aria-labelledby="c-proj-title c-proj-desc">
  <title id="c-proj-title">Selected Engineering &amp; AI Projects</title>
  <desc id="c-proj-desc">Cyfonii cosmic glass Bento showcase of RiseAhead, SupportPilot, Multilingual Disease Prediction, AI Chatbot, and Solar Analytics.</desc>

  <rect x="1" y="1" width="1198" height="458" rx="18" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>
  <text x="38" y="36" fill="{CYAN}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="1.2">SHIPPED PLATFORMS &amp; RESEARCH PROTOTYPES</text>
  <text x="38" y="62" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="22" font-weight="700">Selected Engineering Work</text>

{chr(10).join(items)}
</svg>
"""


def render_roadmap() -> str:
    milestones = [
        ("ONGOING", "Infosys Springboard", "AI Intern · SupportPilot", "FastAPI, ML triage, ChromaDB + Ollama RAG, Jira & email ops.", VIOLET_LIGHT),
        ("NOV 2025 – JAN 2026", "SmaranAI.in", "Junior Agentic AI Developer", "Applied Agentic AI workflows & LLM integration pipelines.", CYAN),
        ("2024 – PRESENT", "MITS Gwalior", "Startup Cell & Soft Civil Club", "Executive & Technical Lead driving workshops & outreach.", EMERALD),
        ("4 CERTIFICATIONS", "AI & GPU Systems", "Verified Credentials", "GenAI Intensive · Accelerated AI · Intro to LLMs · GPU Arch.", AMBER),
    ]
    cw, ch, gap, sx, sy = 264, 152, 22, 39, 98
    cards = []
    for i, (date, org, role, desc, accent) in enumerate(milestones):
        x = sx + i * (cw + gap)
        cx = x + cw // 2
        cards.append(f"""  <circle cx="{cx}" cy="76" r="7" fill="{accent}" stroke="{BG}" stroke-width="3"/>
  <g transform="translate({x}, {sy})">
    <rect x="0" y="0" width="{cw}" height="{ch}" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1.2"/>
    <rect x="0" y="0" width="{cw}" height="3.5" rx="1.75" fill="{accent}"/>
    <text x="16" y="26" fill="{accent}" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="0.7">{esc(date)}</text>
    <text x="16" y="52" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="15.5" font-weight="700">{esc(org)}</text>
    <text x="16" y="73" fill="{VIOLET_LIGHT}" font-family="{FONT_BODY}" font-size="12.5" font-weight="600">{esc(role)}</text>
    <foreignObject x="16" y="84" width="{cw - 32}" height="58">
      <div xmlns="http://www.w3.org/1999/xhtml" style="color:{TEXT_MUTED};font-family:{FONT_BODY};font-size:11.8px;line-height:1.45;">{esc(desc)}</div>
    </foreignObject>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 274" width="1200" height="274" role="img" aria-labelledby="c-road-title c-road-desc">
  <title id="c-road-title">Engineering Journey, Leadership &amp; Certifications</title>
  <desc id="c-road-desc">Cyfonii horizontal cosmic roadmap highlighting Infosys Springboard, SmaranAI.in, MITS Gwalior leadership, and certifications.</desc>
  <defs>
    <linearGradient id="roadLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{VIOLET}"/>
      <stop offset="50%" stop-color="{CYAN}"/>
      <stop offset="100%" stop-color="{AMBER}"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="1198" height="272" rx="18" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>
  <text x="39" y="38" fill="{VIOLET_LIGHT}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="1.2">EXPERIENCE · LEADERSHIP · CREDENTIALS</text>
  <text x="39" y="60" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="20" font-weight="700">Engineering Roadmap</text>

  <line x1="120" y1="76" x2="1080" y2="76" stroke="url(#roadLine)" stroke-width="2.2" opacity="0.75"/>
{chr(10).join(cards)}
</svg>
"""


def render_footer() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 116" width="1200" height="116" role="img" aria-labelledby="c-foot-title c-foot-desc">
  <title id="c-foot-title">Build, Experiment, Evaluate, Contribute, Repeat</title>
  <desc id="c-foot-desc">Cyfonii animated cosmic wave footer.</desc>
  <defs>
    <linearGradient id="cyfWave" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{VIOLET}" stop-opacity="0.3"/>
      <stop offset="35%" stop-color="{VIOLET_LIGHT}" stop-opacity="0.85"/>
      <stop offset="70%" stop-color="{CYAN}" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="{VIOLET}" stop-opacity="0.3"/>
    </linearGradient>
    <style>
      .wave {{ stroke-dasharray: 14 8; animation: waveSlide 10s linear infinite; }}
      @keyframes waveSlide {{ from {{ stroke-dashoffset: 220; }} to {{ stroke-dashoffset: 0; }} }}
      @media (prefers-reduced-motion: reduce) {{ .wave {{ animation: none; }} }}
    </style>
  </defs>

  <rect x="1" y="1" width="1198" height="114" rx="16" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>
  <text x="600" y="36" text-anchor="middle" fill="{TEXT_MAIN}" font-family="{FONT_DISPLAY}" font-size="14" font-weight="700" letter-spacing="2.2">BUILD  →  EXPERIMENT  →  EVALUATE  →  CONTRIBUTE  →  REPEAT</text>
  <text x="600" y="58" text-anchor="middle" fill="{TEXT_DIM}" font-family="{FONT_BODY}" font-size="12">Indore, Madhya Pradesh, India · sahusaksham333@gmail.com · riseahead333.in</text>
  <path d="M 36 88 Q 186 72 336 88 T 636 88 T 936 88 T 1164 88" fill="none" stroke="url(#cyfWave)" stroke-width="2.5" class="wave"/>
  <path d="M 36 96 Q 186 80 336 96 T 636 96 T 936 96 T 1164 96" fill="none" stroke="{BORDER}" stroke-width="1" opacity="0.65"/>
</svg>
"""


def generate_all(root: Path = ROOT) -> list[Path]:
    assets_dir = root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        "cyfonii-hero.svg": render_hero(),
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
