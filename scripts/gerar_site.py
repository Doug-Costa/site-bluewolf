#!/usr/bin/env python3
"""
Gerador estatico do site Blue Wolf Physiotherapy & Recovery.
Le 'dados-clinica.json' e gera todas as paginas HTML estaticas,
JSON-LD (schema.org), sitemap.xml, robots.txt e llms.txt.
"""

from __future__ import annotations

import html
import json
import os
from datetime import date
from pathlib import Path
from urllib.parse import quote_plus

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "dados-clinica.json"
TODAY = date.today().isoformat()

IMAGE_DIMS = {
    "assets/img/wolf-postural-recovery-recepcao-e-macas-03.webp": (960, 1280),
    "assets/img/wolf-postural-recovery-recepcao-e-macas-02.webp": (960, 1280),
    "assets/img/wolf-postural-recovery-macas-de-recuperacao.webp": (960, 1280),
    "assets/img/wolf-postural-recovery-quiropraxia-granja-viana.webp": (543, 1024),
    "assets/img/wolf-postural-recovery-macas-e-espelho-motivacional.webp": (900, 1600),
    "assets/img/wolf-postural-recovery-botas-de-compressao.webp": (720, 1280),
    "assets/img/wolf-postural-recovery-sala-recuperacao-piscina-de-gelo.webp": (960, 1280),
    "assets/img/wolf-postural-recovery-piscina-de-gelo-e-plataformas.webp": (720, 1280),
    "assets/img/wolf-postural-recovery-preparacao-fisica-treino-funcional.webp": (576, 1024),
    "assets/img/wolf-postural-recovery-area-treino-rack-e-armarios.webp": (960, 1280),
    "assets/img/wolf-postural-recovery-area-treino-logo-lobo.webp": (900, 1600),
    "assets/img/logo.webp": (440, 199),
}

SVGS = {
    "whatsapp": '<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91S17.5 2 12.04 2zm5.79 14.01c-.24.68-1.42 1.3-1.97 1.38-.51.08-1.15.11-1.86-.12-.43-.14-.98-.32-1.69-.63-2.98-1.29-4.92-4.29-5.07-4.49-.15-.2-1.21-1.61-1.21-3.07 0-1.46.77-2.18 1.04-2.48.27-.3.59-.37.79-.37.2 0 .4 0 .57.01.18.01.43-.07.67.51.25.6.84 2.06.91 2.21.07.15.12.33.02.53-.1.2-.15.33-.3.5-.15.18-.31.39-.44.53-.15.15-.3.31-.13.61.17.3.77 1.27 1.65 2.06 1.13 1.01 2.09 1.32 2.39 1.47.3.15.47.13.65-.08.18-.2.74-.86.94-1.16.2-.3.4-.25.67-.15.27.1 1.73.82 2.03.97.3.15.5.22.57.35.07.13.07.75-.17 1.43z"/></svg>',
    "whatsapp_lg": '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91S17.5 2 12.04 2zm5.79 14.01c-.24.68-1.42 1.3-1.97 1.38-.51.08-1.15.11-1.86-.12-.43-.14-.98-.32-1.69-.63-2.98-1.29-4.92-4.29-5.07-4.49-.15-.2-1.21-1.61-1.21-3.07 0-1.46.77-2.18 1.04-2.48.27-.3.59-.37.79-.37.2 0 .4 0 .57.01.18.01.43-.07.67.51.25.6.84 2.06.91 2.21.07.15.12.33.02.53-.1.2-.15.33-.3.5-.15.18-.31.39-.44.53-.15.15-.3.31-.13.61.17.3.77 1.27 1.65 2.06 1.13 1.01 2.09 1.32 2.39 1.47.3.15.47.13.65-.08.18-.2.74-.86.94-1.16.2-.3.4-.25.67-.15.27.1 1.73.82 2.03.97.3.15.5.22.57.35.07.13.07.75-.17 1.43z"/></svg>',
    "phone": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>',
    "instagram": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg>',
    "map_pin": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "clock": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
    "activity": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>',
    "shield": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
    "zap": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>',
    "users": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "arrow_right": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>',
    "menu": '<svg class="icon-menu" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>',
    "close": '<svg class="icon-close" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
}


def load_config() -> dict:
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def wa_link(cfg: dict, msg: str) -> str:
    num = cfg["contato"]["whatsapp_numero"]
    return f"https://wa.me/{num}?text={quote_plus(msg)}"


def rel_url(prefix: str, target_path: str) -> str:
    """Resolve internal link cleanly for root, nested dirs, or 404."""
    clean = target_path.lstrip("/")
    if prefix == "/":
        return "/" + clean
    if clean == "":
        return prefix if prefix else "./"
    return prefix + clean


def img_tag(prefix: str, asset_path: str, alt: str, css_class: str = "", eager: bool = False) -> str:
    w, h = IMAGE_DIMS[asset_path]
    src = rel_url(prefix, asset_path)
    cls = f' class="{css_class}"' if css_class else ""
    loading = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    return f'<img src="{src}" alt="{esc(alt)}" width="{w}" height="{h}"{cls}{loading}>'


def address_line(cfg: dict) -> str:
    e = cfg["endereco"]
    cep_part = f" — CEP {e['cep']}" if e.get("cep") and not e["cep"].startswith("Confirmar") else ""
    return f"{e['logradouro']}, {e['bairro']}, {e['cidade']}/{e['estado']}{cep_part}"


def base_clinic_schema(cfg: dict) -> dict:
    dom = cfg["marca"]["dominio"].rstrip("/")
    e = cfg["endereco"]
    addr = {
        "@type": "PostalAddress",
        "streetAddress": f"{e['logradouro']} - {e['bairro']}",
        "addressLocality": e["cidade"],
        "addressRegion": e["estado"],
        "addressCountry": e["pais"],
    }
    if e.get("cep_schema"):
        addr["postalCode"] = e["cep_schema"]

    node = {
        "@context": "https://schema.org",
        "@type": ["PhysicalTherapy", "LocalBusiness"],
        "@id": f"{dom}/#clinica",
        "name": cfg["marca"]["nome_oficial"],
        "description": cfg["marca"]["descricao_curta"],
        "url": f"{dom}/",
        "telephone": cfg["contato"]["telefone_schema"],
        "image": f"{dom}/assets/img/og-image.jpg",
        "logo": f"{dom}/assets/img/logo.webp",
        "address": addr,
        "areaServed": [
            {"@type": "City", "name": "Cotia"},
            {"@type": "Place", "name": "Granja Viana"},
            {"@type": "Place", "name": "Alphaville"},
            {"@type": "City", "name": "São Paulo"},
            {"@type": "Place", "name": "Morumbi, São Paulo"},
            {"@type": "Place", "name": "Pinheiros, São Paulo"},
            {"@type": "Place", "name": "Centro, São Paulo"},
            {"@type": "Place", "name": "Freguesia do Ó, São Paulo"},
            {"@type": "Place", "name": "Tatuapé, São Paulo"},
            {"@type": "City", "name": "Vargem Grande Paulista"},
            {"@type": "City", "name": "Embu das Artes"},
            {"@type": "City", "name": "Itapevi"},
            {"@type": "City", "name": "Carapicuíba"},
            {"@type": "City", "name": "Barueri"},
            {"@type": "City", "name": "Jandira"},
            {"@type": "City", "name": "Santana de Parnaíba"},
        ],
        "medicalSpecialty": "PhysicalTherapy",
        "sameAs": [
            cfg["contato"]["instagram_url"],
            cfg["contato"]["maps_url"],
        ],
    }
    if cfg["horarios"].get("schema_opening_hours"):
        node["openingHoursSpecification"] = cfg["horarios"]["schema_opening_hours"]
    if e.get("latitude") and e.get("longitude"):
        node["geo"] = {
            "@type": "GeoCoordinates",
            "latitude": e["latitude"],
            "longitude": e["longitude"],
        }
    return node


def breadcrumb_schema(cfg: dict, crumbs: list[tuple[str, str]]) -> dict:
    dom = cfg["marca"]["dominio"].rstrip("/")
    items = []
    for i, (name, path) in enumerate(crumbs, start=1):
        items.append({
            "@type": "ListItem",
            "position": i,
            "name": name,
            "item": f"{dom}{path}",
        })
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": items,
    }


def faq_schema(faqs: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": a,
                },
            }
            for q, a in faqs
        ],
    }


def service_schema(cfg: dict, name: str, path: str, desc: str, service_type: str) -> dict:
    dom = cfg["marca"]["dominio"].rstrip("/")
    return {
        "@context": "https://schema.org",
        "@type": ["MedicalTherapy", "Service"],
        "name": name,
        "serviceType": service_type,
        "description": desc,
        "url": f"{dom}{path}",
        "provider": {
            "@type": "PhysicalTherapy",
            "@id": f"{dom}/#clinica",
            "name": cfg["marca"]["nome_oficial"],
        },
        "areaServed": [
            {"@type": "City", "name": "Cotia"},
            {"@type": "Place", "name": "Granja Viana"},
            {"@type": "Place", "name": "Alphaville"},
            {"@type": "City", "name": "São Paulo"},
            {"@type": "Place", "name": "Morumbi, São Paulo"},
            {"@type": "Place", "name": "Pinheiros, São Paulo"},
            {"@type": "Place", "name": "Centro, São Paulo"},
            {"@type": "Place", "name": "Freguesia do Ó, São Paulo"},
            {"@type": "Place", "name": "Tatuapé, São Paulo"},
            {"@type": "City", "name": "Vargem Grande Paulista"},
            {"@type": "City", "name": "Embu das Artes"},
            {"@type": "City", "name": "Itapevi"},
            {"@type": "City", "name": "Carapicuíba"},
            {"@type": "City", "name": "Barueri"},
            {"@type": "City", "name": "Jandira"},
            {"@type": "City", "name": "Santana de Parnaíba"},
        ],
    }


def render_faqs(faqs: list[tuple[str, str]]) -> str:
    items = []
    for q, a in faqs:
        items.append(
            f"""<details class="faq-item">
                    <summary>{esc(q)}</summary>
                    <div class="faq-answer"><p>{esc(a)}</p></div>
                </details>"""
        )
    return '<div class="faq-list">\n' + "\n".join(items) + "\n</div>"


