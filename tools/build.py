"""Gera os componentes gráficos SVG (dark + light) do perfil GitHub FonsecR.

Inspirado em design systems editoriais minimalistas, adaptado para Cybersec / Pentest.
Execução: python tools/build.py
"""

from __future__ import annotations

import os
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Consolas, monospace"

ACCENT = "#e11d48"       # Red Team crimson editorial
ACCENT_SOFT = "#fb7185"
EMERALD = "#10b981"      # SecOps / verified status
BLUE = "#38bdf8"         # Cloud / K8s accent
AMBER = "#f59e0b"        # AWS accent
VIOLET = "#8b5cf6"       # Reporting accent

THEMES = {
    "dark": {
        "bg": "#0b0c10",
        "card": "#11131a",
        "card_hover": "#161923",
        "border": "#222634",
        "border_strong": "#2d3345",
        "text": "#f3f4f6",
        "muted": "#94a3b8",
        "subtle": "#64748b",
        "chip_bg": "#181b25",
        "chip_border": "#262b3b",
        "chip_text": "#cbd5e1",
        "badge_bg": "#1e1218",
        "badge_border": "#4c1d2e",
        "divider": "#1e2230",
    },
    "light": {
        "bg": "#f8fafc",
        "card": "#ffffff",
        "card_hover": "#f1f5f9",
        "border": "#e2e8f0",
        "border_strong": "#cbd5e1",
        "text": "#0f172a",
        "muted": "#475569",
        "subtle": "#64748b",
        "chip_bg": "#f1f5f9",
        "chip_border": "#e2e8f0",
        "chip_text": "#334155",
        "badge_bg": "#fff1f2",
        "badge_border": "#fecdd3",
        "divider": "#e2e8f0",
    },
}


def write_svg(rel_path: str, content: str) -> None:
    dest = OUT / rel_path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content.strip() + "\n", encoding="utf-8")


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


def build_hero() -> None:
    """Banner editorial escuro (compartilhado entre light e dark, como no victor-studios)."""
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-label="Renato Fonseca — Segurança Ofensiva, Pentest, AppSec e Cloud Security">
  <defs>
    <linearGradient id="heroBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b0c10"/>
      <stop offset="65%" stop-color="#11131b"/>
      <stop offset="100%" stop-color="#17111a"/>
    </linearGradient>
    <radialGradient id="crimsonGlow" cx="88%" cy="18%" r="48%">
      <stop offset="0%" stop-color="{ACCENT}" stop-opacity="0.22"/>
      <stop offset="60%" stop-color="{ACCENT}" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="{ACCENT}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="fineGrid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#ffffff" stroke-opacity="0.028" stroke-width="1"/>
    </pattern>
  </defs>

  <rect x="0.5" y="0.5" width="1199" height="319" rx="18" fill="url(#heroBg)" stroke="#232736" stroke-width="1"/>
  <rect x="1" y="1" width="1198" height="318" rx="18" fill="url(#fineGrid)"/>
  <rect x="1" y="1" width="1198" height="318" rx="18" fill="url(#crimsonGlow)"/>

  <!-- Top editorial bar -->
  <circle cx="52" cy="48" r="4.5" fill="{EMERALD}"/>
  <text x="68" y="52.5" font-family="{MONO}" font-size="12.5" font-weight="600" fill="#cbd5e1" letter-spacing="1.4">RENATO FONSECA  ·  @FONSECR</text>

  <rect x="938" y="32" width="214" height="30" rx="15" fill="#181219" stroke="#4c1d2e" stroke-width="1"/>
  <circle cx="956" cy="47" r="3.5" fill="{ACCENT}"/>
  <text x="968" y="51.5" font-family="{MONO}" font-size="11.5" font-weight="600" fill="#fda4af" letter-spacing="0.8">SÃO PAULO · OFFENSIVE SEC</text>

  <!-- Main headline -->
  <text x="48" y="132" font-family="{SANS}" font-size="44" font-weight="800" fill="#f8fafc" letter-spacing="-1.2">Segurança Ofensiva, AppSec</text>
  <text x="48" y="182" font-family="{SANS}" font-size="44" font-weight="800" fill="#f8fafc" letter-spacing="-1.2">e Auditoria em <tspan fill="{ACCENT_SOFT}">Cloud &amp; IA.</tspan></text>

  <!-- Subtitle -->
  <text x="48" y="220" font-family="{SANS}" font-size="17" font-weight="400" fill="#94a3b8">Pentest em Web, APIs, AWS e Kubernetes — construindo ferramentas em Python que conectam</text>
  <text x="48" y="244" font-family="{SANS}" font-size="17" font-weight="400" fill="#94a3b8">exploração técnica, análise de causa-raiz e relatórios executivos prontos para entrega.</text>

  <!-- Bottom divider + 3 grounded telemetry stats -->
  <line x1="48" y1="268" x2="1152" y2="268" stroke="#222634" stroke-width="1"/>

  <text x="48" y="297" font-family="{MONO}" font-size="12" font-weight="600" fill="#64748b">FORMAÇÃO</text>
  <text x="132" y="297" font-family="{SANS}" font-size="13.5" font-weight="600" fill="#e2e8f0">Defesa Cibernética + Ciência da Computação</text>

  <text x="510" y="297" font-family="{MONO}" font-size="12" font-weight="600" fill="#64748b">FOCO</text>
  <text x="562" y="297" font-family="{SANS}" font-size="13.5" font-weight="600" fill="#e2e8f0">Pentest · Red Team · Cloud/K8s · LLM Sec</text>

  <text x="935" y="297" font-family="{MONO}" font-size="12" font-weight="600" fill="#64748b">TOOLKIT</text>
  <text x="1006" y="297" font-family="{SANS}" font-size="13.5" font-weight="600" fill="#f8fafc">6 projetos em Python</text>
