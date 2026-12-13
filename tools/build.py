"""Gera os componentes gráficos SVG (tema dark editorial + foto no banner + ícones cartoon) do perfil FonsecR.

Execução: python tools/build.py
"""

from __future__ import annotations

import base64
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
ICONS = TOOLS / "icons"
OUT = ROOT / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Consolas, monospace"

ACCENT = "#e11d48"       # Red Team crimson editorial
ACCENT_SOFT = "#fb7185"
EMERALD = "#10b981"      # SecOps / status
BLUE = "#38bdf8"         # Cloud / K8s
AMBER = "#f59e0b"        # AWS
VIOLET = "#a78bfa"       # Reporting

DARK = {
    "bg": "#0d1117",
    "card": "#121721",
    "border": "#242c3c",
    "text": "#f1f5f9",
    "muted": "#94a3b8",
    "subtle": "#64748b",
    "chip_bg": "#181f2c",
    "chip_border": "#283244",
    "chip_text": "#cbd5e1",
    "badge_bg": "#21121a",
    "badge_border": "#571d32",
    "divider": "#212836",
}


def img_data_uri(path: Path, mime: str = "image/jpeg") -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def write_svg(rel_path: str, content: str) -> Path:
    dest = OUT / rel_path
    dest.parent.mkdir(parents=True, exist_ok=True)
    xml_text = content.strip() + "\n"
    ET.fromstring(xml_text)
    dest.write_text(xml_text, encoding="utf-8")
    return dest