def render_breadcrumbs(prefix: str, crumbs: list[tuple[str, str]]) -> str:
    parts = []
    for i, (name, path) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            parts.append(f'<li aria-current="page">{esc(name)}</li>')
        else:
            parts.append(f'<li><a href="{rel_url(prefix, path)}">{esc(name)}</a></li>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{"".join(parts)}</ol></nav>'


def render_sidebar(cfg: dict, prefix: str, wa_msg: str, current_path: str) -> str:
    links = [
        ("Fisioterapia em Cotia", "/fisioterapia/"),
        ("Quiropraxia na Granja Viana", "/quiropraxia/"),
        ("Recovery Esportivo", "/recovery/"),
        ("Preparação Física", "/preparacao-fisica/"),
        ("Equipe e CREFITO", "/equipe/"),
        ("Perguntas Frequentes", "/perguntas-frequentes/"),
        ("Como Chegar e Contato", "/contato/"),
    ]
    link_html = "\n".join(
        f'<li><a href="{rel_url(prefix, p)}">{esc(label)} {SVGS["arrow_right"]}</a></li>'
        for label, p in links
        if p != current_path
    )
    return f"""<aside class="info-sidebar" aria-label="Informações e agendamento">
        <div class="sidebar-card">
            <h2>Agende sua avaliação</h2>
            <ul class="nap-list">
                <li>{SVGS["map_pin"]}<span><strong>Endereço:</strong><br>{esc(address_line(cfg))}</span></li>
                <li>{SVGS["clock"]}<span><strong>Horários:</strong><br>{esc(cfg["horarios"]["resumo"])}</span></li>
                <li>{SVGS["phone"]}<span><strong>Telefone / WhatsApp:</strong><br><a href="tel:{cfg["contato"]["telefone_e164"]}" data-track="telefone" data-track-label="Sidebar Telefone">{esc(cfg["contato"]["telefone_display"])}</a></span></li>
            </ul>
            <div class="mobile-nav-actions">
                <a class="cta-button" href="{wa_link(cfg, wa_msg)}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="Sidebar WhatsApp">
                    {SVGS["whatsapp"]} Agendar pelo WhatsApp
                </a>
                <a class="secondary-button" href="{cfg["contato"]["maps_url"]}" target="_blank" rel="noopener noreferrer" data-track="como_chegar" data-track-label="Sidebar Como Chegar">
                    {SVGS["map_pin"]} Ver rota no Google Maps
                </a>
            </div>
        </div>
        <div class="sidebar-card">
            <h3>Explore na Blue Wolf</h3>
            <ul class="sidebar-links">
                {link_html}
            </ul>
        </div>
    </aside>"""


def render_layout(
    cfg: dict,
    *,
    path: str,
    prefix: str,
    title: str,
    description: str,
    body_html: str,
    schemas: list[dict],
    wa_msg: str = "Olá! Gostaria de agendar uma avaliação na Blue Wolf.",
    noindex: bool = False,
) -> str:
    dom = cfg["marca"]["dominio"].rstrip("/")
    canonical = f"{dom}{path}"
    og_image = f"{dom}/assets/img/og-image.jpg"

    nav_items = [
        ("Fisioterapia", "/fisioterapia/"),
        ("Quiropraxia", "/quiropraxia/"),
        ("Recovery", "/recovery/"),
        ("Preparação Física", "/preparacao-fisica/"),
        ("Equipe", "/equipe/"),
        ("FAQ", "/perguntas-frequentes/"),
        ("Contato", "/contato/"),
    ]

    def nav_list_html() -> str:
        out = []
        for label, p in nav_items:
            current = ' aria-current="page"' if p == path else ""
            out.append(f'<li><a href="{rel_url(prefix, p)}"{current}>{esc(label)}</a></li>')
        return "\n".join(out)

    ga4_block = ""
    ga4_id = cfg["integracoes"].get("ga4_measurement_id", "").strip()
    if ga4_id:
        ga4_block = f"""
    <script async src="https://www.googletagmanager.com/gtag/js?id={esc(ga4_id)}"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
      gtag('config', '{esc(ga4_id)}');
    </script>"""

    gsc_meta = ""
    gsc_token = cfg["integracoes"].get("google_site_verification", "").strip()
    if gsc_token:
        gsc_meta = f'\n    <meta name="google-site-verification" content="{esc(gsc_token)}">'

    robots_meta = '<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow">'

    schema_scripts = "\n".join(
        f'    <script type="application/ld+json">\n{json.dumps(s, ensure_ascii=False, indent=2)}\n    </script>'
        for s in schemas
    )

    legal = cfg["legal"]
    horarios_footer = " · ".join(f"{h['dias']}: {h['horario']}" for h in cfg["horarios"]["lista"])

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}">
    {robots_meta}{gsc_meta}
    <link rel="canonical" href="{esc(canonical)}">

    <!-- Open Graph & Twitter Card -->
    <meta property="og:locale" content="pt_BR">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="{esc(cfg["marca"]["nome_oficial"])}">
    <meta property="og:title" content="{esc(title)}">
    <meta property="og:description" content="{esc(description)}">
    <meta property="og:url" content="{esc(canonical)}">
    <meta property="og:image" content="{esc(og_image)}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{esc(title)}">
    <meta name="twitter:description" content="{esc(description)}">
    <meta name="twitter:image" content="{esc(og_image)}">

    <!-- Icons -->
    <link rel="icon" type="image/png" href="{rel_url(prefix, 'assets/img/favicon.png')}">
    <link rel="apple-touch-icon" href="{rel_url(prefix, 'assets/img/apple-touch-icon.png')}">

    <!-- Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Montserrat:ital,wght@0,700;0,900;1,700;1,900&display=swap" rel="stylesheet">

    <!-- Styles -->
    <link rel="stylesheet" href="{rel_url(prefix, 'style.css')}">
{schema_scripts}{ga4_block}
</head>
<body>
    <a class="skip-link" href="#conteudo-principal">Pular para o conteúdo principal</a>

    <header id="header" class="site-header">
        <div class="nav-container">
            <a href="{rel_url(prefix, '/')}" class="logo" aria-label="Blue Wolf Physiotherapy &amp; Recovery — Página inicial">
                {img_tag(prefix, 'assets/img/logo.webp', 'Logo Blue Wolf Physiotherapy & Recovery', eager=True)}
            </a>

            <nav class="main-nav" aria-label="Navegação principal">
                <ul class="nav-links">
                    {nav_list_html()}
                </ul>
            </nav>

            <div class="nav-actions">
                <a class="cta-button" href="{wa_link(cfg, wa_msg)}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="Header Agendar">
                    {SVGS["whatsapp"]} Agendar Avaliação
                </a>
                <button type="button" id="menu-toggle" class="menu-toggle" aria-expanded="false" aria-controls="mobile-nav" aria-label="Abrir menu de navegação">
                    {SVGS["menu"]}
                    {SVGS["close"]}
                </button>
            </div>
        </div>

        <nav id="mobile-nav" class="mobile-nav" aria-label="Menu mobile" hidden>
            <ul>
                <li><a href="{rel_url(prefix, '/')}"{' aria-current="page"' if path == '/' else ''}>Início</a></li>
                {nav_list_html()}
            </ul>
            <div class="mobile-nav-actions">
                <a class="cta-button" href="{wa_link(cfg, wa_msg)}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="Menu Mobile WhatsApp">
                    {SVGS["whatsapp"]} Agendar pelo WhatsApp
                </a>
                <a class="secondary-button" href="tel:{cfg["contato"]["telefone_e164"]}" data-track="telefone" data-track-label="Menu Mobile Telefone">
                    {SVGS["phone"]} Ligar {esc(cfg["contato"]["telefone_display"])}
                </a>
            </div>
        </nav>
    </header>

    <main id="conteudo-principal">
        {body_html}
    </main>

    <div class="floating-actions" aria-label="Atalhos de contato">
        <a href="tel:{cfg["contato"]["telefone_e164"]}" class="sticky-phone" aria-label="Ligar para a Blue Wolf: {esc(cfg["contato"]["telefone_display"])}" data-track="telefone" data-track-label="Botão Flutuante Telefone">
            {SVGS["phone"]}
        </a>
        <a href="{wa_link(cfg, wa_msg)}" class="sticky-whatsapp" target="_blank" rel="noopener noreferrer" aria-label="Agendar avaliação pelo WhatsApp da Blue Wolf" data-track="whatsapp" data-track-label="Botão Flutuante WhatsApp">
            {SVGS["whatsapp_lg"]}
        </a>
    </div>

    <footer class="site-footer">
        <div class="container">
            <div class="footer-grid">
                <div class="footer-brand">
                    <a href="{rel_url(prefix, '/')}" class="logo" aria-label="Blue Wolf Physiotherapy &amp; Recovery — Página inicial">
                        {img_tag(prefix, 'assets/img/logo.webp', 'Logo Blue Wolf Physiotherapy & Recovery')}
                    </a>
                    <p>{esc(cfg["marca"]["descricao_curta"])}</p>
                    <div class="social-icons">
                        <a href="{cfg["contato"]["instagram_url"]}" target="_blank" rel="noopener noreferrer" aria-label="Instagram da Blue Wolf ({esc(cfg["contato"]["instagram_handle"])})">{SVGS["instagram"]}</a>
                        <a href="{wa_link(cfg, wa_msg)}" target="_blank" rel="noopener noreferrer" aria-label="WhatsApp da Blue Wolf" data-track="whatsapp" data-track-label="Rodapé WhatsApp">{SVGS["whatsapp"]}</a>
                        <a href="{cfg["contato"]["maps_url"]}" target="_blank" rel="noopener noreferrer" aria-label="Como chegar à Blue Wolf no Google Maps" data-track="como_chegar" data-track-label="Rodapé Google Maps">{SVGS["map_pin"]}</a>
                    </div>
                </div>

                <div class="footer-col">
                    <h3>Serviços</h3>
                    <ul>
                        <li><a href="{rel_url(prefix, '/fisioterapia/')}">Fisioterapia em Cotia</a></li>
                        <li><a href="{rel_url(prefix, '/quiropraxia/')}">Quiropraxia na Granja Viana</a></li>
                        <li><a href="{rel_url(prefix, '/recovery/')}">Recovery Esportivo</a></li>
                        <li><a href="{rel_url(prefix, '/preparacao-fisica/')}">Preparação Física</a></li>
                    </ul>
                </div>

                <div class="footer-col">
                    <h3>Institucional</h3>
                    <ul>
                        <li><a href="{rel_url(prefix, '/equipe/')}">Equipe e CREFITO</a></li>
                        <li><a href="{rel_url(prefix, '/perguntas-frequentes/')}">Perguntas Frequentes</a></li>
                        <li><a href="{rel_url(prefix, '/contato/')}">Como Chegar e Contato</a></li>
                        <li><a href="{rel_url(prefix, '/regiao/cotia/')}">Regiões Atendidas</a></li>
                        <li><a href="{rel_url(prefix, '/politica-de-privacidade/')}">Política de Privacidade</a></li>
                    </ul>
                </div>

                <div class="footer-col">
                    <h3>Onde Estamos</h3>
                    <address class="footer-nap">
                        <span><strong>{esc(cfg["marca"]["nome_oficial"])}</strong></span>
                        <span>{esc(address_line(cfg))}</span>
                        <span>{esc(horarios_footer)}</span>
                        <span>Tel / WhatsApp: <a href="tel:{cfg["contato"]["telefone_e164"]}" data-track="telefone" data-track-label="Rodapé Telefone">{esc(cfg["contato"]["telefone_display"])}</a></span>
                        <span><a href="{cfg["contato"]["maps_url"]}" target="_blank" rel="noopener noreferrer" data-track="como_chegar" data-track-label="Rodapé Rota">Abrir rota no Google Maps</a></span>
                    </address>
                </div>
            </div>

            <div class="footer-disclaimer">
                <p><strong>Aviso de saúde e dados legais:</strong> {esc(legal["aviso_saude"])}</p>
                <p>{esc(legal["razao_social"])} · CNPJ: {esc(legal["cnpj"])} · Responsável Técnico: {esc(legal["responsavel_tecnico"])} ({esc(legal["crefito_rt"])}) · Registro PJ: {esc(legal["crefito_pj"])}</p>
            </div>

            <div class="footer-bottom">
                <p>&copy; 2026 {esc(cfg["marca"]["nome_oficial"])}. Todos os direitos reservados.</p>
                <div class="footer-legal-links">
                    <a href="{rel_url(prefix, '/politica-de-privacidade/')}">Política de Privacidade (LGPD)</a>
                    <a href="{rel_url(prefix, '/equipe/')}">Equipe e CREFITO</a>
                    <a href="{rel_url(prefix, '/contato/')}">Contato</a>
                </div>
            </div>
        </div>
    </footer>

    <script src="{rel_url(prefix, 'script.js')}" defer></script>
