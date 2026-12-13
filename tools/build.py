"""Gera os componentes gráficos SVG do perfil FonsecR alinhados à atuação real em Pentest, Segmentação e Conformidade.

Execução: python tools/build.py
"""

from __future__ import annotations

import base64
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
OUT = ROOT / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Consolas, monospace"

ACCENT = "#e11d48"
ACCENT_SOFT = "#fb7185"
EMERALD = "#10b981"
BLUE = "#38bdf8"
VIOLET = "#a78bfa"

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


def vector_icon_symbol(icon_key: str, color: str, sym_id: str) -> str:
    uri = img_data_uri(TOOLS / "icons" / f"{icon_key}.jpg", "image/jpeg")
    cid = f"clip-{sym_id}"
    return f"""    <clipPath id="{cid}">
      <rect x="2" y="2" width="116" height="116" rx="20"/>
    </clipPath>
    <symbol id="{sym_id}" viewBox="0 0 120 120">
      <image href="{uri}" x="2" y="2" width="116" height="116" clip-path="url(#{cid})" preserveAspectRatio="xMidYMid slice"/>
      <rect x="1.5" y="1.5" width="117" height="117" rx="20.5" fill="none" stroke="{color}" stroke-opacity="0.65" stroke-width="1.8"/>
    </symbol>"""


def build_hero() -> None:
    snow_uri = img_data_uri(TOOLS / "hero-bg.jpg", "image/jpeg")
    pillars = [
        ("PENTEST BLACK-BOX", "Web, APIs, Redes & Mobile", ACCENT_SOFT),
        ("SEGMENTAÇÃO & CLOUD", "Postura em AWS, Azure & On-Prem", BLUE),
        ("AUDITORIA TÉCNICA", "PCI DSS, ISO 27001 & Code Review", EMERALD),
    ]
    pillar_cards = []
    px = 48
    for tag, val, col in pillars:
        pillar_cards.append(
            f'    <rect x="{px}" y="254" width="224" height="92" rx="12" fill="#121722" fill-opacity="0.92" stroke="#263144" stroke-width="1"/>\n'
            f'    <rect x="{px + 1}" y="254.5" width="222" height="3" rx="1.5" fill="{col}" opacity="0.9"/>\n'
            f'    <circle cx="{px + 18}" cy="278" r="3.2" fill="{col}"/>\n'
            f'    <text x="{px + 28}" y="282" font-family="{MONO}" font-size="10.2" font-weight="700" fill="{col}" letter-spacing="0.7">{escape(tag)}</text>\n'
            f'    <text x="{px + 16}" y="314" font-family="{SANS}" font-size="13.2" font-weight="700" fill="#f1f5f9">{escape(val)}</text>'
        )
        px += 238

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 390" width="1200" height="390" role="img" aria-label="Renato Fonseca - Seguranca da Informacao, Pentest Black-Box, Testes de Segmentacao e Conformidade">
  <defs>
    <clipPath id="heroFrame">
      <rect x="0.5" y="0.5" width="1199" height="389" rx="18"/>
    </clipPath>
    <linearGradient id="baseBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b0e14"/>
      <stop offset="60%" stop-color="#101520"/>
      <stop offset="100%" stop-color="#14111a"/>
    </linearGradient>
    <linearGradient id="photoFadeX" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0b0e14" stop-opacity="1"/>
      <stop offset="44%" stop-color="#0b0e14" stop-opacity="1"/>
      <stop offset="58%" stop-color="#0b0e14" stop-opacity="0.88"/>
      <stop offset="72%" stop-color="#0b0e14" stop-opacity="0.48"/>
      <stop offset="88%" stop-color="#0b0e14" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#0b0e14" stop-opacity="0.35"/>
    </linearGradient>
    <linearGradient id="photoFadeY" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0b0e14" stop-opacity="0.45"/>
      <stop offset="25%" stop-color="#0b0e14" stop-opacity="0.08"/>
      <stop offset="70%" stop-color="#0b0e14" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="#0b0e14" stop-opacity="0.94"/>
    </linearGradient>
    <radialGradient id="crimsonAccent" cx="84%" cy="18%" r="48%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0.22"/>
      <stop offset="60%" stop-color="{ACCENT}" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="fineGrid" width="38" height="38" patternUnits="userSpaceOnUse">
      <path d="M 38 0 L 0 0 0 38" fill="none" stroke="#ffffff" stroke-opacity="0.028" stroke-width="1"/>
    </pattern>
  </defs>

  <g clip-path="url(#heroFrame)">
    <rect x="0" y="0" width="1200" height="390" fill="url(#baseBg)"/>
    <image href="{snow_uri}" x="480" y="0" width="720" height="390" preserveAspectRatio="xMidYMid slice" opacity="0.82"/>
    <rect x="0" y="0" width="1200" height="390" fill="url(#photoFadeX)"/>
    <rect x="0" y="0" width="1200" height="390" fill="url(#photoFadeY)"/>
    <rect x="0" y="0" width="1200" height="390" fill="url(#fineGrid)"/>
    <rect x="0" y="0" width="1200" height="390" fill="url(#crimsonAccent)"/>

    <circle cx="54" cy="42" r="4.5" fill="{EMERALD}"/>
    <text x="70" y="46.5" font-family="{MONO}" font-size="12.5" font-weight="700" fill="#e2e8f0" letter-spacing="1.2">RENATO FONSECA  ·  @FONSECR</text>

    <rect x="910" y="26" width="242" height="30" rx="15" fill="#171018" fill-opacity="0.88" stroke="#571d32" stroke-width="1"/>
    <circle cx="928" cy="41" r="3.5" fill="{ACCENT}"/>
    <text x="940" y="45.5" font-family="{MONO}" font-size="11.2" font-weight="700" fill="#fda4af" letter-spacing="0.7">SÃO PAULO · INFOSEC &amp; PENTEST</text>

    <text x="48" y="106" font-family="{SANS}" font-size="37" font-weight="800" fill="#f8fafc" letter-spacing="-1.0">Pentest Black-Box, Web &amp; API</text>
    <text x="48" y="149" font-family="{SANS}" font-size="37" font-weight="800" fill="#f8fafc" letter-spacing="-1.0">e Auditoria de <tspan fill="{ACCENT_SOFT}">Segmentação &amp; Cloud.</tspan></text>

    <text x="48" y="185" font-family="{SANS}" font-size="15" font-weight="400" fill="#cbd5e1">Testes de intrusão externos e internos, Code Review de segurança e identificação</text>
    <text x="48" y="207" font-family="{SANS}" font-size="15" font-weight="400" fill="#94a3b8">de más configurações em AWS, Azure e redes frente a PCI DSS e ISO 27001.</text>

    <text x="48" y="238" font-family="{MONO}" font-size="10.8" font-weight="700" fill="#64748b" letter-spacing="1.4">FRENTES PRÁTICAS // VIVÊNCIA EM CONSULTORIA (+100 PENTESTS · +50 TESTES DE SEGMENTAÇÃO)</text>