def wrap_text(text: str, max_chars: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for w in words:
        candidate = f"{cur} {w}".strip()
        if len(candidate) <= max_chars:
            cur = candidate
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def build_hero(showcase_items: list[tuple[str, str, str]]) -> None:
    """Banner editorial escuro com foto na neve + carrossel SMIL Cover-Flow (estilo record-rotate arkk200) em 60fps."""
    snow_uri = img_data_uri(TOOLS / "hero-bg.jpg", "image/jpeg")

    n = len(showcase_items)  # 6 projetos
    # Cada símbolo reutilizável dos 6 ícones HD 384x384
    symbols = []
    for idx, (icon_key, short_label, color) in enumerate(showcase_items):
        uri = img_data_uri(ICONS / f"{icon_key}.jpg", "image/jpeg")
        symbols.append(
            f'    <symbol id="cover-{idx}" viewBox="0 0 120 120">\n'
            f'      <image href="{uri}" x="0" y="0" width="120" height="120" clip-path="url(#coverClip)" preserveAspectRatio="xMidYMid slice"/>\n'
            f'      <rect x="1" y="1" width="118" height="118" rx="12" fill="none" stroke="{color}" stroke-opacity="0.55" stroke-width="1.6"/>\n'
            f'    </symbol>'
        )

    # Palco do carrossel Cover-Flow integrado na base do banner (largura 700px centrada em x=398, y=318)
    # 12 slots de pista contínua (2 voltas de 6 itens) para loop 100% sem costura (dur=24s)
    stage_x = 48
    stage_w = 700
    center_x = stage_x + stage_w / 2.0  # 398
    center_y = 314.0
    step_x = 128.0
    dur = "24s"

    # Keyframes de 0 a n (n+1 pontos: 0, 1/6, 2/6, ..., 1)
    # Posição relativa de um item j no passo k: pos = (j - k)
    # Quando pos == 0: centro (scale 1.08, y=center_y, shade=0.0, label opacity=1)
    # Quando |pos| == 1: vizinho (scale 0.84, y=center_y+6, shade=0.38, label opacity=0.55)
    # Quando |pos| == 2: borda (scale 0.68, y=center_y+12, shade=0.68, label opacity=0.0)
    # Quando |pos| >= 3: fora do palco (scale 0.60, shade=0.88, label opacity=0.0)
    key_times = ";".join(f"{k / n:.4f}" for k in range(n + 1))

    carousel_items = []
    for slot in range(-3, n + 4):
        cover_idx = slot % n
        _, label, color = showcase_items[cover_idx]

        tx_vals = []
        sc_vals = []
        sh_vals = []
        lb_vals = []
        op_vals = []
        for k in range(n + 1):
            rel = slot - k
            x = center_x + rel * step_x
            if rel == 0:
                y, sc, sh, lb, op = center_y - 4, 1.08, 0.00, 1.0, 1.0
            elif abs(rel) == 1:
                y, sc, sh, lb, op = center_y + 4, 0.84, 0.36, 0.55, 1.0
            elif abs(rel) == 2:
                y, sc, sh, lb, op = center_y + 10, 0.68, 0.64, 0.0, 0.92
            elif abs(rel) == 3:
                y, sc, sh, lb, op = center_y + 14, 0.60, 0.82, 0.0, 0.0
            else:
                y, sc, sh, lb, op = center_y + 14, 0.58, 0.90, 0.0, 0.0

            tx_vals.append(f"{x:.1f} {y:.1f}")
            sc_vals.append(f"{sc:.2f}")
            sh_vals.append(f"{sh:.2f}")
            lb_vals.append(f"{lb:.2f}")
            op_vals.append(f"{op:.2f}")

        carousel_items.append(
            f'    <g transform="translate({tx_vals[0]})" opacity="{op_vals[0]}" filter="url(#coverShadow)">\n'
            f'      <animateTransform attributeName="transform" type="translate" values="{";".join(tx_vals)}" keyTimes="{key_times}" dur="{dur}" repeatCount="indefinite"/>\n'
            f'      <animate attributeName="opacity" values="{";".join(op_vals)}" keyTimes="{key_times}" dur="{dur}" repeatCount="indefinite"/>\n'
            f'      <g transform="scale({sc_vals[0]})">\n'
            f'        <animateTransform attributeName="transform" type="scale" values="{";".join(sc_vals)}" keyTimes="{key_times}" dur="{dur}" repeatCount="indefinite"/>\n'
            f'        <use href="#cover-{cover_idx}" x="-50" y="-50" width="100" height="100"/>\n'
            f'        <rect x="-50" y="-50" width="100" height="100" rx="10" fill="#080a0f" opacity="{sh_vals[0]}">\n'
            f'          <animate attributeName="opacity" values="{";".join(sh_vals)}" keyTimes="{key_times}" dur="{dur}" repeatCount="indefinite"/>\n'
            f'        </rect>\n'
            f'        <text x="0" y="68" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{color}" opacity="{lb_vals[0]}">{escape(label)}\n'
            f'          <animate attributeName="opacity" values="{";".join(lb_vals)}" keyTimes="{key_times}" dur="{dur}" repeatCount="indefinite"/>\n'
            f'        </text>\n'
            f'      </g>\n'
            f'    </g>'
        )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 426" width="1200" height="426" role="img" aria-label="Renato Fonseca - Seguranca Ofensiva, Pentest, AppSec e Cloud Security">
  <defs>
    <clipPath id="heroFrame">
      <rect x="0.5" y="0.5" width="1199" height="425" rx="18"/>
    </clipPath>
    <clipPath id="coverClip" clipPathUnits="objectBoundingBox">
      <rect width="1" height="1" rx="0.10"/>
    </clipPath>
    <clipPath id="carouselStage">
      <rect x="{stage_x}" y="242" width="{stage_w}" height="172" rx="12"/>
    </clipPath>
    <linearGradient id="baseBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b0e14"/>
      <stop offset="60%" stop-color="#101520"/>
      <stop offset="100%" stop-color="#14111a"/>
    </linearGradient>
    <linearGradient id="photoFadeX" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0b0e14" stop-opacity="1"/>
      <stop offset="48%" stop-color="#0b0e14" stop-opacity="0.96"/>
      <stop offset="70%" stop-color="#0b0e14" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#0b0e14" stop-opacity="0.16"/>
    </linearGradient>
    <linearGradient id="photoFadeY" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0b0e14" stop-opacity="0.32"/>
      <stop offset="55%" stop-color="#0b0e14" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#0b0e14" stop-opacity="0.92"/>
    </linearGradient>
    <linearGradient id="stageSideFade" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0b0e14" stop-opacity="1"/>
      <stop offset="14%" stop-color="#0b0e14" stop-opacity="0.68"/>
      <stop offset="30%" stop-color="#0b0e14" stop-opacity="0"/>
      <stop offset="70%" stop-color="#0b0e14" stop-opacity="0"/>
      <stop offset="86%" stop-color="#0b0e14" stop-opacity="0.68"/>
      <stop offset="100%" stop-color="#0b0e14" stop-opacity="1"/>
    </linearGradient>
    <radialGradient id="stageSpotlight" cx="50%" cy="46%" r="48%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.11"/>
      <stop offset="50%" stop-color="{ACCENT}" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="crimsonAccent" cx="84%" cy="18%" r="48%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0.22"/>
      <stop offset="60%" stop-color="{ACCENT}" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="fineGrid" width="38" height="38" patternUnits="userSpaceOnUse">
      <path d="M 38 0 L 0 0 0 38" fill="none" stroke="#ffffff" stroke-opacity="0.028" stroke-width="1"/>
    </pattern>
    <filter id="coverShadow" x="-30%" y="-30%" width="160%" height="175%">
      <feDropShadow dx="0" dy="14" stdDeviation="12" flood-color="#000000" flood-opacity="0.72"/>
    </filter>
{chr(10).join(symbols)}
  </defs>

  <g clip-path="url(#heroFrame)">
    <rect x="0" y="0" width="1200" height="426" fill="url(#baseBg)"/>

    <!-- Foto do usuário encapuzado na neve integrada no fundo direito -->
    <image href="{snow_uri}" x="520" y="0" width="680" height="426" preserveAspectRatio="xMidYMid slice" opacity="0.74"/>

    <!-- Degradês editoriais -->
    <rect x="0" y="0" width="1200" height="426" fill="url(#photoFadeX)"/>
    <rect x="0" y="0" width="1200" height="426" fill="url(#photoFadeY)"/>
    <rect x="0" y="0" width="1200" height="426" fill="url(#fineGrid)"/>
    <rect x="0" y="0" width="1200" height="426" fill="url(#crimsonAccent)"/>

    <!-- Barra superior -->
    <circle cx="54" cy="42" r="4.5" fill="{EMERALD}"/>
    <text x="70" y="46.5" font-family="{MONO}" font-size="12.5" font-weight="700" fill="#e2e8f0" letter-spacing="1.2">RENATO FONSECA  ·  @FONSECR</text>

    <rect x="928" y="26" width="224" height="30" rx="15" fill="#171018" fill-opacity="0.88" stroke="#571d32" stroke-width="1"/>
    <circle cx="946" cy="41" r="3.5" fill="{ACCENT}"/>
    <text x="958" y="45.5" font-family="{MONO}" font-size="11.2" font-weight="700" fill="#fda4af" letter-spacing="0.7">SÃO PAULO · OFFENSIVE SEC</text>

    <!-- Headline principal -->
    <text x="48" y="108" font-family="{SANS}" font-size="39" font-weight="800" fill="#f8fafc" letter-spacing="-1.0">Segurança Ofensiva, AppSec</text>
    <text x="48" y="152" font-family="{SANS}" font-size="39" font-weight="800" fill="#f8fafc" letter-spacing="-1.0">e Auditoria em <tspan fill="{ACCENT_SOFT}">Cloud &amp; IA.</tspan></text>

    <!-- Subtítulo -->
    <text x="48" y="186" font-family="{SANS}" font-size="15.2" font-weight="400" fill="#cbd5e1">Pentest em Web, APIs, AWS e Kubernetes — construindo ferramentas em Python</text>
    <text x="48" y="208" font-family="{SANS}" font-size="15.2" font-weight="400" fill="#94a3b8">que conectam exploração técnica, causa-raiz e relatórios prontos para entrega.</text>

    <!-- Label do carrossel -->
    <text x="48" y="236" font-family="{MONO}" font-size="10.8" font-weight="700" fill="#64748b" letter-spacing="1.4">TOOLKIT EM ROTAÇÃO // 6 PROJETOS EM PYTHON</text>

    <!-- Palco Cover-Flow animado (estilo arkk200 record-rotate) -->
    <g clip-path="url(#carouselStage)">
      <rect x="{stage_x}" y="242" width="{stage_w}" height="172" fill="url(#stageSpotlight)"/>
{chr(10).join(carousel_items)}
      <rect x="{stage_x}" y="242" width="{stage_w}" height="172" fill="url(#stageSideFade)"/>
    </g>

    <!-- Rodapé direito sobre a foto -->
    <text x="1152" y="394" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="600" fill="#cbd5e1" opacity="0.85">DEFESA CIBERNÉTICA · CIÊNCIA DA COMPUTAÇÃO</text>
  </g>

  <rect x="0.5" y="0.5" width="1199" height="425" rx="18" fill="none" stroke="#263042" stroke-width="1"/>
</svg>
"""
    write_svg("hero.svg", svg)


def build_link_pills(t: dict) -> None:
    links = [
        ("l-linkedin.svg", "LinkedIn", "M4 3a1 1 0 1 1 0 2 1 1 0 0 1 0-2zm-1 4h2v7H3V7zm4 0h2v1c.4-.7 1.2-1.2 2.2-1.2 1.8 0 2.8 1.2 2.8 3.2V14h-2v-3.5c0-1-.4-1.7-1.4-1.7-.9 0-1.6.6-1.6 1.7V14H7V7z", 128),
        ("l-repos.svg", "Repositórios", "M3 3h10v10H3V3zm2 2v6h6V5H5z", 156),
        ("l-pocs.svg", "PoCs & Labs", "M8 2l5.5 3v6L8 14l-5.5-3V5L8 2zm0 2.3L4.5 6.2v3.6L8 11.7l3.5-1.9V6.2L8 4.3z", 148),
        ("l-reporter.svg", "Pentest Reporter", "M4 2h6l3 3v9H4V2zm5 1.5V6h2.5L9 3.5zM6 8h5v1.2H6V8zm0 2.5h5v1.2H6v-1.2z", 184),
    ]
    for fname, label, icon_path, width in links:
        svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 38" width="{width}" height="38" role="img" aria-label="{escape(label)}">
  <rect x="0.5" y="0.5" width="{width - 1}" height="37" rx="19" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <g transform="translate(15, 11)" fill="{ACCENT}">
    <path d="{icon_path}"/>
  </g>
  <text x="40" y="23.5" font-family="{SANS}" font-size="13" font-weight="600" fill="{t['text']}">{escape(label)}</text>
</svg>
"""
        write_svg(f"dark/{fname}", svg)


def build_now_bar(t: dict) -> None:
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 54" width="1200" height="54" role="img" aria-label="Status atual">
  <rect x="0.5" y="0.5" width="1199" height="53" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="16" y="14" width="68" height="26" rx="13" fill="{t['badge_bg']}" stroke="{t['badge_border']}" stroke-width="1"/>
  <circle cx="30" cy="27" r="3.5" fill="{ACCENT}"/>
  <text x="41" y="31" font-family="{MONO}" font-size="11" font-weight="700" fill="{ACCENT_SOFT}">AGORA</text>
  <text x="100" y="31.5" font-family="{SANS}" font-size="14" font-weight="500" fill="{t['text']}">
    Desenvolvendo labs práticos de exploração em <tspan font-weight="700">Web/API, AWS IAM, K8s e LLMs</tspan> · Tudo integrado ao <tspan font-family="{MONO}" font-size="13" fill="{ACCENT_SOFT}">pentest-reporter</tspan>.
  </text>
</svg>
"""
    write_svg("dark/now.svg", svg)


def build_section_header(t: dict, fname: str, num: str, title: str, subtitle: str) -> None:
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 54" width="1200" height="54" role="img" aria-label="{escape(title)}">
  <text x="2" y="25" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{ACCENT_SOFT}" letter-spacing="1.4">{escape(num)} //</text>
  <text x="50" y="27" font-family="{SANS}" font-size="22" font-weight="800" fill="{t['text']}" letter-spacing="-0.4">{escape(title)}</text>
  <text x="1198" y="25" text-anchor="end" font-family="{SANS}" font-size="13.5" font-weight="500" fill="{t['muted']}">{escape(subtitle)}</text>
  <line x1="0" y1="44" x2="1200" y2="44" stroke="{t['divider']}" stroke-width="1"/>
</svg>
"""
    write_svg(f"dark/{fname}", svg)


def build_project_card(
    t: dict,
    fname: str,
    icon_key: str,
    tag: str,
    tag_color: str,
    title: str,
    desc: str,
    chips: list[str],
    meta: str,
) -> None:
    """Card editorial 388x228 com ícone cartoon embutido em squircle 64x64."""
    icon_uri = img_data_uri(ICONS / f"{icon_key}.jpg", "image/jpeg")
    lines = wrap_text(desc, 41)[:3]
    desc_svg = "\n".join(
        f'  <text x="24" y="{118 + i * 20}" font-family="{SANS}" font-size="13.2" font-weight="400" fill="{t["muted"]}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )

    chip_parts = []
    cx = 24
    for ch in chips[:3]:
        cw = max(60, len(ch) * 8.2 + 22)
        chip_parts.append(
            f'  <rect x="{cx:.0f}" y="182" width="{cw:.0f}" height="24" rx="6" fill="{t["chip_bg"]}" stroke="{t["chip_border"]}" stroke-width="1"/>'
            f'\n  <text x="{cx + cw / 2:.1f}" y="198" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="600" fill="{t["chip_text"]}">{escape(ch)}</text>'
        )
        cx += cw + 8
    chips_svg = "\n".join(chip_parts)

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 388 228" width="388" height="228" role="img" aria-label="{escape(title)}">
  <defs>
    <clipPath id="icClip"><rect x="24" y="22" width="64" height="64" rx="14"/></clipPath>
  </defs>

  <rect x="0.5" y="0.5" width="387" height="227" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="1" y="1" width="386" height="3.5" rx="2" fill="{tag_color}" opacity="0.9"/>

  <!-- Ícone cartoon em squircle -->
  <rect x="23" y="21" width="66" height="66" rx="15" fill="#0d1117" stroke="{tag_color}" stroke-opacity="0.55" stroke-width="1.2"/>
  <image href="{icon_uri}" x="24" y="22" width="64" height="64" clip-path="url(#icClip)" preserveAspectRatio="xMidYMid slice"/>

  <!-- Cabeçalho ao lado do ícone -->
  <circle cx="106" cy="36" r="3.2" fill="{tag_color}"/>
  <text x="116" y="40" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{tag_color}" letter-spacing="0.8">{escape(tag)}</text>
  <text x="364" y="40" text-anchor="end" font-family="{MONO}" font-size="10.8" font-weight="500" fill="{t['subtle']}">{escape(meta)}</text>

  <text x="102" y="70" font-family="{SANS}" font-size="19.5" font-weight="800" fill="{t['text']}" letter-spacing="-0.4">{escape(title)}</text>

{desc_svg}

{chips_svg}
</svg>
"""
    write_svg(f"dark/{fname}", svg)


def build_focus_card(
    t: dict,
    fname: str,
    num: str,
    title: str,
    desc: str,
    accent: str,
) -> None:
    lines = wrap_text(desc, 41)[:3]
    desc_svg = "\n".join(
        f'  <text x="24" y="{86 + i * 20}" font-family="{SANS}" font-size="13.2" font-weight="400" fill="{t["muted"]}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 388 152" width="388" height="152" role="img" aria-label="{escape(title)}">
  <rect x="0.5" y="0.5" width="387" height="151" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="24" y="34" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{accent}" letter-spacing="1.1">{escape(num)}</text>
  <text x="24" y="60" font-family="{SANS}" font-size="17.5" font-weight="700" fill="{t['text']}" letter-spacing="-0.3">{escape(title)}</text>
{desc_svg}
</svg>
"""
    write_svg(f"dark/{fname}", svg)


def build_stack_card(t: dict) -> None:
    rows = [
        ("OFENSIVA", ["Kali Linux", "Burp Suite", "OWASP ZAP", "Nmap", "Metasploit", "Wireshark", "Nessus", "Postman", "OSINT"]),
        ("CLOUD & DEV", ["Python", "Bash", "SQL", "AWS", "Azure", "Kubernetes", "Docker", "Terraform", "Pytest", "SARIF"]),
        ("PADRÕES", ["OWASP Top 10", "OWASP API Top 10", "OWASP LLM Top 10", "PCI DSS", "ISO 27001", "LGPD"]),
    ]
    parts = [
        f'<rect x="0.5" y="0.5" width="1199" height="173" rx="14" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1"/>'
    ]
    y = 42
    for label, items in rows:
        parts.append(
            f'<text x="26" y="{y + 4}" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["subtle"]}" letter-spacing="1">{escape(label)}</text>'
        )
        cx = 152
        for item in items:
            cw = max(62, len(item) * 8.1 + 26)
            parts.append(
                f'<rect x="{cx:.0f}" y="{y - 14}" width="{cw:.0f}" height="28" rx="7" fill="{t["chip_bg"]}" stroke="{t["chip_border"]}" stroke-width="1"/>'
                f'<text x="{cx + cw / 2:.1f}" y="{y + 4}" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{t["chip_text"]}">{escape(item)}</text>'
            )
            cx += cw + 8
        y += 46

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 174" width="1200" height="174" role="img" aria-label="Stack tecnica em Cyberseguranca">
  {"".join(parts)}
</svg>
"""
    write_svg("dark/stack.svg", svg)


def build_cta() -> None:
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 128" width="1200" height="128" role="img" aria-label="Contato no LinkedIn">
  <defs>
    <linearGradient id="ctaBg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0d1117"/>
      <stop offset="68%" stop-color="#121722"/>
      <stop offset="100%" stop-color="#1d121a"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="1199" height="127" rx="16" fill="url(#ctaBg)" stroke="#242c3c" stroke-width="1"/>
  <text x="44" y="46" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{ACCENT_SOFT}" letter-spacing="1.4">CONTATO // NETWORKING</text>
  <text x="44" y="81" font-family="{SANS}" font-size="24" font-weight="800" fill="#f8fafc" letter-spacing="-0.5">Vamos conversar sobre Pentest, AppSec ou Cloud Security.</text>
  <text x="44" y="105" font-family="{SANS}" font-size="13.5" fill="#94a3b8">Aberto a conexões técnicas, projetos de segurança ofensiva e troca de ideias com a comunidade.</text>

  <rect x="920" y="40" width="236" height="48" rx="10" fill="{ACCENT}"/>
  <text x="1038" y="69" text-anchor="middle" font-family="{SANS}" font-size="14.5" font-weight="700" fill="#ffffff">Conectar no LinkedIn  →</text>
</svg>
"""
    write_svg("cta.svg", svg)


def main() -> None:
    showcase = [
        ("redteam", "redteam", ACCENT_SOFT),
        ("aegis", "aegis-llm", EMERALD),
        ("kuberstrike", "kuberstrike", BLUE),
        ("cloudguard", "cloudguard", AMBER),
        ("webaudit", "web-audit", EMERALD),
        ("reporter", "reporter", VIOLET),
    ]
    build_hero(showcase)
    build_cta()
    build_link_pills(DARK)
    build_now_bar(DARK)
    build_section_header(DARK, "s01.svg", "01", "Projetos & Ferramentas", "Suíte integrada em Python · todos com testes automatizados")
    build_section_header(DARK, "s02.svg", "02", "Áreas de Atuação", "Foco técnico em segurança ofensiva e engenharia defensiva")
    build_section_header(DARK, "s03.svg", "03", "Stack & Metodologias", "Ferramentas e frameworks utilizados no dia a dia")

    projects = [
        ("p-redteam.svg", "redteam", "EXPLOIT & POC", ACCENT_SOFT, "redteam-adversary-labs",
         "Labs offline com alvos vulneráveis, exploits Python (JWT kid SQLi, SSRF IMDSv1, RAG) e patch validado.",
         ["Python", "PoCs", "OWASP"], "v1.0.0"),
        ("p-aegis.svg", "aegis", "AI SECURITY", EMERALD, "aegis-llm",
         "Proxy reverso para OpenAI/Ollama com DLP (CPF/CNPJ, AWS Keys, JWT), Prompt Injection e Tool Guard.",
         ["FastAPI", "DLP", "LLM Sec"], "v1.0.1"),
        ("p-kuberstrike.svg", "kuberstrike", "KUBERNETES", BLUE, "kuberstrike",
         "Mapeamento de caminhos de ataque e movimentação lateral em K8s (live ou GitOps) com grafo HTML e SARIF.",
         ["NetworkX", "RBAC", "SARIF"], "v1.0.1"),
        ("p-cloudguard.svg", "cloudguard", "AWS IAM", AMBER, "cloudguard-iam",
         "Auditor de escalação de privilégio (19 vetores) e blast radius em AWS IAM via conta live ou Terraform.",
         ["boto3", "IAM", "Terraform"], "v1.0.1"),
        ("p-webaudit.svg", "webaudit", "WEB & API", EMERALD, "web-audit",
         "Auditor não-invasivo de postura HTTP/TLS (headers, cookies, CORS, stack e superfície) com nota A+ a F.",
         ["HTTP/TLS", "CORS", "CLI"], "v1.0.1"),
        ("p-reporter.svg", "reporter", "REPORTING", VIOLET, "pentest-reporter",
         "Motor de relatórios HTML autocontidos (dark/light) com reteste, matriz de segmentação e roadmap.",
         ["Jinja2", "YAML", "CVSS"], "v2.0.1"),
    ]

    focus_areas = [
        ("f-pentest.svg", "01 / PENTEST & APPSEC", "Web, APIs & Infraestrutura",
         "Análise de falhas de autenticação, controle de acesso, lógica de negócio, SSRF, injeções e postura HTTP/TLS.", ACCENT_SOFT),
        ("f-cloud.svg", "02 / CLOUD & CONTAINERS", "AWS, Azure & Kubernetes",
         "Auditoria de IAM, escalação de privilégio, segmentação de rede, escape de containers e revisão em IaC.", BLUE),
        ("f-ai.svg", "03 / AI & AUTOMAÇÃO", "LLM Security & Ferramentas",
         "Guardrails contra Prompt Injection e vazamento de dados, além de scripts Python para recon e relatórios.", EMERALD),
    ]

    for p in projects:
        build_project_card(DARK, *p)
    for f in focus_areas:
        build_focus_card(DARK, *f)
    build_stack_card(DARK)

    print("Banner com foto na neve + 6 ícones cartoon gerados e validados com sucesso!")


if __name__ == "__main__":
    main()