</svg>
"""
    write_svg("hero.svg", svg)


def build_link_pills(theme_name: str, t: dict) -> None:
    """Pílulas minimalistas de navegação / contato."""
    links = [
        ("l-linkedin.svg", "LinkedIn", "M4 3a1 1 0 1 1 0 2 1 1 0 0 1 0-2zm-1 4h2v7H3V7zm4 0h2v1c.4-.7 1.2-1.2 2.2-1.2 1.8 0 2.8 1.2 2.8 3.2V14h-2v-3.5c0-1-.4-1.7-1.4-1.7-.9 0-1.6.6-1.6 1.7V14H7V7z", 122),
        ("l-repos.svg", "Repositórios", "M3 3h10v10H3V3zm2 2v6h6V5H5z", 142),
        ("l-pocs.svg", "PoCs & Labs", "M8 2l5.5 3v6L8 14l-5.5-3V5L8 2zm0 2.3L4.5 6.2v3.6L8 11.7l3.5-1.9V6.2L8 4.3z", 136),
        ("l-reporter.svg", "Pentest Reporter", "M4 2h6l3 3v9H4V2zm5 1.5V6h2.5L9 3.5zM6 8h5v1.2H6V8zm0 2.5h5v1.2H6v-1.2z", 162),
    ]
    for fname, label, icon_path, width in links:
        svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 36" width="{width}" height="36" role="img" aria-label="{escape(label)}">
  <rect x="0.5" y="0.5" width="{width - 1}" height="35" rx="18" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <g transform="translate(14, 10)" fill="{ACCENT}">
    <path d="{icon_path}"/>
  </g>
  <text x="38" y="22.5" font-family="{SANS}" font-size="13" font-weight="600" fill="{t['text']}">{escape(label)}</text>
</svg>
"""
        write_svg(f"{theme_name}/{fname}", svg)