{chr(10).join(pillar_cards)}

    <text x="1152" y="364" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="600" fill="#cbd5e1" opacity="0.85">DEFESA CIBERNÉTICA (FIAP) · CIÊNCIA DA COMPUTAÇÃO (UAM)</text>
  </g>

  <rect x="0.5" y="0.5" width="1199" height="389" rx="18" fill="none" stroke="#263042" stroke-width="1"/>
</svg>
"""
    write_svg("hero.svg", svg)


def build_link_pills(t: dict) -> None:
    links = [
        ("l-linkedin.svg", "LinkedIn", "M4 3a1 1 0 1 1 0 2 1 1 0 0 1 0-2zm-1 4h2v7H3V7zm4 0h2v1c.4-.7 1.2-1.2 2.2-1.2 1.8 0 2.8 1.2 2.8 3.2V14h-2v-3.5c0-1-.4-1.7-1.4-1.7-.9 0-1.6.6-1.6 1.7V14H7V7z", 128),
        ("l-repos.svg", "Repositórios", "M3 3h10v10H3V3zm2 2v6h6V5H5z", 156),
        ("l-pocs.svg", "Web Audit", "M8 2l5.5 3v6L8 14l-5.5-3V5L8 2zm0 2.3L4.5 6.2v3.6L8 11.7l3.5-1.9V6.2L8 4.3z", 142),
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
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 54" width="1200" height="54" role="img" aria-label="Foco atual">
  <rect x="0.5" y="0.5" width="1199" height="53" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="16" y="14" width="68" height="26" rx="13" fill="{t['badge_bg']}" stroke="{t['badge_border']}" stroke-width="1"/>
  <circle cx="30" cy="27" r="3.5" fill="{ACCENT}"/>
  <text x="41" y="31" font-family="{MONO}" font-size="11" font-weight="700" fill="{ACCENT_SOFT}">FOCO</text>
  <text x="100" y="31.5" font-family="{SANS}" font-size="14" font-weight="500" fill="{t['text']}">
    Atuação em <tspan font-weight="700">Pentest Black-Box (Web, API &amp; Redes), Code Review</tspan> e validação de postura/segmentação em <tspan font-weight="700">AWS &amp; Azure (PCI DSS / ISO 27001)</tspan>.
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


def build_wide_project_card(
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
    sym_def = vector_icon_symbol(icon_key, tag_color, "cardIcon")
    lines = wrap_text(desc, 66)[:2]
    desc_svg = "\n".join(
        f'  <text x="26" y="{118 + i * 21}" font-family="{SANS}" font-size="13.6" font-weight="400" fill="{t["muted"]}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )

    chip_parts = []
    cx = 26
    for ch in chips[:4]:
        cw = max(64, len(ch) * 8.2 + 24)
        chip_parts.append(
            f'  <rect x="{cx:.0f}" y="168" width="{cw:.0f}" height="24" rx="6" fill="{t["chip_bg"]}" stroke="{t["chip_border"]}" stroke-width="1"/>'
            f'\n  <text x="{cx + cw / 2:.1f}" y="184" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="600" fill="{t["chip_text"]}">{escape(ch)}</text>'
        )
        cx += cw + 8
    chips_svg = "\n".join(chip_parts)

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 588 212" width="588" height="212" role="img" aria-label="{escape(title)}">
  <defs>
{sym_def}
  </defs>

  <rect x="0.5" y="0.5" width="587" height="211" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="1" y="1" width="586" height="3.5" rx="2" fill="{tag_color}" opacity="0.9"/>

  <use href="#cardIcon" x="26" y="22" width="64" height="64"/>

  <circle cx="108" cy="36" r="3.2" fill="{tag_color}"/>
  <text x="118" y="40" font-family="{MONO}" font-size="10.8" font-weight="700" fill="{tag_color}" letter-spacing="0.8">{escape(tag)}</text>
  <text x="562" y="40" text-anchor="end" font-family="{MONO}" font-size="10.8" font-weight="500" fill="{t['subtle']}">{escape(meta)}</text>

  <text x="104" y="70" font-family="{SANS}" font-size="20" font-weight="800" fill="{t['text']}" letter-spacing="-0.4">{escape(title)}</text>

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
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 388 156" width="388" height="156" role="img" aria-label="{escape(title)}">
  <rect x="0.5" y="0.5" width="387" height="155" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="24" y="34" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{accent}" letter-spacing="1.1">{escape(num)}</text>
  <text x="24" y="60" font-family="{SANS}" font-size="17.5" font-weight="700" fill="{t['text']}" letter-spacing="-0.3">{escape(title)}</text>
{desc_svg}
</svg>
"""
    write_svg(f"dark/{fname}", svg)