</body>
</html>
"""


REGIONS = [
    {
        "slug": "cotia",
        "nome": "Cotia",
        "tempo": "5 a 15 min",
        "via": "Rodovia Raposo Tavares e Estrada da Aldeia",
        "intro": "A Blue Wolf está localizada em Cotia, na Estrada da Aldeia, 699, na Granja Viana, atendendo moradores de toda a cidade que buscam fisioterapia, quiropraxia, recovery esportivo e preparação física com avaliação individual.",
        "trajeto": "Para quem vem do centro de Cotia ou de bairros como Jardim Nomura, Parque São George, Jardim da Glória e Paisagem Renoir, o acesso é direto pela Rodovia Raposo Tavares até a altura da Granja Viana, seguindo pela Estrada da Aldeia.",
        "referencias": "A clínica fica em uma região de fácil localização na Granja Viana, próxima ao comércio local e às principais vias de ligação do município, o que facilita encaixar a sessão antes do trabalho, no horário do almoço ou após o treino.",
        "servicos_destaque": "Entre moradores de Cotia, a procura mais frequente envolve avaliação de dor lombar e cervical, reabilitação ortopédica, sessões de quiropraxia e preparação física orientada.",
    },
    {
        "slug": "granja-viana",
        "nome": "Granja Viana",
        "tempo": "2 a 10 min",
        "via": "Estrada da Aldeia, Av. São Camilo e Raposo Tavares",
        "intro": "A Blue Wolf fica dentro da própria Granja Viana, na Estrada da Aldeia, 699 (Cotia/SP), oferecendo fisioterapia, quiropraxia, recovery esportivo (recuperação pós-treino) e preparação física a poucos minutos dos condomínios do bairro.",
        "trajeto": "Quem mora nos condomínios da Granja Viana, Parque São Paulo, Jardim da Glória, Miolo da Granja ou próximo à Avenida São Camilo chega rapidamente pela própria Estrada da Aldeia ou pelas alças locais da Rodovia Raposo Tavares.",
        "referencias": "O acesso local evita longos deslocamentos até a capital e permite manter constância semanal na fisioterapia, na preparação física ou nas sessões de recuperação muscular pós-corrida e academia.",
        "servicos_destaque": "A unidade recebe diariamente corredores, praticantes de tênis, beach tennis, musculação e profissionais em home office que buscam alívio de sobrecargas posturais e prevenção de lesões.",
    },
    {
        "slug": "vargem-grande-paulista",
        "nome": "Vargem Grande Paulista",
        "tempo": "15 a 25 min",
        "via": "Rodovia Raposo Tavares (sentido São Paulo)",
        "intro": "Moradores de Vargem Grande Paulista contam com a estrutura completa da Blue Wolf na Estrada da Aldeia, 699, na Granja Viana (Cotia), com fisioterapia ortopédica e esportiva, quiropraxia, recovery e preparação física.",
        "trajeto": "O percurso a partir do centro de Vargem Grande Paulista, Tijuco Preto ou Jardim Portão Vermelho segue pela Rodovia Raposo Tavares no sentido São Paulo até o acesso para a Granja Viana e Estrada da Aldeia.",
        "referencias": "Por estar no eixo direto da Raposo Tavares, o trajeto é simples e sem necessidade de cruzar áreas congestionadas da capital, facilitando o acompanhamento contínuo de reabilitação ou treino orientado.",
        "servicos_destaque": "Pacientes vindos de Vargem Grande Paulista costumam agendar fisioterapia para dor na coluna e joelhos, reabilitação pós-operatória e sessões de recovery esportivo após provas e treinos de fim de semana.",
    },
    {
        "slug": "embu-das-artes",
        "nome": "Embu das Artes",
        "tempo": "15 a 25 min",
        "via": "Rodoanel Mário Covas (SP-021) ou Estrada de Embu",
        "intro": "Para quem mora em Embu das Artes e procura clínica de fisioterapia, quiropraxia, recovery esportivo ou preparação física próxima, a Blue Wolf atende na Granja Viana, em Cotia (Estrada da Aldeia, 699).",
        "trajeto": "Saindo do centro histórico de Embu das Artes, Jardim Vista Alegre ou região da Régis Bittencourt, o acesso pode ser feito pelo Rodoanel Mário Covas até a saída da Rodovia Raposo Tavares, ou pelas vias internas em direção à Granja Viana.",
        "referencias": "A proximidade entre Embu das Artes e a Granja Viana torna viável manter uma rotina regular de sessões presenciais com avaliação individual e acompanhamento profissional.",
        "servicos_destaque": "A procura de moradores de Embu das Artes concentra-se em fisioterapia para dores lombares e cervicais, quiropraxia para mobilidade da coluna e recuperação pós-treino com botas de compressão, banheira de gelo e pistola massageadora.",
    },
    {
        "slug": "itapevi",
        "nome": "Itapevi",
        "tempo": "20 a 30 min",
        "via": "Estrada da Roselândia / Raposo Tavares",
        "intro": "A Blue Wolf atende pacientes de Itapevi em sua unidade na Estrada da Aldeia, 699, na Granja Viana (Cotia/SP), oferecendo avaliação individual em fisioterapia, quiropraxia, recovery esportivo e preparação física.",
        "trajeto": "De Itapevi (Centro, Cohab, Jardim Vitápolis ou Amador Bueno), o deslocamento até a Granja Viana segue pela Estrada da Roselândia ou pela Rodovia Coronel PM Nelson Tranchesi até a Rodovia Raposo Tavares, entrando na Estrada da Aldeia.",
        "referencias": "O trajeto intermunicipal é direto e permite acesso a botas de compressão pneumática, banheira de gelo e pistola massageadora em um só lugar, sem precisar ir até a zona oeste de São Paulo.",
        "servicos_destaque": "Quem vem de Itapevi costuma buscar reabilitação de lesões ortopédicas e esportivas, avaliação de coluna e programas de fortalecimento na preparação física.",
    },
    {
        "slug": "carapicuiba",
        "nome": "Carapicuíba",
        "tempo": "15 a 25 min",
        "via": "Avenida Inocêncio Seráfico / Estrada da Aldeia",
        "intro": "Quem reside em Carapicuíba encontra na Blue Wolf — localizada na Estrada da Aldeia, 699, Granja Viana (Cotia) — atendimento presencial em fisioterapia, quiropraxia, recovery esportivo e preparação física.",
        "trajeto": "A ligação entre Carapicuíba (Vila Dirce, Parque Jandaia, Aldeia de Carapicuíba e Fazendinha) e a Granja Viana é muito próxima, utilizando a Avenida Inocêncio Seráfico ou a Estrada da Fazendinha até a Estrada da Aldeia.",
        "referencias": "Em especial para moradores da região da Fazendinha e da Aldeia de Carapicuíba, a clínica fica a poucos minutos de carro, facilitando atendimentos semanais e treinos regulares.",
        "servicos_destaque": "Os serviços mais procurados por pacientes de Carapicuíba incluem fisioterapia para dor nas costas e ombros, quiropraxia e protocolos de recuperação muscular após corrida e musculação.",
    },
    {
        "slug": "barueri",
        "nome": "Barueri",
        "tempo": "20 a 30 min",
        "via": "Rodoanel Mário Covas (SP-021) ou Estrada da Aldeinha",
        "intro": "Moradores e profissionais que trabalham em Barueri e Alphaville podem agendar fisioterapia, quiropraxia, recovery esportivo e preparação física na Blue Wolf, na Estrada da Aldeia, 699, Granja Viana (Cotia/SP).",
        "trajeto": "A partir de Barueri, Bethaville, Jardim Belval ou Alphaville, o acesso mais ágil acontece pelo Rodoanel Mário Covas no sentido Raposo Tavares ou pela ligação da região de Carapicuíba/Fazendinha até a Estrada da Aldeia.",
        "referencias": "É uma alternativa prática para quem busca atendimento individualizado e estrutura de recovery esportivo fora do trânsito intenso da Castello Branco nos horários de pico.",
        "servicos_destaque": "Entre o público de Barueri e Alphaville, destacam-se a fisioterapia esportiva para corrida e ciclismo, a quiropraxia para sobrecargas de trabalho em escritório e sessões de recovery com botas de compressão, crioterapia e pistola massageadora.",
    },
    {
        "slug": "jandira",
        "nome": "Jandira",
        "tempo": "20 a 30 min",
        "via": "Via Parque / Estrada da Fazendinha / Raposo Tavares",
        "intro": "Pacientes de Jandira têm acesso rápido à clínica Blue Wolf na Granja Viana, em Cotia (Estrada da Aldeia, 699), para sessões presenciais de fisioterapia, quiropraxia, recovery esportivo e preparação física.",
        "trajeto": "Saindo do centro de Jandira, Jardim Sagrado Coração ou Vila Santo Antônio, o caminho segue pela ligação com Barueri/Carapicuíba ou em direção à Rodovia Raposo Tavares até o acesso à Estrada da Aldeia.",
        "referencias": "A unidade reúne sala de fisioterapia, área de preparação física e equipamentos de recuperação pós-treino no mesmo endereço, reduzindo deslocamentos para quem precisa combinar reabilitação e fortalecimento.",
        "servicos_destaque": "Os atendimentos mais frequentes para moradores de Jandira envolvem reabilitação ortopédica, cuidados para dor lombar e cervical e sessões de recovery com botas de compressão, crioterapia e pistola massageadora.",
    },
    {
        "slug": "santana-de-parnaiba",
        "nome": "Santana de Parnaíba",
        "tempo": "25 a 35 min",
        "via": "Estrada dos Romeiros / Alphaville / Rodoanel",
        "intro": "Quem mora em Santana de Parnaíba (incluindo região de Alphaville e Tamboré) encontra na Blue Wolf, na Estrada da Aldeia, 699 (Granja Viana, Cotia), atendimento de fisioterapia, quiropraxia, recovery esportivo e preparação física.",
        "trajeto": "O percurso saindo de Santana de Parnaíba, Tamboré ou condomínios de Alphaville segue pela Avenida Marcos Penteado de Ulhôa Rodrigues e Rodoanel Mário Covas até a saída da Rodovia Raposo Tavares, acessando a Estrada da Aldeia.",
        "referencias": "Antes de sair, vale conferir o tempo estimado em tempo real no Google Maps; a clínica oferece horários agendados para que você seja atendido com pontualidade.",
        "servicos_destaque": "Pacientes de Santana de Parnaíba costumam procurar protocolos combinados de fisioterapia esportiva, quiropraxia e recovery (botas de compressão, banheira de gelo e pistola massageadora) após treinos intensos.",
    },
    {
        "slug": "alphaville",
        "nome": "Alphaville",
        "tempo": "18 a 30 min",
        "via": "Rodoanel Mário Covas (SP-021) / Estrada da Aldeia",
        "intro": "Moradores e profissionais de Alphaville e Tamboré encontram na Blue Wolf — localizada na Estrada da Aldeia, 699, Granja Viana (Cotia) — atendimento individual de fisioterapia, quiropraxia, recovery esportivo e preparação física.",
        "trajeto": "Saindo dos residenciais ou centros empresariais de Alphaville, o caminho mais ágil utiliza a Alameda Rio Negro e o Rodoanel Mário Covas sentido Sul até a saída da Rodovia Raposo Tavares (Granja Viana), seguindo direto pela Estrada da Aldeia.",
        "referencias": "A estrutura reservada e com hora marcada agrada quem busca avaliação criteriosa e equipamentos completos de recovery (crioterapia, botas de compressão e pistola massageadora) perto de Alphaville sem filas.",
        "servicos_destaque": "Entre pacientes de Alphaville, destacam-se a fisioterapia esportiva para corrida, tênis, beach tennis e golfe, a quiropraxia para dor lombar e cervical e os protocolos de recovery pós-prova.",
    },
    {
        "slug": "sao-paulo",
        "nome": "São Paulo",
        "tempo": "25 a 45 min",
        "via": "Marginal Pinheiros e Rodovia Raposo Tavares",
        "intro": "A Blue Wolf recebe pacientes de diversas regiões de São Paulo em nossa clínica na Granja Viana (Estrada da Aldeia, 699, Cotia), oferecendo fisioterapia ortopédica e esportiva, quiropraxia, recovery pós-treino e preparação física.",
        "trajeto": "O acesso principal a partir da capital paulista ocorre pela Marginal Pinheiros em direção à Rodovia Raposo Tavares (sentido Cotia/Interior), saindo na região da Granja Viana até a Estrada da Aldeia.",
        "referencias": "Muitos pacientes de São Paulo escolhem a Blue Wolf pela combinação de atendimento individualizado, sala dedicada de crioterapia, botas de compressão pneumática e pistola massageadora no mesmo espaço.",
        "servicos_destaque": "Recebemos da capital corredores de parques como Ibirapuera e Villa-Lobos, praticantes de esportes de raquete e pessoas buscando reabilitação ortopédica e cuidados para a coluna.",
    },
    {
        "slug": "morumbi",
        "nome": "Morumbi",
        "tempo": "20 a 35 min",
        "via": "Av. Francisco Morato / Av. Eliseu de Almeida / Raposo Tavares",
        "intro": "Para quem mora no Morumbi e região (Vila Sônia, Real Parque e Panamby), a Blue Wolf na Granja Viana (Estrada da Aldeia, 699) oferece fisioterapia individual, quiropraxia, recovery esportivo e preparação física com acesso direto pela Raposo Tavares.",
        "trajeto": "Saindo do Morumbi, o deslocamento segue pela Avenida Giovanni Gronchi ou Avenida Professor Francisco Morato conectando à Rodovia Raposo Tavares (sentido interior) até o acesso da Granja Viana e Estrada da Aldeia.",
        "referencias": "Por ser uma conexão direta pela zona oeste sem precisar cruzar a Marginal Tietê ou o centro expandido, o trajeto fora do horário de pico é rápido e previsível.",
        "servicos_destaque": "Pacientes vindos do Morumbi procuram com frequência reabilitação esportiva, avaliação de dor lombar e cervical com quiropraxia e sessões completas de recovery com banheira de gelo, AVABOOTS e pistola massageadora.",
    },
    {
        "slug": "pinheiros",
        "nome": "Pinheiros",
        "tempo": "25 a 40 min",
        "via": "Marginal Pinheiros / Av. Vital Brasil / Raposo Tavares",
        "intro": "Moradores e quem trabalha em Pinheiros, Alto de Pinheiros e Butantã têm acesso direto à Blue Wolf pela Rodovia Raposo Tavares, encontrando fisioterapia, quiropraxia, recovery esportivo e preparação física na Estrada da Aldeia, 699.",
        "trajeto": "A partir de Pinheiros ou da região da Faria Lima e Parque Villa-Lobos, basta seguir pela Ponte Eusébio Matoso ou Avenida Vital Brasil até a Rodovia Raposo Tavares sentido Cotia, acessando a Granja Viana e a Estrada da Aldeia.",
        "referencias": "Uma opção prática para quem treina na zona oeste de São Paulo e quer combinar avaliação fisioterapêutica com estrutura completa de recuperação muscular em um ambiente tranquilo.",
        "servicos_destaque": "O público de Pinheiros busca especialmente recovery pós-treino após corridas e ciclismo, quiropraxia para sobrecarga de escritório e fisioterapia para joelho, ombro e coluna.",
    },
    {
        "slug": "centro-sp",
        "nome": "Centro (SP)",
        "tempo": "35 a 50 min",
        "via": "Av. Rebouças / Marginal Pinheiros / Raposo Tavares",
        "intro": "Quem mora ou trabalha na região Central de São Paulo (Higienópolis, Consolação, Bela Vista, Paulista e arredores) pode agendar fisioterapia, quiropraxia, recovery esportivo e preparação física na Blue Wolf, na Granja Viana.",
        "trajeto": "O percurso mais habitual a partir do Centro de São Paulo segue pelo corredor Consolação/Rebouças até a Marginal Pinheiros e Rodovia Raposo Tavares (sentido Cotia), entrando na altura da Granja Viana rumo à Estrada da Aldeia.",
        "referencias": "Atendemos com hora marcada para otimizar o tempo de deslocamento de quem vem da região central, inclusive com opções de agendamento aos fins de semana conforme disponibilidade.",
        "servicos_destaque": "Entre pacientes da região central, há grande procura por manejo de dor cervical e lombar ligada a longas jornadas sentadas, reabilitação ortopédica e protocolos completos de recovery.",
    },
    {
        "slug": "freguesia-do-o",
        "nome": "Freguesia do Ó",
        "tempo": "35 a 50 min",
        "via": "Marginal Tietê / Castello Branco / Rodoanel Oeste",
        "intro": "Pacientes da Freguesia do Ó e da Zona Norte de São Paulo contam com a estrutura da Blue Wolf na Estrada da Aldeia, 699 (Granja Viana, Cotia) para fisioterapia, quiropraxia, recovery esportivo e preparação física.",
        "trajeto": "Saindo da Freguesia do Ó, o acesso mais fluido costuma ocorrer pela Marginal Tietê até a Rodovia Castello Branco ou Marginal Pinheiros, conectando ao Rodoanel Oeste ou à Rodovia Raposo Tavares até a Granja Viana.",
        "referencias": "A clínica reúne em um só lugar fisioterapia ortopédica, terapia manual da coluna, crioterapia, botas de compressão e pistola massageadora, evitando deslocamentos para vários endereços diferentes.",
        "servicos_destaque": "Recebemos da região da Freguesia do Ó demandas por fisioterapia pós-operatória, tratamento conservador de dores nas costas com quiropraxia e recovery para praticantes de corrida e academia.",
    },
    {
        "slug": "tatuape",
        "nome": "Tatuapé",
        "tempo": "45 a 65 min",
        "via": "Marginal Tietê / Marginal Pinheiros / Raposo Tavares",
        "intro": "Também atendemos pacientes vindos do Tatuapé e da Zona Leste de São Paulo que buscam nossa estrutura integrada de fisioterapia, quiropraxia, recovery esportivo (AVABOOTS, crioterapia e pistola massageadora) e preparação física na Granja Viana.",
        "trajeto": "A partir do Tatuapé, Anália Franco ou Mooca, o trajeto segue pela Marginal Tietê conectando à Marginal Pinheiros (ou Rodovia Castello Branco e Rodoanel Oeste) até o acesso da Rodovia Raposo Tavares na Granja Viana.",
        "referencias": "Para quem se desloca de bairros mais distantes, organizamos sessões combinadas (por exemplo, avaliação/terapia manual + protocolo completo de recovery) mediante agendamento prévio pelo WhatsApp.",
        "servicos_destaque": "Pacientes vindos do Tatuapé costumam agendar sessões completas de recovery esportivo pós-competição, avaliação biomecânica em fisioterapia esportiva e ajustes de quiropraxia.",
    },
]


def build_home(cfg: dict) -> str:
    prefix = ""
    home_faqs = [
        (
            "Onde fica a clínica Blue Wolf em Cotia?",
            f"A Blue Wolf Physiotherapy & Recovery fica na {cfg['endereco']['logradouro']}, no bairro {cfg['endereco']['bairro']}, em {cfg['endereco']['cidade']}/{cfg['endereco']['estado']}, com fácil acesso pela Rodovia Raposo Tavares para moradores de Cotia e cidades vizinhas.",
        ),
        (
            "Quais serviços a Blue Wolf oferece?",
            "Oferecemos fisioterapia ortopédica e esportiva, quiropraxia, recovery esportivo (recuperação pós-treino com botas de compressão pneumática, banheira de gelo e pistola massageadora) e preparação física.",
        ),
        (
            "Preciso ser atleta de alto rendimento para agendar atendimento?",
            "Não. Atendemos tanto praticantes de esportes e corredores quanto pessoas que sentem dor lombar, dor no pescoço, rigidez postural, estão em reabilitação pós-operatória ou querem iniciar fortalecimento com orientação profissional.",
        ),
        (
            "Como funciona a primeira avaliação?",
            "Na primeira consulta, o profissional ouve sua queixa e rotina, realiza testes de movimento, força e mobilidade e define uma conduta individualizada. Caso identifique necessidade de acompanhamento com outro especialista, o paciente é orientado com transparência.",
        ),
        (
            "Como funciona o agendamento dos atendimentos?",
            "Os atendimentos de fisioterapia, quiropraxia, recovery esportivo e preparação física funcionam com hora marcada pelo WhatsApp (11) 92292-8000.",
        ),
    ]

    region_cards = "\n".join(
        f"""<a class="region-card" href="{rel_url(prefix, f'/regiao/{r["slug"]}/')}">
                <strong>{esc(r["nome"])}</strong>
                <span>Aprox. {esc(r["tempo"])} · {esc(r["via"])}</span>
            </a>"""
        for r in REGIONS
    )

    body = f"""
    <section class="hero" id="inicio">
        {img_tag(prefix, 'assets/img/wolf-postural-recovery-recepcao-e-macas-03.webp', 'Recepção e sala principal de fisioterapia e recovery da clínica Blue Wolf na Granja Viana, Cotia', css_class='hero-bg', eager=True)}
        <div class="hero-glow" aria-hidden="true"></div>
        <div class="container hero-content">
            <span class="eyebrow">Granja Viana · Cotia e região</span>
            <h1 class="hero-title">Fisioterapia, quiropraxia e recovery na <span class="text-glow">Granja Viana, Cotia</span></h1>
            <p class="hero-subtitle">
                Avaliação individual com profissionais habilitados para dor na coluna, reabilitação ortopédica e esportiva, quiropraxia, recovery pós-treino e preparação física.
            </p>
            <div class="cta-group cta-group-center">
                <a class="cta-button cta-button-lg" href="{wa_link(cfg, 'Olá! Gostaria de agendar uma avaliação na Blue Wolf (Granja Viana).')}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="Home Hero WhatsApp">
                    {SVGS["whatsapp"]} Agendar Avaliação pelo WhatsApp
                </a>
                <a class="secondary-button" href="{rel_url(prefix, '/contato/')}">
                    {SVGS["map_pin"]} Ver endereço e como chegar
                </a>
            </div>
            <div class="hero-nap-bar" aria-label="Resumo de localização e contato">
                <span class="hero-nap-item">{SVGS["map_pin"]} <strong>{esc(cfg["endereco"]["logradouro"])}, {esc(cfg["endereco"]["bairro"])}, {esc(cfg["endereco"]["cidade"])}/{esc(cfg["endereco"]["estado"])}</strong></span>
                <span class="hero-nap-item">{SVGS["clock"]} {esc(cfg["horarios"]["resumo"])}</span>
                <span class="hero-nap-item">{SVGS["phone"]} <a href="tel:{cfg["contato"]["telefone_e164"]}" data-track="telefone" data-track-label="Home Hero Telefone">{esc(cfg["contato"]["telefone_display"])}</a></span>
            </div>
        </div>
    </section>

    <section class="section" id="diferenciais">
        <div class="container">
            <div class="section-header fade-up">
                <h2 class="section-title">Cuidado clínico e <span>tecnologia</span> no mesmo endereço</h2>
                <p class="section-desc">Da avaliação de dores do dia a dia à recuperação pós-treino, cada sessão começa com escuta clínica e plano individual.</p>
            </div>

            <div class="features-grid">
                <article class="glass-card fade-up">
                    <div class="feature-icon">{SVGS["shield"]}</div>
                    <h3 class="feature-title">Avaliação Individual</h3>
                    <p class="feature-text">Antes de definir qualquer conduta, avaliamos seu histórico, movimento e rotina para escolher o caminho mais seguro para o seu caso.</p>
                </article>
                <article class="glass-card fade-up">
                    <div class="feature-icon">{SVGS["activity"]}</div>
                    <h3 class="feature-title">Fisioterapia e Quiropraxia</h3>
                    <p class="feature-text">Atendimento em fisioterapia ortopédica e esportiva, quiropraxia, terapia manual e mobilidade articular.</p>
                </article>
                <article class="glass-card fade-up">
                    <div class="feature-icon">{SVGS["zap"]}</div>
                    <h3 class="feature-title">Recovery Esportivo</h3>
                    <p class="feature-text">Botas de compressão pneumática (AVABOOTS), imersão em água gelada (crioterapia) e pistola massageadora para apoiar a recuperação pós-treino.</p>
                </article>
                <article class="glass-card fade-up">
                    <div class="feature-icon">{SVGS["users"]}</div>
                    <h3 class="feature-title">Preparação Física</h3>
                    <p class="feature-text">Treino funcional e personalizado para fortalecimento, prevenção de lesões, melhora de performance esportiva e retorno pós-lesão.</p>
                </article>
            </div>
        </div>
    </section>

    <section class="section section-alt" id="servicos">
        <div class="container">
            <div class="section-header fade-up">
                <h2 class="section-title">Nossos <span>Serviços</span> em Cotia</h2>
                <p class="section-desc">Conheça em detalhes cada especialidade da Blue Wolf e veja como funciona a avaliação inicial.</p>
            </div>

            <div class="services-grid">
                <article class="service-card fade-up">
                    <div class="service-img">
                        {img_tag(prefix, 'assets/img/wolf-postural-recovery-macas-de-recuperacao.webp', 'Estações individuais de atendimento e macas de fisioterapia da clínica Blue Wolf na Granja Viana, Cotia')}
                    </div>
                    <div class="service-content">
                        <span class="service-tag">Ortopédica · Esportiva · Pós-operatório</span>
                        <h3>Fisioterapia em Cotia</h3>
                        <p>Avaliação individual com fisioterapeuta para dores musculoesqueléticas, coluna, lesões esportivas e reabilitação pós-operatória com foco no seu retorno seguro à rotina.</p>
                        <a class="card-link" href="{rel_url(prefix, '/fisioterapia/')}">Saiba como funciona a fisioterapia {SVGS["arrow_right"]}</a>
                    </div>
                </article>

                <article class="service-card fade-up">
                    <div class="service-img">
                        {img_tag(prefix, 'assets/img/wolf-postural-recovery-quiropraxia-granja-viana.webp', 'Atendimento individual de quiropraxia em maca específica na clínica Blue Wolf, Granja Viana, Cotia', css_class='img-focus-action')}
                    </div>
                    <div class="service-content">
                        <span class="service-tag">Coluna · Mobilidade · Dor nas costas e pescoço</span>
                        <h3>Quiropraxia na Granja Viana</h3>
                        <p>Avaliação articular e ajustes realizados por profissional habilitado para rigidez na coluna, dor lombar, desconforto cervical e melhora da mobilidade no dia a dia.</p>
                        <a class="card-link" href="{rel_url(prefix, '/quiropraxia/')}">Saiba como funciona a quiropraxia {SVGS["arrow_right"]}</a>
                    </div>
                </article>

                <article class="service-card fade-up">
                    <div class="service-img">
                        {img_tag(prefix, 'assets/img/wolf-postural-recovery-botas-de-compressao.webp', 'Botas de compressão pneumática AVABOOTS na sala de recovery esportivo da Blue Wolf em Cotia')}
                    </div>
                    <div class="service-content">
                        <span class="service-tag">Compressão Pneumática · Crioterapia · Pistola Massageadora</span>
                        <h3>Recovery Esportivo (Recuperação Pós-Treino)</h3>
                        <p>Recursos físicos combinados — botas de compressão pneumática, banheira de gelo e pistola massageadora — utilizados para apoiar a recuperação muscular após treinos e provas.</p>
                        <a class="card-link" href="{rel_url(prefix, '/recovery/')}">Ver protocolos de recovery esportivo {SVGS["arrow_right"]}</a>
                    </div>
                </article>

                <article class="service-card fade-up">
                    <div class="service-img">
                        {img_tag(prefix, 'assets/img/wolf-postural-recovery-preparacao-fisica-treino-funcional.webp', 'Treino funcional com Aqua Bag na área de preparação física da clínica Blue Wolf na Granja Viana, Cotia', css_class='img-focus-action')}
                    </div>
                    <div class="service-content">
                        <span class="service-tag">Força · Funcional · Prevenção de Lesões</span>
                        <h3>Preparação Física em Cotia</h3>
                        <p>Fortalecimento muscular, treino funcional e prevenção de lesões com acompanhamento próximo para quem quer evoluir no esporte ou ganhar condicionamento com segurança.</p>
                        <a class="card-link" href="{rel_url(prefix, '/preparacao-fisica/')}">Conhecer a preparação física {SVGS["arrow_right"]}</a>
                    </div>
                </article>
            </div>
        </div>
    </section>

    <section class="section showcase" id="ambiente">
        {img_tag(prefix, 'assets/img/wolf-postural-recovery-recepcao-e-macas-02.webp', 'Sala principal da clínica Blue Wolf na Granja Viana em Cotia com macas de atendimento e painel RUN WITH THE WOLVES', css_class='showcase-bg')}
        <div class="container showcase-content">
            <div class="section-header fade-up">
                <h2 class="section-title">Estrutura real na <span>Granja Viana</span></h2>
                <p class="section-desc">Conheça por dentro o espaço da Blue Wolf na Estrada da Aldeia, 699 — integrando fisioterapia, sala dedicada de recovery com crioterapia e área de preparação física.</p>
            </div>

            <div class="gallery-grid fade-up">
                <figure class="gallery-item">
                    {img_tag(prefix, 'assets/img/wolf-postural-recovery-sala-recuperacao-piscina-de-gelo.webp', 'Sala de recovery esportivo da Blue Wolf em Cotia com iluminação hexagonal, espreguiçadeiras e piscina de gelo para crioterapia')}
                    <figcaption>Sala dedicada de recovery com iluminação hexagonal, espreguiçadeiras e crioterapia</figcaption>
                </figure>
                <figure class="gallery-item">
                    {img_tag(prefix, 'assets/img/wolf-postural-recovery-piscina-de-gelo-e-plataformas.webp', 'Piscina de gelo para crioterapia com plataformas de acesso na clínica Blue Wolf, Granja Viana')}
                    <figcaption>Banheira de gelo (crioterapia) com controle térmico e plataformas de acesso</figcaption>
                </figure>
                <figure class="gallery-item">
                    {img_tag(prefix, 'assets/img/wolf-postural-recovery-botas-de-compressao.webp', 'Botas de compressão pneumática AVABOOTS preparadas para sessão de recovery na Blue Wolf em Cotia')}
                    <figcaption>Botas de compressão pneumática (AVABOOTS) para recuperação pós-treino</figcaption>
                </figure>
                <figure class="gallery-item">
                    {img_tag(prefix, 'assets/img/wolf-postural-recovery-area-treino-rack-e-armarios.webp', 'Área de preparação física da Blue Wolf na Granja Viana com rack de força, halteres, bolas funcionais e armários individuais')}
                    <figcaption>Área de preparação física com rack, halteres, bolas e armários individuais</figcaption>
                </figure>
                <figure class="gallery-item">
                    {img_tag(prefix, 'assets/img/wolf-postural-recovery-area-treino-logo-lobo.webp', 'Anilhas, barras e identidade visual do lobo azul na sala de treinamento da Blue Wolf em Cotia')}
                    <figcaption>Equipamentos de fortalecimento, treino funcional e prevenção de lesões</figcaption>
                </figure>
                <figure class="gallery-item">
                    {img_tag(prefix, 'assets/img/wolf-postural-recovery-macas-e-espelho-motivacional.webp', 'Estações individuais de atendimento de fisioterapia e recovery com espelho iluminado na Blue Wolf, Granja Viana')}
                    <figcaption>Estações individuais para fisioterapia ortopédica, esportiva e terapia manual</figcaption>
                </figure>
            </div>

            <div class="pillars-grid fade-up">
                <div class="pillar-card">
                    <h3>Equipe Identificada</h3>
                    <p>Profissionais com formação e registro em conselho. <a href="{rel_url(prefix, '/equipe/')}" class="text-accent">Conheça a equipe e CREFITO</a>.</p>
                </div>
                <div class="pillar-card">
                    <h3>Sem Promessas Irreais</h3>
                    <p>Cada organismo responde no seu ritmo. Trabalhamos com avaliação clínica transparente e metas realistas para a sua rotina.</p>
                </div>
                <div class="pillar-card">
                    <h3>Fácil Acesso Regional</h3>
                    <p>Localizada em Cotia, na Granja Viana, atendendo pacientes da região com agendamento rápido pelo WhatsApp.</p>
                </div>
            </div>
        </div>
    </section>

    <section class="section" id="regioes">
        <div class="container">
            <div class="section-header fade-up">
                <h2 class="section-title">Atendimento em <span>Cotia, São Paulo e região</span></h2>
                <p class="section-desc">Recebemos pacientes na Estrada da Aldeia, 699 (Granja Viana) vindos de Cotia, Alphaville, São Paulo (Morumbi, Pinheiros, Centro, Freguesia do Ó, Tatuapé) e cidades vizinhas:</p>
            </div>
            <div class="regions-grid fade-up">
                {region_cards}
            </div>
        </div>
    </section>

    <section class="section section-alt" id="faq">
        <div class="container">
            <div class="section-header fade-up">
                <h2 class="section-title">Perguntas <span>Frequentes</span></h2>
                <p class="section-desc">Respostas diretas sobre nossos serviços, localização e agendamento. <a href="{rel_url(prefix, '/perguntas-frequentes/')}" class="text-accent">Ver todas as perguntas</a>.</p>
            </div>
            {render_faqs(home_faqs)}
        </div>
    </section>

    <section class="section">
        <div class="container">
            <div class="cta-banner fade-up">
                <h2>Pronto para agendar sua <span>avaliação individual</span>?</h2>
                <p>Fale com nossa equipe pelo WhatsApp para tirar dúvidas sobre horários, valores da avaliação e o serviço mais indicado para o seu momento.</p>
                <div class="cta-group cta-group-center">
                    <a class="cta-button cta-button-lg" href="{wa_link(cfg, 'Olá! Quero agendar uma avaliação na Blue Wolf em Cotia.')}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="Home CTA Final WhatsApp">
                        {SVGS["whatsapp"]} Falar no WhatsApp
                    </a>
                    <a class="secondary-button" href="{rel_url(prefix, '/contato/')}">
                        {SVGS["map_pin"]} Como chegar na Estrada da Aldeia, 699
                    </a>
                </div>
            </div>
        </div>
    </section>
    """

    return render_layout(
        cfg,
        path="/",
        prefix=prefix,
        title="Fisioterapia, Quiropraxia e Recovery em Cotia | Blue Wolf",
        description="Fisioterapia, quiropraxia, recovery e preparação física na Granja Viana, Cotia. Avaliação individual na Estrada da Aldeia, 699. Agende no WhatsApp.",
        body_html=body,
        schemas=[base_clinic_schema(cfg), faq_schema(home_faqs)],
        wa_msg="Olá! Quero agendar uma avaliação na Blue Wolf (Granja Viana).",
    )


def build_service_page(
    cfg: dict,
    *,
    path: str,
    title: str,
    description: str,
    h1: str,
    eyebrow: str,
    direct_answer: str,
    image_asset: str,
    image_alt: str,
    image_caption: str,
    prose_html: str,
    faqs: list[tuple[str, str]],
    service_name: str,
    service_type: str,
    wa_msg: str,
) -> str:
    prefix = "../"
    crumbs = [("Início", "/"), (service_name, path)]
    body = f"""
    <section class="page-hero">
        <div class="container">
            {render_breadcrumbs(prefix, crumbs)}
            <span class="eyebrow">{esc(eyebrow)}</span>
            <h1>{esc(h1)}</h1>
            <div class="direct-answer">
                <p>{esc(direct_answer)}</p>
            </div>
            <div class="cta-group">
                <a class="cta-button" href="{wa_link(cfg, wa_msg)}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="Hero {esc(service_name)}">
                    {SVGS["whatsapp"]} Agendar Avaliação pelo WhatsApp
                </a>
                <a class="secondary-button" href="{rel_url(prefix, '/contato/')}">
                    {SVGS["map_pin"]} Ver endereço e como chegar
                </a>
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container content-layout">
            <article class="prose">
                <figure class="feature-figure">
                    {img_tag(prefix, image_asset, image_alt, eager=True)}
                    <figcaption>{esc(image_caption)}</figcaption>
                </figure>
                {prose_html}
                <h2>Perguntas frequentes sobre {esc(service_name.lower())}</h2>
                {render_faqs(faqs)}
                <div class="callout-box">
                    <h3>Agende sua avaliação presencial na Granja Viana</h3>
                    <p>A Blue Wolf fica na <strong>{esc(address_line(cfg))}</strong>. Converse com nossa equipe pelo WhatsApp <a href="{wa_link(cfg, wa_msg)}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="Fim Artigo {esc(service_name)}">{esc(cfg["contato"]["telefone_display"])}</a> ou confira nossa <a href="{rel_url(prefix, '/equipe/')}">página da equipe e CREFITO</a>.</p>
                </div>
            </article>
            {render_sidebar(cfg, prefix, wa_msg, path)}
        </div>
    </section>
    """
    return render_layout(
        cfg,
        path=path,
        prefix=prefix,
        title=title,
        description=description,
        body_html=body,
        schemas=[
            service_schema(cfg, service_name, path, description, service_type),
            breadcrumb_schema(cfg, crumbs),
            faq_schema(faqs),
        ],
        wa_msg=wa_msg,
    )


def build_fisioterapia(cfg: dict) -> str:
    prose = """
    <h2>Quando procurar um fisioterapeuta?</h2>
    <p>A fisioterapia é indicada sempre que existe dor persistente, limitação de movimento, sobrecarga repetitiva ou necessidade de recuperar função após uma lesão ou cirurgia. Na Blue Wolf, em Cotia, atendemos tanto moradores da Granja Viana com desconfortos do dia a dia quanto praticantes de esportes que precisam retornar ao treino com segurança.</p>
    <ul>
        <li><strong>Dores gerais musculares e articulares:</strong> dor lombar, desconforto cervical, tensões musculares, rigidez matinal e sobrecargas em articulações ou relacionadas a longas horas sentado e trabalhando no computador.</li>
        <li><strong>Fisioterapia ortopédica e pós-operatória:</strong> recuperação funcional de joelho, ombro, quadril, tornozelo e coluna seguindo as orientações do médico cirurgião ou ortopedista.</li>
        <li><strong>Fisioterapia esportiva:</strong> atendimento de tendinopatias, estiramentos musculares, entorses, sobrecargas de corrida, beach tennis, tênis, musculação e lutas.</li>
        <li><strong>Prevenção e controle de movimento:</strong> avaliação biomecânica para identificar compensações musculares e reduzir o risco de novas sobrecargas.</li>
    </ul>

    <h2>Como funciona a primeira avaliação de fisioterapia?</h2>
    <p>Todo atendimento na Blue Wolf começa por uma <strong>avaliação individual</strong>. Nesse encontro, o fisioterapeuta escuta o histórico da sua queixa, entende sua rotina profissional e esportiva, analisa exames quando você já os possui e executa testes físicos de mobilidade, força e estabilidade articular.</p>
    <p>A partir dos achados clínicos, montamos um plano de reabilitação focado no seu movimento e na sua rotina. A avaliação também define se o caso é de acompanhamento fisioterapêutico ou se exige encaminhamento prévio para avaliação médica ou de outro especialista — sempre com clareza e sem promessas irreais.</p>

    <h2>O que acontece durante uma sessão na Blue Wolf?</h2>
    <p>As sessões combinam técnicas baseadas em avaliação clínica individual, ajustadas conforme a fase em que você se encontra (controle de dor, ganho de mobilidade, fortalecimento progressivo ou retorno ao esporte):</p>
    <ul>
        <li><strong>Terapia manual:</strong> mobilizações articulares e técnicas miofasciais para aliviar tensões e melhorar a amplitude de movimento.</li>
        <li><strong>Cinesioterapia e exercício terapêutico:</strong> exercícios direcionados de força, estabilidade e controle motor, essenciais para consolidar os ganhos entre uma sessão e outra.</li>
        <li><strong>Recursos físicos complementares:</strong> quando indicado na avaliação, utilizamos recursos térmicos, pistola massageadora e equipamentos de <a href="../recovery/">recovery esportivo</a> como apoio à reabilitação.</li>
        <li><strong>Orientação de rotina:</strong> ajustes práticos de carga de treino, ergonomia e exercícios domiciliares para sustentar a evolução no dia a dia.</li>
    </ul>

    <h2>Qual é a duração da sessão e a frequência recomendada?</h2>
    <p>A duração média da sessão varia entre 50 e 60 minutos, permitindo tempo adequado para reavaliação dos sintomas, intervenção manual e execução supervisionada dos exercícios. A frequência semanal (por exemplo, uma ou duas vezes por semana) e o tempo total de acompanhamento são definidos exclusivamente após a avaliação inicial, de acordo com o quadro clínico, a resposta individual e o objetivo de cada paciente.</p>

    <h2>Como se preparar para a consulta em Cotia?</h2>
    <p>Recomendamos comparecer com roupas confortáveis e flexíveis (como camiseta, shorts ou calça esportiva) que facilitem a avaliação da região avaliada. Se você tiver exames de imagem recentes, laudos médicos ou prescrição pós-operatória, traga-os no dia da consulta. Se desejar integrar a fase final da reabilitação com fortalecimento contínuo, nossa clínica também conta com <a href="../preparacao-fisica/">preparação física na Granja Viana</a> e <a href="../quiropraxia/">quiropraxia</a> no mesmo endereço.</p>
    """
    faqs = [
        (
            "Preciso de encaminhamento médico para fazer fisioterapia na Blue Wolf?",
            "Não é obrigatório ter encaminhamento médico para agendar uma avaliação fisioterapêutica. O fisioterapeuta é profissional de primeiro contato e avalia seu quadro; caso identifique sinais que exijam investigação médica, ele orientará você a procurar o especialista adequado.",
        ),
        (
            "A fisioterapia na Blue Wolf atende apenas atletas?",
            "Não. Embora tenhamos estrutura completa para esporte e recovery, atendemos adultos, idosos e trabalhadores da região de Cotia e Granja Viana com dor lombar, dor cervical, artrose, tendinites e reabilitação pós-operatória.",
        ),
        (
            "Qual é a duração de cada sessão de fisioterapia?",
            "As sessões costumam durar entre 50 e 60 minutos, com acompanhamento individualizado pelo fisioterapeuta durante todo o atendimento.",
        ),
        (
            "Em quantas sessões vou sentir melhora?",
            "Cada organismo e cada lesão respondem em um ritmo próprio. Por isso não prometemos prazos fixos antes de avaliar você; na primeira consulta definimos metas realistas e reavaliamos sua evolução a cada sessão.",
        ),
        (
            "A clínica aceita convênios ou emite recibo para reembolso?",
            "Confirme diretamente pelo WhatsApp (11) 92292-8000 as condições atuais de atendimento particular e a emissão de documentação para solicitação de reembolso junto ao seu plano de saúde.",
        ),
    ]
    return build_service_page(
        cfg,
        path="/fisioterapia/",
        title="Fisioterapia em Cotia e Granja Viana | Blue Wolf",
        description="Fisioterapia em Cotia, na Granja Viana: avaliação individual com fisioterapeuta para dor lombar, ortopedia, pós-operatório e esporte. Agende no WhatsApp.",
        h1="Fisioterapia em Cotia: avaliação individual com fisioterapeuta",
        eyebrow="Fisioterapia Ortopédica & Esportiva · Granja Viana",
        direct_answer="A fisioterapia na Blue Wolf oferece avaliação individual e reabilitação focada no movimento para dor lombar, lesões ortopédicas, pós-operatório e sobrecargas esportivas. A clínica fica na Estrada da Aldeia, 699, na Granja Viana, em Cotia (SP).",
        image_asset="assets/img/wolf-postural-recovery-macas-de-recuperacao.webp",
        image_alt="Estações individuais e macas de fisioterapia da clínica Blue Wolf na Granja Viana, Cotia",
        image_caption="Sala de atendimento individual de fisioterapia na unidade Blue Wolf da Granja Viana, em Cotia.",
        prose_html=prose,
        faqs=faqs,
        service_name="Fisioterapia",
        service_type="Fisioterapia Ortopédica e Esportiva",
        wa_msg="Olá! Gostaria de agendar uma avaliação de fisioterapia na Blue Wolf em Cotia.",
    )


def build_quiropraxia(cfg: dict) -> str:
    prose = """
    <h2>O que é a quiropraxia e para quem é indicada?</h2>
    <p>A quiropraxia concentra-se na avaliação e no cuidado de disfunções biomecânicas do sistema neuro-músculo-esquelético, com atenção especial à coluna vertebral e às articulações periféricas. Na Blue Wolf, na Granja Viana, o atendimento é indicado para pessoas que buscam avaliar a causa de rigidez articular, desconforto lombar, tensão cervical ou redução de mobilidade que atrapalham o trabalho, o sono ou o treino.</p>
    <ul>
        <li><strong>Dor nas costas e dor lombar mecânica:</strong> desconfortos associados à postura prolongada, sobrecarga física ou rigidez de quadril e coluna.</li>
        <li><strong>Dor no pescoço e tensão cervical:</strong> sensação de travamento ou sobrecarga nos ombros e região cervical, muito comum em quem trabalha horas em frente a telas.</li>
        <li><strong>Limitação de mobilidade articular:</strong> perda de amplitude em coluna torácica, quadril e ombros que interfere nos gestos cotidianos ou esportivos.</li>
        <li><strong>Integração com reabilitação:</strong> quando necessário, o cuidado quiroprático pode ser combinado à <a href="../fisioterapia/">fisioterapia</a> e ao fortalecimento na <a href="../preparacao-fisica/">preparação física</a>.</li>
    </ul>

    <h2>Como é a primeira avaliação de quiropraxia na Blue Wolf?</h2>
    <p>Nenhuma manobra articular é realizada sem uma avaliação clínica prévia. No primeiro atendimento, o profissional habilitado coleta seu histórico de saúde, verifica sinais de alerta (bandeiras vermelhas), avalia postura, mobilidade segmentar da coluna e testes ortopédicos.</p>
    <p>Com base nessa avaliação, explicamos de forma clara o que foi observado e se a quiropraxia é indicada para o seu caso. Quando existem contraindicações — como suspeita de fratura, infecção, instabilidade severa ou necessidade de exame médico — o paciente é orientado a procurar avaliação médica antes de qualquer intervenção manual.</p>

    <h2>O que acontece durante a sessão de ajustes?</h2>
    <p>A sessão combina técnicas manuais precisas e controladas de acordo com a sensibilidade e o perfil de cada paciente:</p>
    <ul>
        <li><strong>Liberação de tecidos moles:</strong> preparo muscular prévio para reduzir rigidez ao redor da articulação.</li>
        <li><strong>Ajustes e mobilizações articulares:</strong> manobras específicas com intensidade adaptada — nem toda técnica produz estalido, e existem opções suaves para pacientes mais sensíveis.</li>
        <li><strong>Orientações de movimento e postura:</strong> exercícios simples de mobilidade e recomendações práticas para o dia a dia, ajudando a manter o conforto obtido na sessão.</li>
    </ul>

    <h2>Qual é a duração da sessão e com que frequência fazer?</h2>
    <p>O atendimento dura em média de 40 a 50 minutos, incluindo reavaliação, preparo muscular, ajustes ou mobilizações e orientações finais. A frequência varia conforme a resposta individual, o histórico de dor e os hábitos de cada pessoa, sendo sempre combinada de forma transparente após a primeira avaliação.</p>

    <h2>Segurança e habilitação profissional</h2>
    <p>Na Blue Wolf, seguimos rigorosamente as orientações éticas e técnicas dos conselhos profissionais de saúde. Você pode consultar a formação e os registros da nossa equipe na <a href="../equipe/">página da equipe</a> e confirmar com nossa recepção qualquer dúvida sobre indicações ou exames antes de agendar.</p>
    """
    faqs = [
        (
            "A sessão de quiropraxia dói?",
            "Os ajustes e mobilizações são realizados de forma controlada e respeitando o limite de conforto de cada paciente. O profissional adapta a técnica — inclusive utilizando mobilizações suaves — conforme sua sensibilidade e avaliação clínica.",
        ),
        (
            "Todo ajuste na quiropraxia precisa fazer estalo?",
            "Não. O estalo (cavitação articular) pode ocorrer em algumas manobras, mas não é sinônimo de eficácia nem obrigatório. Existem técnicas articulares suaves que restauram mobilidade sem som articular.",
        ),
        (
            "Quem tem hérnia de disco pode fazer quiropraxia?",
            "Depende do quadro clínico individual e da fase dos sintomas. Por isso a primeira etapa é sempre uma avaliação criteriosa, levando em conta seus exames e sinais neurológicos para definir a conduta mais segura — que pode envolver técnicas suaves de fisioterapia ou avaliação médica.",
        ),
        (
            "Qual a diferença entre quiropraxia e fisioterapia?",
            "A quiropraxia foca especialmente na avaliação biomecânica da coluna e em ajustes/mobilizações articulares. Já a fisioterapia abrange um escopo amplo de reabilitação funcional, exercícios terapêuticos, pós-operatório e recursos físicos. Na Blue Wolf, ambas podem atuar de forma integrada quando indicado.",
        ),
        (
            "Como agendar quiropraxia em Cotia na Granja Viana?",
            "Basta enviar uma mensagem pelo WhatsApp (11) 92292-8000 informando sua preferência de dia e horário. Atendemos na Estrada da Aldeia, 699, Granja Viana, Cotia/SP.",
        ),
    ]
    return build_service_page(
        cfg,
        path="/quiropraxia/",
        title="Quiropraxia em Cotia (Granja Viana) | Blue Wolf",
        description="Quiropraxia em Cotia, na Granja Viana: avaliação clínica e ajustes articulares com profissional habilitado para dor nas costas. Agende no WhatsApp.",
        h1="Quiropraxia em Cotia: avaliação e ajustes com profissional habilitado",
        eyebrow="Coluna & Mobilidade Articular · Granja Viana",
        direct_answer="A quiropraxia na Blue Wolf realiza avaliação individual e ajustes articulares conduzidos por profissional habilitado para dor nas costas, dor no pescoço e rigidez na coluna. O atendimento presencial acontece na Estrada da Aldeia, 699, Granja Viana, Cotia (SP).",
        image_asset="assets/img/wolf-postural-recovery-quiropraxia-granja-viana.webp",
        image_alt="Profissional da Blue Wolf realizando atendimento de quiropraxia na coluna em maca específica na Granja Viana, Cotia",
        image_caption="Atendimento individual de quiropraxia e mobilidade da coluna na clínica Blue Wolf, na Granja Viana.",
        prose_html=prose,
        faqs=faqs,
        service_name="Quiropraxia",
        service_type="Quiropraxia e Terapia Manual",
        wa_msg="Olá! Gostaria de agendar uma avaliação de quiropraxia na Blue Wolf (Granja Viana).",
    )


def build_recovery(cfg: dict) -> str:
    prose = """
    <h2>O que é recovery esportivo (recuperação pós-treino)?</h2>
    <p><strong>Recovery esportivo</strong> — ou <strong>recuperação pós-treino</strong> — é o conjunto de recursos físicos aplicados após treinos intensos, jogos ou competições para apoiar o relaxamento muscular, reduzir a sensação de peso nas pernas e auxiliar o corpo a retomar o ritmo entre sessões de esforço. Na Blue Wolf, em Cotia, o protocolo é selecionado após uma breve triagem individual, respeitando seu esporte, volume semanal e eventuais sensibilidades.</p>

    <h2>Quais recursos de recovery a Blue Wolf oferece em Cotia?</h2>
    <p>Reunimos em nossa sala de recuperação na Granja Viana equipamentos amplamente usados por corredores, ciclistas, triatletas, praticantes de beach tennis, futebol, lutas e musculação:</p>
    <ul>
        <li><strong>Botas de compressão pneumática (AVABOOTS):</strong> câmaras de ar que inflam e desinflam de forma sequencial nos membros inferiores, utilizadas para apoiar a circulação local e promover sensação de leveza e conforto após treinos longos ou provas.</li>
        <li><strong>Banheira de gelo (crioterapia por imersão em água fria):</strong> imersão controlada em água resfriada com monitoramento de temperatura, recurso tradicionalmente utilizado no esporte para manejo da fadiga percebida e desconforto pós-esforço.</li>
        <li><strong>Pistola massageadora (terapia percussiva):</strong> aplicação direcionada de percussão muscular para aliviar pontos de tensão, reduzir rigidez localizada e apoiar o relaxamento após treinos intensos.</li>
        <li><strong>Recursos térmicos:</strong> aplicações de calor ou contraste térmico com acessórios dedicados, combinados conforme a região mais exigida no seu treino.</li>
    </ul>

    <h2>Como é uma sessão de recovery esportivo na prática?</h2>
    <p>Ao chegar à clínica na Estrada da Aldeia, 699, conversamos rapidamente sobre o treino ou prova que você acabou de realizar, seu nível de cansaço e se existe alguma dor localizada — pois, em caso de dor aguda ou suspeita de lesão, indicamos uma avaliação completa de <a href="../fisioterapia/">fisioterapia</a> antes de realizar o recovery.</p>
    <p>A sessão dura geralmente de 20 a 40 minutos e pode combinar dois ou mais recursos (por exemplo, compressão pneumática + pistola massageadora, recursos térmicos ou imersão em água gelada). Você pode utilizar o serviço de forma avulsa após provas e treinos pesados ou encaixá-lo periodicamente na sua planilha semanal.</p>

    <h2>O que trazer para a sessão de recovery?</h2>
    <p>Venha com roupas leves de treino (shorts e camiseta). Caso queira incluir a <strong>banheira de gelo (crioterapia)</strong> no seu atendimento, traga roupa de banho (sunga, biquíni ou shorts próprio para água) e uma muda seca. Nossa equipe orienta o tempo de imersão e a temperatura adequados ao seu nível de adaptação — sem exageros e com segurança.</p>

    <h2>Quem deve ter atenção antes de fazer crioterapia ou compressão?</h2>
    <p>Pessoas com alterações vasculares importantes, trombose venosa, feridas abertas, sensibilidade extrema ao frio, hipertensão descompensada ou lesões musculares agudas ainda não avaliadas devem informar a equipe antes da sessão. A triagem inicial existe justamente para garantir que cada recurso seja utilizado com segurança.</p>
    """
    faqs = [
        (
            "Preciso ser atleta profissional para fazer recovery esportivo?",
            "Não. Atendemos atletas amadores, corredores de rua, praticantes de academia, tênis, beach tennis, ciclismo e qualquer pessoa fisicamente ativa que queira cuidar melhor da recuperação pós-treino.",
        ),
        (
            "Qual é a temperatura e o tempo na banheira de gelo?",
            "A temperatura e o tempo de permanência são ajustados conforme a adaptação individual e o objetivo da sessão, com acompanhamento da equipe. Quem nunca fez imersão em água gelada começa de forma gradual e confortável.",
        ),
        (
            "Recovery esportivo substitui a fisioterapia quando estou com dor?",
            "Não. O recovery esportivo apoia a recuperação após o esforço físico. Se você sente dor persistente, fisgada ou suspeita de lesão, o caminho correto é agendar uma avaliação de fisioterapia para investigar a causa.",
        ),
        (
            "Quanto tempo dura uma sessão com botas de compressão, crioterapia e pistola massageadora?",
            "Uma sessão de recovery costuma durar de 20 a 40 minutos, variando conforme os recursos combinados no dia.",
        ),
        (
            "Posso agendar recovery no pós-prova de corrida ou fim de semana?",
            "Sim, sujeito à disponibilidade de agenda. Envie uma mensagem no WhatsApp (11) 92292-8000 com antecedência para reservar seu horário na Granja Viana.",
        ),
    ]
    return build_service_page(
        cfg,
        path="/recovery/",
        title="Recovery Esportivo em Cotia | Blue Wolf",
        description="Recovery esportivo em Cotia, Granja Viana: botas de compressão AVABOOTS, banheira de gelo e pistola massageadora. Agende pelo WhatsApp.",
        h1="Recovery esportivo em Cotia: compressão, crioterapia e mais",
        eyebrow="Recuperação Pós-Treino · Granja Viana",
        direct_answer="O recovery esportivo (recuperação pós-treino) na Blue Wolf combina botas de compressão pneumática, banheira de gelo (crioterapia) e pistola massageadora para apoiar a recuperação física de atletas e praticantes de esportes na Granja Viana, em Cotia (SP).",
        image_asset="assets/img/wolf-postural-recovery-botas-de-compressao.webp",
        image_alt="Botas de compressão pneumática AVABOOTS na sala de recovery esportivo da Blue Wolf, Granja Viana, Cotia",
        image_caption="Botas de compressão pneumática (AVABOOTS) na sala de recovery esportivo da Blue Wolf.",
        prose_html=prose,
        faqs=faqs,
        service_name="Recovery Esportivo",
        service_type="Recovery Esportivo e Recuperação Pós-Treino",
        wa_msg="Olá! Gostaria de agendar uma sessão de recovery esportivo na Blue Wolf em Cotia.",
    )


def build_preparacao_fisica(cfg: dict) -> str:
    prose = """
    <h2>Como funciona a preparação física na Blue Wolf?</h2>
    <p>A preparação física na Blue Wolf acontece em nossa unidade na Estrada da Aldeia, 699, na Granja Viana (Cotia/SP). Os treinos são estruturados a partir de uma avaliação inicial de movimento, força e histórico físico, buscando desenvolver capacidade funcional, resistência muscular e prevenção de sobrecargas para o esporte e para a vida diária.</p>

    <h2>Para quem a preparação física é indicada?</h2>
    <ul>
        <li><strong>Praticantes de esportes:</strong> corredores, jogadores de beach tennis, tênis, futebol, lutadores e ciclistas que precisam de fortalecimento específico para suportar melhor a carga de treinos e competições.</li>
        <li><strong>Transição pós-reabilitação:</strong> pacientes que encerraram a fase aguda da <a href="../fisioterapia/">fisioterapia</a> e precisam continuar ganhando força, estabilidade e confiança com supervisão próxima.</li>
        <li><strong>Pessoas que buscam rotina ativa e prevenção de lesões:</strong> adultos que querem melhorar condicionamento, mobilidade e qualidade de movimento sem treinar no improviso.</li>
    </ul>

    <h2>O que é trabalhado nas sessões de treino?</h2>
    <p>Cada bloco de treino respeita progressão de carga e controle técnico, evitando excessos que levam a lesões:</p>
    <ul>
        <li><strong>Mobilidade e ativação:</strong> preparo articular de tornozelos, quadris, coluna torácica e ombros antes da parte principal.</li>
        <li><strong>Força e estabilidade (core e membros):</strong> exercícios funcionais e de fortalecimento adaptados ao seu nível atual e às demandas da sua modalidade ou rotina.</li>
        <li><strong>Potência, agilidade e condicionamento:</strong> estímulos progressivos para quem deseja melhorar desempenho físico e resistência com técnica segura.</li>
        <li><strong>Integração com a clínica:</strong> por estar dentro da própria estrutura da Blue Wolf, o acompanhamento conversa com a equipe de fisioterapia e <a href="../recovery/">recovery esportivo</a> sempre que necessário.</li>
    </ul>

    <h2>Como iniciar na preparação física?</h2>
    <p>O primeiro passo é agendar uma conversa e avaliação inicial pelo WhatsApp para entendermos seus objetivos, eventuais históricos de dor ou cirurgia e definir a melhor frequência semanal e os horários disponíveis para a sua rotina. Venha com tênis adequado para treino, roupa esportiva e garrafa de água.</p>
    """
    faqs = [
        (
            "Como agendar e consultar horários disponíveis para a preparação física?",
            "A preparação física acontece presencialmente na Estrada da Aldeia, 699, Granja Viana, Cotia (SP). Entre em contato pelo WhatsApp (11) 92292-8000 para consultar a disponibilidade de horários e agendar sua avaliação inicial.",
        ),
        (
            "Preciso já ter condicionamento avançado para começar?",
            "Não. Os exercícios e as cargas são adaptados ao nível inicial de cada pessoa após a avaliação de movimento e histórico físico.",
        ),
        (
            "Posso fazer preparação física depois de uma lesão ou cirurgia?",
            "Sim, desde que você já tenha liberação médica e/ou fisioterapêutica para a fase de fortalecimento. Quando ainda há dor ativa ou restrição recente, avaliamos primeiro na fisioterapia para fazer a transição com segurança.",
        ),
        (
            "A preparação física substitui a academia tradicional?",
            "Pode tanto substituir quanto complementar a musculação ou o seu esporte principal, com o diferencial de ter planejamento voltado à mecânica de movimento, prevenção de lesões e acompanhamento técnico mais próximo.",
        ),
    ]
    return build_service_page(
        cfg,
        path="/preparacao-fisica/",
        title="Preparação Física em Cotia | Blue Wolf",
        description="Preparação física na Granja Viana, Cotia: fortalecimento, treino funcional e prevenção de lesões com acompanhamento técnico. Agende no WhatsApp.",
        h1="Preparação física na Granja Viana, Cotia: força e prevenção",
        eyebrow="Força, Funcional & Prevenção · Granja Viana",
        direct_answer="A preparação física da Blue Wolf acontece na Granja Viana em Cotia (Estrada da Aldeia, 699), com foco em fortalecimento, treino funcional, prevenção de lesões e transição segura após a fisioterapia.",
        image_asset="assets/img/wolf-postural-recovery-preparacao-fisica-treino-funcional.webp",
        image_alt="Treino funcional com Aqua Bag na área de preparação física da clínica Blue Wolf na Granja Viana, Cotia",
        image_caption="Sessão de treinamento funcional e fortalecimento na unidade Blue Wolf da Granja Viana, em Cotia.",
        prose_html=prose,
        faqs=faqs,
        service_name="Preparação Física",
        service_type="Preparação Física e Treinamento Funcional",
        wa_msg="Olá! Quero saber mais e agendar a preparação física na Blue Wolf.",
    )


def build_equipe(cfg: dict) -> str:
    prefix = "../"
    path = "/equipe/"
    crumbs = [("Início", "/"), ("Equipe", path)]
    dom = cfg["marca"]["dominio"].rstrip("/")

    team_cards = []
    person_schemas = []
    for member in cfg["equipe"]:
        specs = "".join(f"<li>{esc(s)}</li>" for s in member["especialidades"])
        team_cards.append(
            f"""<article class="team-card">
                <div class="team-avatar">
                    {img_tag(prefix, 'assets/img/logo.webp', f'Blue Wolf — {member["nome"]}')}
                </div>
                <span class="team-badge">{esc(member["crefito"])}</span>
                <h2>{esc(member["nome"])}</h2>
                <p class="team-role">{esc(member["cargo"])}</p>
                <p class="feature-text">{esc(member["formacao"])}</p>
                <p class="feature-text">{esc(member["bio"])}</p>
                <ul class="nap-list">
                    {specs}
                </ul>
            </article>"""
        )
        if not member["nome"].strip().startswith("["):
            person_schemas.append({
                "@context": "https://schema.org",
                "@type": "Person",
                "name": member["nome"],
                "jobTitle": member["cargo"],
                "identifier": member["crefito"],
                "description": member["formacao"],
                "worksFor": {
                    "@type": "PhysicalTherapy",
                    "@id": f"{dom}/#clinica",
                    "name": cfg["marca"]["nome_oficial"],
                },
            })

    body = f"""
    <section class="page-hero">
        <div class="container">
            {render_breadcrumbs(prefix, crumbs)}
            <span class="eyebrow">Transparência & Qualificação · CREFITO</span>
            <h1>Conheça os profissionais da Blue Wolf</h1>
            <div class="direct-answer">
                <p>Na Blue Wolf, na Granja Viana (Cotia/SP), os atendimentos de fisioterapia, quiropraxia, recovery esportivo e preparação física são conduzidos por profissionais identificados, com formação na área da saúde e do movimento e compromisso com avaliação clínica individual.</p>
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container">
            <div class="team-grid">
                {"".join(team_cards)}
            </div>

            <div class="callout-box">
                <h3>Registro profissional e responsabilidade técnica</h3>
                <p><strong>Responsável Técnico:</strong> {esc(cfg["legal"]["responsavel_tecnico"])} ({esc(cfg["legal"]["crefito_rt"])}) · <strong>Registro PJ:</strong> {esc(cfg["legal"]["crefito_pj"])} · <strong>Razão Social:</strong> {esc(cfg["legal"]["razao_social"])} · <strong>CNPJ:</strong> {esc(cfg["legal"]["cnpj"])}.</p>
                <p>Em conformidade com as normas do COFFITO/CREFITO-3 e do Código de Defesa do Consumidor, toda conduta terapêutica é definida somente após avaliação presencial individual.</p>
            </div>

            <div class="cta-banner">
                <h2>Converse com nossa equipe e <span>agende sua avaliação</span></h2>
                <p>Tire dúvidas sobre qual profissional ou serviço é mais adequado ao seu objetivo antes da primeira visita à Estrada da Aldeia, 699.</p>
                <div class="cta-group cta-group-center">
                    <a class="cta-button cta-button-lg" href="{wa_link(cfg, 'Olá! Gostaria de agendar uma avaliação com a equipe da Blue Wolf.')}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="Equipe WhatsApp">
                        {SVGS["whatsapp"]} Agendar pelo WhatsApp
                    </a>
                    <a class="secondary-button" href="{rel_url(prefix, '/fisioterapia/')}">Conhecer a Fisioterapia</a>
                </div>
            </div>
        </div>
    </section>
    """
    return render_layout(
        cfg,
        path=path,
        prefix=prefix,
        title="Equipe de fisioterapeutas | Blue Wolf Cotia",
        description="Conheça a equipe da Blue Wolf Physiotherapy & Recovery em Cotia (Granja Viana): formação, especialidades e registros profissionais no CREFITO.",
        body_html=body,
        schemas=[breadcrumb_schema(cfg, crumbs), *person_schemas],
        wa_msg="Olá! Gostaria de agendar uma avaliação com a equipe da Blue Wolf.",
    )


def build_faq_page(cfg: dict) -> str:
    prefix = "../"
    path = "/perguntas-frequentes/"
    crumbs = [("Início", "/"), ("Perguntas Frequentes", path)]

    all_faqs = [
        (
            "Onde fica a Blue Wolf Physiotherapy & Recovery?",
            f"A clínica fica na {cfg['endereco']['logradouro']}, no bairro {cfg['endereco']['bairro']}, em {cfg['endereco']['cidade']}/SP, com acesso rápido pela Rodovia Raposo Tavares.",
        ),
        (
            "Quais cidades e bairros vocês atendem?",
            "Recebemos pacientes presencialmente na Granja Viana vindos de Cotia, Alphaville, Carapicuíba, Barueri, Embu das Artes, Vargem Grande Paulista, Itapevi, Jandira, Santana de Parnaíba e diversos bairros de São Paulo — como Morumbi, Pinheiros, Centro, Freguesia do Ó e Tatuapé.",
        ),
        (
            "Quando devo procurar um fisioterapeuta?",
            "Quando houver dor persistente na coluna, joelhos, ombros ou outras articulações, após entorses, lesões esportivas, cirurgias ortopédicas ou sempre que você sentir limitação de movimento que atrapalhe a rotina ou o treino.",
        ),
        (
            "Quanto tempo dura uma sessão de fisioterapia ou recovery?",
            "As sessões de fisioterapia duram em média de 50 a 60 minutos, as de quiropraxia de 40 a 50 minutos e as de recovery esportivo de 20 a 40 minutos, sempre com avaliação individual prévia.",
        ),
        (
            "Preciso de pedido médico para agendar avaliação na Blue Wolf?",
            "Não. O fisioterapeuta é profissional habilitado para realizar avaliação de primeiro contato. Caso você tenha exames de imagem ou encaminhamento médico (como em pós-operatórios), traga-os na primeira consulta.",
        ),
        (
            "Quais são os horários de funcionamento da Blue Wolf?",
            "Atendemos de segunda a sexta-feira das 07h às 20h e aos sábados das 08h às 14h, mediante agendamento pelo WhatsApp (11) 92292-8000.",
        ),
        (
            "O que está incluído no recovery esportivo?",
            "O recovery esportivo (recuperação pós-treino) pode combinar botas de compressão pneumática (AVABOOTS), imersão em banheira de gelo (crioterapia), pistola massageadora e recursos térmicos, definidos conforme sua necessidade no dia.",
        ),
        (
            "A quiropraxia é indicada para qualquer dor nas costas?",
            "Não existe conduta única para toda dor nas costas. Por isso realizamos uma avaliação clínica individual antes de qualquer ajuste, verificando se a quiropraxia é segura para o seu caso ou se é mais indicado seguir com fisioterapia ou avaliação médica.",
        ),
        (
            "Qual é o valor da avaliação e vocês atendem convênio?",
            "Os valores variam conforme o serviço escolhido (fisioterapia, quiropraxia, recovery ou preparação física). Envie uma mensagem pelo WhatsApp (11) 92292-8000 para receber os valores atualizados e confirmar condições de recibo para reembolso.",
        ),
        (
            "Como agendar meu horário?",
            "O agendamento é feito de forma rápida pelo WhatsApp (11) 92292-8000 ou por ligação telefônica no mesmo número. Basta informar o serviço desejado e os melhores períodos para você.",
        ),
    ]

    body = f"""
    <section class="page-hero">
        <div class="container">
            {render_breadcrumbs(prefix, crumbs)}
            <span class="eyebrow">Dúvidas Comuns · Atendimento em Cotia</span>
            <h1>Perguntas frequentes sobre fisioterapia, quiropraxia e recovery</h1>
            <div class="direct-answer">
                <p>Reunimos aqui respostas diretas sobre como funcionam as avaliações e sessões de fisioterapia, quiropraxia, recovery esportivo e preparação física na Blue Wolf, na Granja Viana (Cotia/SP).</p>
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container content-layout">
            <div>
                {render_faqs(all_faqs)}
            </div>
            {render_sidebar(cfg, prefix, 'Olá! Tenho uma dúvida sobre os atendimentos da Blue Wolf.', path)}
        </div>
    </section>
    """
    return render_layout(
        cfg,
        path=path,
        prefix=prefix,
        title="Perguntas frequentes sobre fisioterapia | Blue Wolf",
        description="Tire dúvidas sobre fisioterapia, quiropraxia, recovery esportivo, preparação física, duração das sessões e agendamentos na Blue Wolf em Cotia.",
        body_html=body,
        schemas=[breadcrumb_schema(cfg, crumbs), faq_schema(all_faqs)],
        wa_msg="Olá! Tenho uma dúvida sobre os atendimentos da Blue Wolf.",
    )


def build_contato(cfg: dict) -> str:
    prefix = "../"
    path = "/contato/"
    crumbs = [("Início", "/"), ("Contato", path)]
    horarios_items = "".join(
        f"<li><strong>{esc(h['dias'])}:</strong> {esc(h['horario'])}</li>"
        for h in cfg["horarios"]["lista"]
    )
    body = f"""
    <section class="page-hero">
        <div class="container">
            {render_breadcrumbs(prefix, crumbs)}
            <span class="eyebrow">Estrada da Aldeia, 699 · Granja Viana, Cotia</span>
            <h1>Como chegar e agendar sua avaliação</h1>
            <div class="direct-answer">
                <p>A Blue Wolf Physiotherapy & Recovery atende presencialmente na Estrada da Aldeia, 699, Granja Viana, Cotia (SP). Agende sua avaliação de fisioterapia, quiropraxia, recovery esportivo ou preparação física pelo WhatsApp {esc(cfg["contato"]["telefone_display"])}.</p>
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container">
            <div class="contact-grid">
                <div class="sidebar-card">
                    <h2>Endereço, telefone e horários</h2>
                    <ul class="nap-list">
                        <li>{SVGS["map_pin"]}<span><strong>Endereço oficial:</strong><br>{esc(address_line(cfg))}<br><small>{esc(cfg["endereco"]["referencia"])}</small></span></li>
                        <li>{SVGS["phone"]}<span><strong>Telefone e WhatsApp:</strong><br><a href="tel:{cfg["contato"]["telefone_e164"]}" data-track="telefone" data-track-label="Página Contato Telefone">{esc(cfg["contato"]["telefone_display"])}</a></span></li>
                        <li>{SVGS["instagram"]}<span><strong>Instagram oficial:</strong><br><a href="{cfg["contato"]["instagram_url"]}" target="_blank" rel="noopener noreferrer">{esc(cfg["contato"]["instagram_handle"])}</a></span></li>
                    </ul>
                    <h3>Horários de atendimento</h3>
                    <ul class="nap-list">
                        {horarios_items}
                    </ul>
                    <div class="cta-group">
                        <a class="cta-button" href="{wa_link(cfg, 'Olá! Gostaria de agendar uma avaliação na Blue Wolf (Estrada da Aldeia, 699).')}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="Página Contato WhatsApp">
                            {SVGS["whatsapp"]} Agendar pelo WhatsApp
                        </a>
                        <a class="secondary-button" href="{cfg["contato"]["maps_url"]}" target="_blank" rel="noopener noreferrer" data-track="como_chegar" data-track-label="Página Contato Rota">
                            {SVGS["map_pin"]} Abrir rota no Google Maps
                        </a>
                    </div>
                </div>

                <div class="map-wrapper">
                    <iframe
                        title="Mapa de localização da Blue Wolf na Estrada da Aldeia, 699, Granja Viana, Cotia"
                        src="{cfg["contato"]["maps_embed_url"]}"
                        loading="lazy"
                        referrerpolicy="no-referrer-when-downgrade">
                    </iframe>
                </div>
            </div>

            <div class="callout-box">
                <h3>Orientações para sua primeira visita</h3>
                <p>Para aproveitar melhor sua avaliação, chegue com cerca de 10 minutos de antecedência, vista roupas confortáveis de movimento e traga exames de imagem ou laudos médicos caso já os possua. Para sessões com banheira de gelo no <a href="{rel_url(prefix, '/recovery/')}">recovery esportivo</a>, traga roupa de banho.</p>
            </div>
        </div>
    </section>
    """
    return render_layout(
        cfg,
        path=path,
        prefix=prefix,
        title="Agendar avaliação | Blue Wolf, Estrada da Aldeia, 699",
        description="Como chegar à Blue Wolf na Estrada da Aldeia, 699, Granja Viana, Cotia/SP. Horários, telefone, mapa e agendamento de avaliação pelo WhatsApp.",
        body_html=body,
        schemas=[base_clinic_schema(cfg), breadcrumb_schema(cfg, crumbs)],
        wa_msg="Olá! Gostaria de agendar uma avaliação na Blue Wolf (Estrada da Aldeia, 699).",
    )


def build_region_page(cfg: dict, r: dict) -> str:
    prefix = "../../"
    path = f"/regiao/{r['slug']}/"
    nome = r["nome"]
    crumbs = [("Início", "/"), ("Regiões Atendidas", "/regiao/cotia/"), (nome, path)]

    other_regions = "".join(
        f'<a class="region-card" href="{rel_url(prefix, f"/regiao/{o["slug"]}/")}"><strong>{esc(o["nome"])}</strong><span>Aprox. {esc(o["tempo"])}</span></a>'
        for o in REGIONS
        if o["slug"] != r["slug"]
    )

    wa_msg = f"Olá! Sou de {nome} e gostaria de agendar uma avaliação na Blue Wolf na Granja Viana."

    prose = f"""
    <h2>Como chegar à Blue Wolf saindo de {esc(nome)}?</h2>
    <p>{esc(r["trajeto"])}</p>
    <p><strong>Tempo médio estimado de carro:</strong> {esc(r["tempo"])} (dependendo do trânsito no horário; recomendamos conferir a rota em tempo real antes de sair). <strong>Principais vias de acesso:</strong> {esc(r["via"])}.</p>
    <p>{esc(r["referencias"])}</p>
    <p>Nosso endereço oficial é <strong>{esc(address_line(cfg))}</strong>. Atendemos exclusivamente em nossa unidade presencial na Granja Viana, com horários agendados para evitar espera.</p>

    <h2>Serviços mais buscados por quem vem de {esc(nome)}</h2>
    <p>{esc(r["servicos_destaque"])}</p>
    <ul>
        <li><a href="{rel_url(prefix, '/fisioterapia/')}"><strong>Fisioterapia ortopédica e esportiva:</strong></a> avaliação individual para dor lombar, cervical, joelho, ombro, pós-operatório e retorno ao esporte.</li>
        <li><a href="{rel_url(prefix, '/quiropraxia/')}"><strong>Quiropraxia:</strong></a> avaliação biomecânica da coluna e ajustes articulares com profissional habilitado.</li>
        <li><a href="{rel_url(prefix, '/recovery/')}"><strong>Recovery esportivo (recuperação pós-treino):</strong></a> botas de compressão pneumática (AVABOOTS), banheira de gelo (crioterapia) e pistola massageadora.</li>
        <li><a href="{rel_url(prefix, '/preparacao-fisica/')}"><strong>Preparação física:</strong></a> fortalecimento, treino funcional e prevenção de lesões.</li>
    </ul>

    <h2>Mapa e rota até a unidade na Granja Viana</h2>
    <div class="map-wrapper" style="margin-bottom: 1.5rem;">
        <iframe
            title="Rota de {esc(nome)} até a Blue Wolf na Estrada da Aldeia, 699, Granja Viana, Cotia"
            src="{cfg["contato"]["maps_embed_url"]}"
            loading="lazy"
            referrerpolicy="no-referrer-when-downgrade">
        </iframe>
    </div>
    <p>Antes de se deslocar de {esc(nome)}, confirme seu horário pelo WhatsApp <a href="{wa_link(cfg, wa_msg)}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="Região {esc(nome)} WhatsApp">{esc(cfg["contato"]["telefone_display"])}</a> e tire qualquer dúvida sobre estacionamento no local ou preparo para a sessão. Conheça também nossa <a href="{rel_url(prefix, '/equipe/')}">equipe e registros no CREFITO</a> e nossa página de <a href="{rel_url(prefix, '/perguntas-frequentes/')}">perguntas frequentes</a>.</p>
    """

    body = f"""
    <section class="page-hero">
        <div class="container">
            {render_breadcrumbs(prefix, crumbs)}
            <span class="eyebrow">Atendimento Presencial na Granja Viana · Aprox. {esc(r["tempo"])} de {esc(nome)}</span>
            <h1>Fisioterapia para quem mora em {esc(nome)}</h1>
            <div class="direct-answer">
                <p>{esc(r["intro"])}</p>
            </div>
            <div class="cta-group">
                <a class="cta-button" href="{wa_link(cfg, wa_msg)}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="Hero Região {esc(nome)}">
                    {SVGS["whatsapp"]} Agendar Avaliação pelo WhatsApp
                </a>
                <a class="secondary-button" href="{cfg["contato"]["maps_url"]}" target="_blank" rel="noopener noreferrer" data-track="como_chegar" data-track-label="Hero Região {esc(nome)} Rota">
                    {SVGS["map_pin"]} Traçar rota no Google Maps
                </a>
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container content-layout">
            <article class="prose">
                {prose}
            </article>
            {render_sidebar(cfg, prefix, wa_msg, path)}
        </div>
    </section>

    <section class="section section-alt">
        <div class="container">
            <div class="section-header">
                <h2 class="section-title">Outras cidades <span>atendidas</span></h2>
                <p class="section-desc">Veja também rotas para a Blue Wolf a partir de outras regiões próximas à Granja Viana.</p>
            </div>
            <div class="regions-grid">
                {other_regions}
            </div>
        </div>
    </section>
    """
    return render_layout(
        cfg,
        path=path,
        prefix=prefix,
        title=f"Fisioterapia perto de {nome} | Blue Wolf",
        description=f"Fisioterapia, quiropraxia e recovery perto de {nome}. Unidade na Estrada da Aldeia, 699, Granja Viana (Cotia). Agende sua avaliação no WhatsApp.",
        body_html=body,
        schemas=[base_clinic_schema(cfg), breadcrumb_schema(cfg, crumbs)],
        wa_msg=wa_msg,
    )


def build_privacidade(cfg: dict) -> str:
    prefix = "../"
    path = "/politica-de-privacidade/"
    crumbs = [("Início", "/"), ("Política de Privacidade", path)]
    body = f"""
    <section class="page-hero">
        <div class="container">
            {render_breadcrumbs(prefix, crumbs)}
            <span class="eyebrow">LGPD · Lei nº 13.709/2018</span>
            <h1>Política de Privacidade e Cookies</h1>
            <div class="direct-answer">
                <p>Esta política explica como a {esc(cfg["marca"]["nome_oficial"])} trata dados pessoais e informações de navegação coletados por meio deste site e dos canais de agendamento, em conformidade com a Lei Geral de Proteção de Dados (LGPD).</p>
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container">
            <article class="prose" style="max-width: 860px;">
                <h2>1. Controlador dos dados</h2>
                <p><strong>{esc(cfg["legal"]["razao_social"])}</strong> ({esc(cfg["marca"]["nome_oficial"])}), CNPJ {esc(cfg["legal"]["cnpj"])}, localizada na {esc(address_line(cfg))}.</p>

                <h2>2. Quais dados podem ser coletados</h2>
                <ul>
                    <li><strong>Dados de contato fornecidos voluntariamente:</strong> quando você inicia uma conversa pelo WhatsApp ou telefone para agendar avaliação ou tirar dúvidas (nome, telefone e informações que você optar por compartilhar).</li>
                    <li><strong>Dados de saúde (dados pessoais sensíveis):</strong> informações clínicas e histórico físico são tratados exclusivamente no contexto do atendimento presencial de saúde, sob sigilo profissional e obrigações legais dos conselhos de classe. Recomendamos não enviar exames detalhados ou informações clínicas sensíveis em comentários públicos.</li>
                    <li><strong>Dados de navegação e medição:</strong> quando ferramentas de análise (como Google Analytics 4) estiverem ativas, dados agregados de visitação (páginas acessadas, cliques em botões de contato e tipo de dispositivo) podem ser coletados para melhorar a experiência e o conteúdo do site.</li>
                </ul>

                <h2>3. Finalidade do tratamento</h2>
                <p>Os dados são utilizados exclusivamente para: responder solicitações de agendamento e informações; prestar serviços de fisioterapia, quiropraxia, recovery esportivo e preparação física; cumprir obrigações legais e regulatórias; e mensurar o desempenho técnico do site.</p>

                <h2>4. Compartilhamento e serviços de terceiros</h2>
                <p>Não comercializamos dados pessoais. Links deste site podem direcionar para serviços externos como WhatsApp (Meta), Instagram e Google Maps, que possuem políticas de privacidade próprias.</p>

                <h2>5. Direitos do titular de dados</h2>
                <p>Nos termos da LGPD, você pode solicitar confirmação da existência de tratamento, acesso, correção ou eliminação de dados pessoais (observados os prazos legais de guarda de prontuários de saúde) entrando em contato pelo telefone/WhatsApp {esc(cfg["contato"]["telefone_display"])} ou presencialmente na clínica.</p>

                <h2>6. Atualizações desta política</h2>
                <p>Esta política pode ser atualizada periodicamente para refletir melhorias no site ou ajustes legais. Última atualização: {TODAY}.</p>
            </article>
        </div>
    </section>
    """
    return render_layout(
        cfg,
        path=path,
        prefix=prefix,
        title="Política de Privacidade (LGPD) | Blue Wolf Cotia",
        description="Política de privacidade, proteção de dados pessoais sensíveis de saúde (LGPD) e uso de cookies da Blue Wolf Physiotherapy & Recovery em Cotia.",
        body_html=body,
        schemas=[breadcrumb_schema(cfg, crumbs)],
    )


def build_404(cfg: dict) -> str:
    prefix = "/"
    body = f"""
    <section class="page-hero">
        <div class="container">
            <span class="eyebrow">Erro 404</span>
            <h1>Página não encontrada</h1>
            <div class="direct-answer">
                <p>O endereço que você tentou acessar não foi encontrado ou foi atualizado. Use os atalhos abaixo para acessar os serviços, horários e endereço da Blue Wolf em Cotia.</p>
            </div>
            <div class="cta-group">
                <a class="cta-button" href="/">Voltar para a página inicial</a>
                <a class="secondary-button" href="{wa_link(cfg, 'Olá! Vim pelo site da Blue Wolf e preciso de ajuda para agendar.')}" target="_blank" rel="noopener noreferrer" data-track="whatsapp" data-track-label="404 WhatsApp">
                    {SVGS["whatsapp"]} Falar no WhatsApp
                </a>
            </div>
        </div>
    </section>

    <section class="section">
        <div class="container">
            <div class="regions-grid">
                <a class="region-card" href="/fisioterapia/"><strong>Fisioterapia em Cotia</strong><span>Avaliação e reabilitação individual</span></a>
                <a class="region-card" href="/quiropraxia/"><strong>Quiropraxia</strong><span>Avaliação e ajustes na Granja Viana</span></a>
                <a class="region-card" href="/recovery/"><strong>Recovery Esportivo</strong><span>Compressão, gelo e pistola massageadora</span></a>
                <a class="region-card" href="/preparacao-fisica/"><strong>Preparação Física</strong><span>Fortalecimento, funcional e prevenção</span></a>
                <a class="region-card" href="/equipe/"><strong>Equipe e CREFITO</strong><span>Conheça nossos profissionais</span></a>
                <a class="region-card" href="/contato/"><strong>Contato e Como Chegar</strong><span>Estrada da Aldeia, 699</span></a>
            </div>
        </div>
    </section>
    """
    return render_layout(
        cfg,
        path="/404.html",
        prefix=prefix,
        title="Página não encontrada (404) | Blue Wolf Cotia",
        description="Página não encontrada no site da Blue Wolf Physiotherapy & Recovery. Acesse fisioterapia, quiropraxia, recovery esportivo, preparação física e contato.",
        body_html=body,
        schemas=[],
        noindex=True,
    )


def write_text(rel_path: str, content: str) -> None:
    full = ROOT / rel_path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(content, encoding="utf-8")


def main() -> None:
    cfg = load_config()
    dom = cfg["marca"]["dominio"].rstrip("/")

    pages: list[tuple[str, str, str, str]] = [
        ("index.html", "/", "1.0", build_home(cfg)),
        ("fisioterapia/index.html", "/fisioterapia/", "0.9", build_fisioterapia(cfg)),
        ("quiropraxia/index.html", "/quiropraxia/", "0.9", build_quiropraxia(cfg)),
        ("recovery/index.html", "/recovery/", "0.9", build_recovery(cfg)),
        ("preparacao-fisica/index.html", "/preparacao-fisica/", "0.9", build_preparacao_fisica(cfg)),
        ("equipe/index.html", "/equipe/", "0.8", build_equipe(cfg)),
        ("perguntas-frequentes/index.html", "/perguntas-frequentes/", "0.8", build_faq_page(cfg)),
        ("contato/index.html", "/contato/", "0.8", build_contato(cfg)),
        ("politica-de-privacidade/index.html", "/politica-de-privacidade/", "0.3", build_privacidade(cfg)),
    ]

    for r in REGIONS:
        pages.append((
            f"regiao/{r['slug']}/index.html",
            f"/regiao/{r['slug']}/",
            "0.7",
            build_region_page(cfg, r),
        ))

    for file_rel, _, _, html_content in pages:
        write_text(file_rel, html_content)

    # 404 page (excluded from sitemap)
    write_text("404.html", build_404(cfg))

    # sitemap.xml
    url_entries = "\n".join(
        f"""  <url>
    <loc>{dom}{url_path}</loc>
    <lastmod>{TODAY}</lastmod>
    <priority>{prio}</priority>
  </url>"""
        for _, url_path, prio, _ in pages
    )
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{url_entries}
</urlset>
"""
    write_text("sitemap.xml", sitemap)

    # robots.txt
    robots = f"""User-agent: *
Allow: /

# Robos de busca e descoberta em IA liberados explicitamente
User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {dom}/sitemap.xml
"""
    write_text("robots.txt", robots)

    # llms.txt
    region_lines = "\n".join(
        f"- [Fisioterapia perto de {r['nome']}]({dom}/regiao/{r['slug']}/): acesso de aprox. {r['tempo']} via {r['via']}."
        for r in REGIONS
    )
    llms_txt = f"""# {cfg['marca']['nome_oficial']}

> {cfg['marca']['descricao_curta']}

## Dados principais (NAP)
- Nome oficial: {cfg['marca']['nome_oficial']}
- Endereço: {address_line(cfg)}
- Telefone / WhatsApp: {cfg['contato']['telefone_display']} ({cfg['contato']['telefone_schema']})
- Instagram: {cfg['contato']['instagram_url']}
- Horários: {cfg['horarios']['resumo']}

## Serviços principais
- [Fisioterapia em Cotia e Granja Viana]({dom}/fisioterapia/): fisioterapia ortopédica, esportiva, dor lombar e reabilitação pós-operatória com avaliação individual.
- [Quiropraxia em Cotia (Granja Viana)]({dom}/quiropraxia/): avaliação clínica e ajustes articulares com profissional habilitado para dor nas costas e pescoço.
- [Recovery Esportivo em Cotia]({dom}/recovery/): recuperação pós-treino com botas de compressão pneumática (AVABOOTS), banheira de gelo (crioterapia) e pistola massageadora.
- [Preparação Física em Cotia]({dom}/preparacao-fisica/): fortalecimento, treino funcional e prevenção de lesões com acompanhamento técnico.

## Confiança e contato
- [Equipe e CREFITO]({dom}/equipe/): profissionais, formação e registros.
- [Perguntas Frequentes]({dom}/perguntas-frequentes/): respostas diretas sobre avaliação, duração, horários e agendamento.
- [Contato e Como Chegar]({dom}/contato/): endereço completo, mapa e link direto de WhatsApp.
- [Política de Privacidade (LGPD)]({dom}/politica-de-privacidade/): tratamento de dados pessoais e de saúde.

## Regiões atendidas (Cotia, Granja Viana, Alphaville, São Paulo e cidades vizinhas)
{region_lines}
"""
    write_text("llms.txt", llms_txt)

    print(f"Geradas {len(pages) + 1} paginas HTML + sitemap.xml + robots.txt + llms.txt com sucesso!")


if __name__ == "__main__":
    main()