def build_now_bar(theme_name: str, t: dict) -> None:
    """Faixa editorial horizontal de status atual."""
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 54" width="1200" height="54" role="img" aria-label="Atualmente trabalhando em automação de pentest, cloud security e pesquisa ofensiva">
  <rect x="0.5" y="0.5" width="1199" height="53" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="16" y="14" width="64" height="26" rx="13" fill="{t['badge_bg']}" stroke="{t['badge_border']}" stroke-width="1"/>
  <circle cx="30" cy="27" r="3.5" fill="{ACCENT}"/>
  <text x="41" y="31" font-family="{MONO}" font-size="11" font-weight="700" fill="{ACCENT}">AGORA</text>
  <text x="96" y="31.5" font-family="{SANS}" font-size="14.5" font-weight="500" fill="{t['text']}">
    Expandindo laboratórios práticos de exploração em <tspan font-weight="700">Web/API, AWS IAM, Kubernetes e LLMs</tspan> · Integrando todo o toolkit ao <tspan font-family="{MONO}" font-size="13.5" fill="{ACCENT}">pentest-reporter</tspan>.
  </text>
</svg>
"""
    write_svg(f"{theme_name}/now.svg", svg)


def build_section_header(theme_name: str, t: dict, fname: str, num: str, title: str, subtitle: str) -> None:
    """Cabeçalho de seção numerado estilo editorial (01 · Projetos)."""
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 56" width="1200" height="56" role="img" aria-label="{escape(title)}">
  <text x="2" y="24" font-family="{MONO}" font-size="12" font-weight="700" fill="{ACCENT}" letter-spacing="1.5">{num} //</text>
  <text x="48" y="26" font-family="{SANS}" font-size="22" font-weight="800" fill="{t['text']}" letter-spacing="-0.4">{escape(title)}</text>
  <text x="1198" y="25" text-anchor="end" font-family="{SANS}" font-size="13.5" font-weight="500" fill="{t['muted']}">{escape(subtitle)}</text>
  <line x1="0" y1="44" x2="1200" y2="44" stroke="{t['divider']}" stroke-width="1"/>
</svg>
"""
    write_svg(f"{theme_name}/{fname}", svg)