def build_stack_card(t: dict) -> None:
    rows = [
        ("PENTEST & RECON", ["Kali Linux", "Burp Suite", "OWASP ZAP", "Nmap", "SQLMap", "ffuf", "Metasploit", "Postman", "GoPhish", "OSINT"]),
        ("AUDITORIA & REDE", ["Nessus / Tenable", "OpenVAS", "Wireshark", "Segmentação", "AWS (Postura)", "Azure (Postura)", "Code Review"]),
        ("CONFORMIDADE", ["OWASP Top 10", "OWASP API Top 10", "PCI DSS", "ISO 27001", "CVSS", "Relatórios & Retestes"]),
    ]
    parts = [
        f'<rect x="0.5" y="0.5" width="1199" height="173" rx="14" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1"/>'
    ]
    y = 42
    for label, items in rows:
        parts.append(
            f'<text x="26" y="{y + 4}" font-family="{MONO}" font-size="11.2" font-weight="700" fill="{t["subtle"]}" letter-spacing="0.8">{escape(label)}</text>'
        )
        cx = 170
        for item in items:
            cw = max(62, len(item) * 7.9 + 24)
            parts.append(
                f'<rect x="{cx:.0f}" y="{y - 14}" width="{cw:.0f}" height="28" rx="7" fill="{t["chip_bg"]}" stroke="{t["chip_border"]}" stroke-width="1"/>'
                f'<text x="{cx + cw / 2:.1f}" y="{y + 4}" text-anchor="middle" font-family="{SANS}" font-size="12.2" font-weight="600" fill="{t["chip_text"]}">{escape(item)}</text>'
            )
            cx += cw + 8
        y += 46

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 174" width="1200" height="174" role="img" aria-label="Ferramentas e frameworks em Seguranca da Informacao">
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
  <text x="44" y="81" font-family="{SANS}" font-size="23.5" font-weight="800" fill="#f8fafc" letter-spacing="-0.5">Vamos conversar sobre Pentest, Segurança Ofensiva ou Conformidade.</text>
  <text x="44" y="105" font-family="{SANS}" font-size="13.5" fill="#94a3b8">Experiência prática em Pentest Black-Box, testes de segmentação (AWS/Azure) e auditorias PCI DSS &amp; ISO 27001.</text>

  <rect x="920" y="40" width="236" height="48" rx="10" fill="{ACCENT}"/>
  <text x="1038" y="69" text-anchor="middle" font-family="{SANS}" font-size="14.5" font-weight="700" fill="#ffffff">Conectar no LinkedIn  →</text>