def build_project_card(
    theme_name: str,
    t: dict,
    fname: str,
    tag: str,
    tag_color: str,
    title: str,
    desc: str,
    chips: list[str],
    meta: str,
) -> None:
    """Card editorial 388x212 para grid de 3 colunas."""
    lines = wrap_text(desc, 43)[:3]
    desc_svg = "\n".join(
        f'  <text x="24" y="{104 + i * 21}" font-family="{SANS}" font-size="13.5" font-weight="400" fill="{t["muted"]}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )

    chip_parts = []
    cx = 24
    for ch in chips[:3]:
        cw = max(56, len(ch) * 7.6 + 22)
        chip_parts.append(
            f'  <rect x="{cx}" y="164" width="{cw:.0f}" height="24" rx="6" fill="{t["chip_bg"]}" stroke="{t["chip_border"]}" stroke-width="1"/>'
            f'\n  <text x="{cx + cw / 2:.1f}" y="180" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="600" fill="{t["chip_text"]}">{escape(ch)}</text>'
        )
        cx += cw + 8
    chips_svg = "\n".join(chip_parts)

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 388 210" width="388" height="210" role="img" aria-label="{escape(title)}: {escape(desc)}">
  <rect x="0.5" y="0.5" width="387" height="209" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <rect x="0.5" y="0.5" width="387" height="3.5" rx="2" fill="{tag_color}" opacity="0.85"/>

  <!-- Category tag + meta -->
  <circle cx="28" cy="30" r="3.5" fill="{tag_color}"/>
  <text x="40" y="34" font-family="{MONO}" font-size="11" font-weight="700" fill="{tag_color}" letter-spacing="0.8">{escape(tag)}</text>
  <text x="364" y="34" text-anchor="end" font-family="{MONO}" font-size="11" font-weight="500" fill="{t['subtle']}">{escape(meta)}</text>

  <!-- Title -->
  <text x="24" y="72" font-family="{SANS}" font-size="21" font-weight="800" fill="{t['text']}" letter-spacing="-0.4">{escape(title)}</text>

  <!-- Description -->
{desc_svg}

  <!-- Chips -->
{chips_svg}
</svg>
"""
    write_svg(f"{theme_name}/{fname}", svg)


def build_focus_card(
    theme_name: str,
    t: dict,
    fname: str,
    num: str,
    title: str,
    desc: str,
    accent: str,
) -> None:
    """Card compacto 388x142 para áreas de atuação."""
    lines = wrap_text(desc, 44)[:3]
    desc_svg = "\n".join(
        f'  <text x="24" y="{82 + i * 19}" font-family="{SANS}" font-size="13" font-weight="400" fill="{t["muted"]}">{escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 388 146" width="388" height="146" role="img" aria-label="{escape(title)}">
  <rect x="0.5" y="0.5" width="387" height="145" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="24" y="32" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{accent}" letter-spacing="1.2">{num}</text>
  <text x="24" y="58" font-family="{SANS}" font-size="17.5" font-weight="700" fill="{t['text']}" letter-spacing="-0.3">{escape(title)}</text>
{desc_svg}
</svg>
"""
    write_svg(f"{theme_name}/{fname}", svg)


def build_stack_card(theme_name: str, t: dict) -> None:
    """Painel limpo com stack técnica organizada em 3 linhas."""
    rows = [
        ("OFENSIVA", ["Kali Linux", "Burp Suite", "OWASP ZAP", "Nmap", "Metasploit", "Wireshark", "Nessus", "Postman", "OSINT"]),
        ("CLOUD & DEV", ["Python", "Bash", "SQL", "AWS", "Azure", "Kubernetes", "Docker", "Terraform", "Pytest", "SARIF"]),
        ("PADRÕES", ["OWASP Top 10", "OWASP API Top 10", "OWASP LLM Top 10", "PCI DSS", "ISO 27001", "LGPD"]),
    ]
    parts = [
        f'<rect x="0.5" y="0.5" width="1199" height="169" rx="14" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1"/>'
    ]
    y = 40
    for label, items in rows:
        parts.append(
            f'<text x="26" y="{y + 5}" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{t["subtle"]}" letter-spacing="1">{label}</text>'
        )
        cx = 150
        for item in items:
            cw = max(62, len(item) * 7.8 + 24)
            parts.append(
                f'<rect x="{cx}" y="{y - 14}" width="{cw:.0f}" height="28" rx="7" fill="{t["chip_bg"]}" stroke="{t["chip_border"]}" stroke-width="1"/>'
                f'<text x="{cx + cw / 2:.1f}" y="{y + 4}" text-anchor="middle" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{t["chip_text"]}">{escape(item)}</text>'
            )
            cx += cw + 9
        y += 46

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 170" width="1200" height="170" role="img" aria-label="Stack técnica em Cybersegurança">
  {"".join(parts)}
</svg>
"""
    write_svg(f"{theme_name}/stack.svg", svg)


def build_cta() -> None:
    """Rodapé editorial escuro com chamada limpa para o LinkedIn."""
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 128" width="1200" height="128" role="img" aria-label="Vamos conversar sobre Segurança Ofensiva e AppSec no LinkedIn">
  <defs>
    <linearGradient id="ctaBg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0b0c10"/>
      <stop offset="70%" stop-color="#12141c"/>
      <stop offset="100%" stop-color="#1b1118"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="1199" height="127" rx="16" fill="url(#ctaBg)" stroke="#232736" stroke-width="1"/>
  <text x="44" y="48" font-family="{MONO}" font-size="11.5" font-weight="700" fill="{ACCENT_SOFT}" letter-spacing="1.4">CONTATO // NETWORKING</text>
  <text x="44" y="84" font-family="{SANS}" font-size="25" font-weight="800" fill="#f8fafc" letter-spacing="-0.5">Vamos conversar sobre Pentest, AppSec ou Cloud Security.</text>
  <text x="44" y="106" font-family="{SANS}" font-size="13.5" fill="#94a3b8">Aberto a conexões técnicas, projetos de segurança ofensiva e troca de ideias com a comunidade.</text>

  <rect x="932" y="40" width="224" height="48" rx="10" fill="{ACCENT}"/>
  <text x="1044" y="69" text-anchor="middle" font-family="{SANS}" font-size="14.5" font-weight="700" fill="#ffffff">Conectar no LinkedIn  →</text>
</svg>
"""
    write_svg("cta.svg", svg)


def main() -> None:
    build_hero()
    build_cta()

    projects = [
        ("p-redteam.svg", "EXPLOIT & POC", ACCENT, "redteam-adversary-labs",
         "Laboratórios offline com alvos vulneráveis, exploits em Python (JWT kid SQLi, SSRF IMDSv1, RAG) e validação de patch.",
         ["Python", "PoCs", "OWASP"], "v1.0.0"),
        ("p-aegis.svg", "AI SECURITY", EMERALD, "aegis-llm",
         "Proxy reverso para OpenAI/Ollama com DLP (CPF/CNPJ, AWS Keys, JWT), detecção de Prompt Injection e Tool Guard.",
         ["FastAPI", "DLP", "LLM Sec"], "v1.0.1"),
        ("p-kuberstrike.svg", "KUBERNETES", BLUE, "kuberstrike",
         "Mapeamento de caminhos de ataque e movimentação lateral em K8s (live ou GitOps) com grafo HTML e patches YAML.",
         ["NetworkX", "RBAC", "SARIF"], "v1.0.1"),
        ("p-cloudguard.svg", "AWS IAM", AMBER, "cloudguard-iam",
         "Auditor de escalação de privilégio (19 vetores) e blast radius em AWS IAM via conta live, LocalStack ou Terraform.",
         ["boto3", "IAM", "Terraform"], "v1.0.1"),
        ("p-webaudit.svg", "WEB & API", EMERALD, "web-audit",
         "Auditor não-invasivo de postura HTTP/TLS (headers, cookies, CORS, stack e superfície) com nota A+ a F.",
         ["HTTP/TLS", "CORS", "CLI"], "v1.0.1"),
        ("p-reporter.svg", "REPORTING", VIOLET, "pentest-reporter",
         "Motor central de relatórios HTML autocontidos (dark/light) com reteste, matriz de segmentação e roadmap.",
         ["Jinja2", "YAML", "CVSS"], "v2.0.1"),
    ]

    focus_areas = [
        ("f-pentest.svg", "01 / PENTEST & APPSEC", "Web, APIs & Infraestrutura",
         "Avaliação de falhas de autenticação, controle de acesso, lógica de negócio, SSRF, injeções e postura HTTP/TLS.", ACCENT),
        ("f-cloud.svg", "02 / CLOUD & CONTAINERS", "AWS, Azure & Kubernetes",
         "Auditoria de IAM, escalação de privilégio, segmentação de rede, escape de containers e revisão Shift-Left em IaC.", BLUE),
        ("f-ai.svg", "03 / AI & AUTOMAÇÃO", "LLM Security & Ferramentas",
         "Guardrails contra Prompt Injection e vazamento de dados, além de scripts Python para acelerar recon e relatórios.", EMERALD),
    ]

    for theme_name, theme in THEMES.items():
        build_link_pills(theme_name, theme)
        build_now_bar(theme_name, theme)
        build_section_header(theme_name, theme, "s01.svg", "01", "Projetos & Ferramentas", "Suite integrada em Python · todos com testes automatizados")
        build_section_header(theme_name, theme, "s02.svg", "02", "Áreas de Atuação", "Foco técnico em segurança ofensiva e engenharia defensiva")
        build_section_header(theme_name, theme, "s03.svg", "03", "Stack & Metodologias", "Ferramentas e frameworks utilizados no dia a dia")

        for p in projects:
            build_project_card(theme_name, theme, *p)
        for f in focus_areas:
            build_focus_card(theme_name, theme, *f)
        build_stack_card(theme_name, theme)

    print("SVGs gerados com sucesso em assets/ (dark + light).")


if __name__ == "__main__":
    main()