</svg>
"""
    write_svg("cta.svg", svg)


def main() -> None:
    build_hero()
    build_cta()
    build_link_pills(DARK)
    build_now_bar(DARK)
    build_section_header(DARK, "s01.svg", "01", "Áreas de Atuação", "Vivência prática em consultoria de auditoria e segurança ofensiva")
    build_section_header(DARK, "s02.svg", "02", "Utilitários de Apoio", "Automação prática para triagem HTTP/TLS e relatórios de pentest")
    build_section_header(DARK, "s03.svg", "03", "Ferramentas & Frameworks", "Arsenal utilizado em testes de intrusão, segmentação e auditorias")

    build_wide_project_card(
        DARK,
        "p-webaudit.svg",
        "webaudit",
        "TRIAGEM WEB & API",
        EMERALD,
        "web-audit",
        "Utilitário não-invasivo de apoio a testes black-box para checagem rápida de postura HTTP/TLS (headers, cookies, CORS e stack).",
        ["HTTP/TLS", "Headers", "CORS", "CLI"],
        "Apoio a Pentest",
    )
    build_wide_project_card(
        DARK,
        "p-reporter.svg",
        "reporter",
        "DOCUMENTAÇÃO & RETESTE",
        VIOLET,
        "pentest-reporter",
        "Gerador de relatórios HTML padronizados de pentest a partir de YAML/JSON, com severidade CVSS, matriz de segmentação e reteste.",
        ["Relatórios", "CVSS", "Segmentação", "HTML"],
        "Apoio a Auditoria",
    )

    focus_areas = [
        ("f-pentest.svg", "01 / PENTEST BLACK-BOX", "Web, APIs, Redes & Mobile",
         "Testes de intrusão às cegas e internos/externos, validação manual (IDOR/BOLA, auth, tokens), OSINT e Code Review.", ACCENT_SOFT),
        ("f-cloud.svg", "02 / SEGMENTAÇÃO & CLOUD", "On-Premises, AWS & Azure",
         "Validação de isolamento de rede e busca por más configurações frente a controles da ISO 27001 e PCI DSS.", BLUE),
        ("f-ai.svg", "03 / AUDITORIA & ENTREGA", "PCI DSS, ISO 27001 & Clientes",
         "Alinhamento de escopo/RoE, consolidação de evidências, relatórios técnicos/executivos (CVSS) e retestes.", EMERALD),
    ]

    for f in focus_areas:
        build_focus_card(DARK, *f)
    build_stack_card(DARK)

    print("SVGs atualizados e validados com sucesso!")


if __name__ == "__main__":
    main()
