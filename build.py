#!/usr/bin/env python3
"""Gera as páginas estáticas do Amora Pet 2.0 (HTML puro, compatível com GitHub Pages).
Uso:  python3 tools/build.py      (executar na raiz do projeto)
Edite os dados da clínica em SITE logo abaixo e rode novamente."""
import os, json, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ============ DADOS DA CLÍNICA (edite aqui) ============
SITE = {
    "name": "Amora Pet",
    "slogan": "Cuidado que conecta vidas.",
    "whatsapp": "5598985963673",          # mesmo número do PetVida
    "whatsapp_label": "(98) 98596-3673",
    "address": "",                         # ex.: "Rua das Flores, 123 — Bairro, Cidade/UF"
    "maps_query": "",                      # ex.: "Rua das Flores 123 Cidade UF" (ativa o mapa)
    "email": "",
    "instagram": "",
    "hours": [("Segunda a sexta", "08h às 18h"), ("Sábado", "08h às 15h"), ("Domingo", "Fechado")],
}
SUPABASE_URL = "https://ejrqwpkhnbuyopcqyzos.supabase.co"
SUPABASE_KEY = "sb_publishable_hJps-2a6jZZWEXFB7dTt8g_Qi94fbaf"   # chave pública (publishable). NUNCA coloque service_role aqui.
SUPABASE_JS = "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js"
# =======================================================

def e(s): return html.escape(str(s), quote=True)

P = {  # paths dos ícones (estilo traço, 24x24)
 "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
 "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 "drop": '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"/>',
 "steth": '<path d="M11 2v2M5 2v2M5 3H4a2 2 0 0 0-2 2v4a6 6 0 0 0 12 0V5a2 2 0 0 0-2-2h-1M8 15a6 6 0 0 0 12 0v-3"/><circle cx="20" cy="10" r="2"/>',
 "scissors": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.12 15.88M14.47 14.48 20 20M8.12 8.12 12 12"/>',
 "flask": '<path d="M10 2v7.527a2 2 0 0 1-.211.896L4.72 20.55a1 1 0 0 0 .9 1.45h12.76a1 1 0 0 0 .9-1.45l-5.069-10.127A2 2 0 0 1 14 9.527V2M8.5 2h7"/>',
 "pin": '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
 "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
 "x": '<path d="M18 6 6 18M6 6l12 12"/>',
 "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
 "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
 "cpu": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M15 2v2M15 20v2M2 15h2M2 9h2M20 15h2M20 9h2M9 2v2M9 20v2"/>',
 "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
 "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7z"/><path d="M14 2v4a2 2 0 0 0 2 2h4M8 13h8M8 17h6"/>',
 "chat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
 "grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/>',
 "tag": '<path d="M12.586 2.586A2 2 0 0 0 11.172 2H4a2 2 0 0 0-2 2v7.172a2 2 0 0 0 .586 1.414l8.704 8.704a2.426 2.426 0 0 0 3.42 0l6.58-6.58a2.426 2.426 0 0 0 0-3.42z"/><circle cx="7.5" cy="7.5" r=".5"/>',
 "print": '<path d="M6 9V2h12v7M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/>',
 "plus": '<path d="M5 12h14M12 5v14"/>',
 "paw": '<circle cx="11" cy="4" r="2"/><circle cx="18" cy="8" r="2"/><circle cx="4" cy="8" r="2"/><circle cx="8" cy="13" r="0"/><path d="M9 10a5 5 0 0 1 5 5v3.5a3.5 3.5 0 0 1-6.84 1.045Q6.52 17.48 4.46 16.84A3.5 3.5 0 0 1 5.5 10Z"/>',
 "sparkle": '<path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"/>',
 "logout": '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/>',
 "edit": '<path d="M12 20h9M16.376 3.622a1 1 0 0 1 3.002 3.002L7.368 18.635a2 2 0 0 1-.855.506l-2.872.838a.5.5 0 0 1-.62-.62l.838-2.872a2 2 0 0 1 .506-.854z"/>',
 "trash": '<path d="M3 6h18M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/>',
 "wa": '<path d="M3 21l1.65-4.9A8.5 8.5 0 1 1 8 19.4z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1.2-1.3-2-1-.9.7a3.6 3.6 0 0 1-1.9-1.9l.7-.9-1-2z"/>',
}
def ico(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{P[name]}</svg>'

# ---- Logo Amora Pet: pata cuja almofada é uma amora (7 drupas) com folha verde ----
def logo_mark(size=44, uid="a"):
    dr = [(26,35),(38,35),(19,44.5),(32,44.5),(45,44.5),(26,54),(38,54)]
    toes = [(9,28,5.6),(21,16,6.2),(43,16,6.2),(55,28,5.6)]
    g = f'<linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a3fb0"/><stop offset="1" stop-color="#4A1F70"/></linearGradient>'
    s = f'<svg viewBox="0 0 64 64" width="{size}" height="{size}" role="img" aria-label="Logotipo Amora Pet"><defs>{g}</defs>'
    for cx,cy,r in toes: s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#g{uid})"/>'
    for cx,cy in dr:
        s += f'<circle cx="{cx}" cy="{cy}" r="7.3" fill="url(#g{uid})"/><circle cx="{cx-2.3}" cy="{cy-2.4}" r="1.7" fill="#fff" opacity=".38"/>'
    s += '<path d="M32 28.5C27.2 24.2 27.4 17.6 32 11.5c4.6 6.1 4.8 12.7 0 17z" fill="#7FBF9E"/><path d="M32 27V15" stroke="#2F6B4F" stroke-width="1.2" stroke-linecap="round" opacity=".7"/></svg>'
    return s

def brand(uid="h"):
    return f'<a class="brand" href="index.html" aria-label="Amora Pet — página inicial">{logo_mark(44, uid)}<span class="brand-text"><strong>Amora<b> Pet</b></strong><small>Cuidado que conecta vidas</small></span></a>'

# ---- Ilustração original: cão e gato (flat) ----
def hero_pets():
    return '''<svg class="pets" viewBox="0 0 500 510" aria-hidden="true">
 <!-- gato -->
 <g>
  <ellipse cx="368" cy="448" rx="88" ry="62" fill="#EDE6F6"/>
  <path d="M296 306 L300 236 L344 276Z" fill="#EDE6F6"/><path d="M426 306 L422 236 L378 276Z" fill="#EDE6F6"/>
  <path d="M307 290 L308 258 L332 277Z" fill="#F2B8CF"/><path d="M415 290 L414 258 L390 277Z" fill="#F2B8CF"/>
  <circle cx="362" cy="340" r="76" fill="#EDE6F6"/>
  <path d="M348 270v18M362 266v22M376 270v18" stroke="#C7B8E0" stroke-width="6" stroke-linecap="round"/>
  <ellipse cx="335" cy="338" rx="11" ry="13" fill="#7FBF9E"/><ellipse cx="389" cy="338" rx="11" ry="13" fill="#7FBF9E"/>
  <ellipse cx="335" cy="338" rx="4" ry="10" fill="#2B1245"/><ellipse cx="389" cy="338" rx="4" ry="10" fill="#2B1245"/>
  <circle cx="338" cy="333" r="2.5" fill="#fff"/><circle cx="392" cy="333" r="2.5" fill="#fff"/>
  <path d="M355 358h14l-7 8z" fill="#E88FB0"/>
  <path d="M362 366q-9 12-19 4M362 366q9 12 19 4" fill="none" stroke="#5B2A86" stroke-width="3" stroke-linecap="round"/>
  <path d="M310 360l-34-6M310 370l-34 6M414 360l34-6M414 370l34 6" stroke="#B9A9D3" stroke-width="2.6" stroke-linecap="round"/>
 </g>
 <!-- cão -->
 <g>
  <ellipse cx="190" cy="438" rx="104" ry="64" fill="#F2C98F"/>
  <path d="M96 398Q190 440 284 398L292 420Q190 468 88 420Z" fill="#F2B8CF"/>
  <circle cx="190" cy="436" r="12" fill="#fff"/><path d="M190 441c-5-3.5-6.5-6-4.2-8 1.6-1.4 3.4-.6 4.2.8.8-1.4 2.6-2.2 4.2-.8 2.3 2-.2 4.5-4.2 8z" fill="#E88FB0"/>
  <ellipse cx="102" cy="304" rx="35" ry="72" transform="rotate(14 102 304)" fill="#D9A460"/>
  <ellipse cx="278" cy="304" rx="35" ry="72" transform="rotate(-14 278 304)" fill="#D9A460"/>
  <ellipse cx="190" cy="298" rx="96" ry="90" fill="#F2C98F"/>
  <ellipse cx="190" cy="334" rx="54" ry="42" fill="#FBE8CE"/>
  <path d="M184 346q6 34 6 34t6-34z" fill="#E88FB0" transform="translate(0 6)"/>
  <ellipse cx="190" cy="316" rx="17" ry="12" fill="#3A2230"/><ellipse cx="185" cy="312" rx="5" ry="2.8" fill="#fff" opacity=".5"/>
  <path d="M190 328v14M190 342q-13 13-26 2M190 342q13 13 26 2" fill="none" stroke="#3A2230" stroke-width="4" stroke-linecap="round"/>
  <circle cx="156" cy="282" r="9" fill="#2B1245"/><circle cx="224" cy="282" r="9" fill="#2B1245"/>
  <circle cx="159" cy="278.5" r="3" fill="#fff"/><circle cx="227" cy="278.5" r="3" fill="#fff"/>
  <path d="M138 262q18-12 34-2M208 260q16-10 34 2" fill="none" stroke="#C48A45" stroke-width="5" stroke-linecap="round"/>
 </g>
 <!-- amoras decorativas -->
 <g opacity=".95"><circle cx="60" cy="118" r="9" fill="#F2B8CF"/><circle cx="440" cy="92" r="6" fill="#7FBF9E"/><circle cx="452" cy="206" r="10" fill="#F2B8CF" opacity=".7"/><circle cx="82" cy="190" r="5" fill="#fff" opacity=".7"/></g>
</svg>'''

def about_art():
    return '''<svg viewBox="0 0 400 340" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
 <defs><linearGradient id="ab" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5B2A86"/><stop offset="1" stop-color="#8a4cc0"/></linearGradient></defs>
 <rect width="400" height="340" fill="#EFE6F7"/>
 <circle cx="330" cy="40" r="120" fill="#FBE4EE"/><circle cx="40" cy="320" r="130" fill="#E3F3EA"/>
 <g transform="translate(110 56) scale(2.9)">''' + "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#ab)"/>' for cx,cy,r in [(9,28,5.6),(21,16,6.2),(43,16,6.2),(55,28,5.6)]
    ) + "".join(
        f'<circle cx="{cx}" cy="{cy}" r="7.3" fill="url(#ab)"/><circle cx="{cx-2.3}" cy="{cy-2.4}" r="1.7" fill="#fff" opacity=".4"/>' for cx,cy in [(26,35),(38,35),(19,44.5),(32,44.5),(45,44.5),(26,54),(38,54)]
    ) + '''<path d="M32 28.5C27.2 24.2 27.4 17.6 32 11.5c4.6 6.1 4.8 12.7 0 17z" fill="#7FBF9E"/></g>
</svg>'''

NAV = [("index.html", "Início"), ("sobre.html", "Sobre nós"), ("servicos.html", "Serviços"), ("precos.html", "Preços"), ("localizacao.html", "Localização"), ("contato.html", "Contato")]
SERVICE_PAGES = {"servicos.html", "consultas.html", "banho-e-tosa.html", "tratamentos.html"}

def is_active(fname, href):
    if href == fname: return True
    return href == "servicos.html" and fname in SERVICE_PAGES

def header(fname):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if is_active(fname,h) else ""}>{l}</a>' for h,l in NAV)
    drawer_links = "".join(f'<a class="link" href="{h}"{" aria-current=\"page\"" if is_active(fname,h) else ""}>{l}</a>' for h,l in NAV)
    return f'''<a class="skip" href="#conteudo">Ir para o conteúdo</a>
<header class="site-header" id="top"><div class="container nav">
 {brand("h")}
 <nav class="nav-links" aria-label="Navegação principal">{links}</nav>
 <div class="nav-cta">
  <a class="btn btn-ghost btn-sm" href="admin.html" data-admin-only hidden>{ico("grid")} Painel</a>
  <a class="btn btn-ghost btn-sm" href="login.html" data-auth-out>{ico("user")} Entrar</a>
  <a class="btn btn-ghost btn-sm" href="conta.html" data-auth-in hidden>{ico("user")} Minha conta</a>
  <a class="btn btn-sm" href="agendar.html">{ico("calendar")} Agendar</a>
 </div>
 <button class="menu-btn" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="drawer" data-menu-open>{ico("menu")}</button>
</div></header>
<div class="drawer" id="drawer" aria-hidden="true"><div class="scrim" data-menu-close></div>
 <div class="panel" role="dialog" aria-label="Menu">
  <div class="panel-top">{brand("d")}<button class="x-btn" type="button" aria-label="Fechar menu" data-menu-close>{ico("x")}</button></div>
  {drawer_links}
  <a class="link" href="admin.html" data-admin-only hidden>{ico("grid")} Painel administrativo</a>
  <a class="btn btn-ghost" href="login.html" data-auth-out>{ico("user")} Entrar</a>
  <a class="btn btn-ghost" href="cadastro.html" data-auth-out>Criar conta</a>
  <a class="btn btn-ghost" href="conta.html" data-auth-in hidden>{ico("user")} Minha conta</a>
  <button class="btn btn-ghost" type="button" data-logout data-auth-in hidden>{ico("logout")} Sair</button>
  <a class="btn" href="agendar.html">{ico("calendar")} Agendar atendimento</a>
 </div></div>'''

def wa_link(msg="Olá! Gostaria de falar com a Amora Pet."):
    from urllib.parse import quote
    return f'https://wa.me/{SITE["whatsapp"]}?text={quote(msg)}'

def addr_text():
    return SITE["address"] or "Endereço a confirmar — fale conosco pelo WhatsApp"

def footer():
    hours = "".join(f"<li>{e(d)}: {e(h)}</li>" for d,h in SITE["hours"])
    extra = ""
    if SITE["email"]: extra += f'<li class="foot-line">{ico("mail")}<a href="mailto:{e(SITE["email"])}">{e(SITE["email"])}</a></li>'
    return f'''<footer class="site-footer"><div class="container">
 <div class="foot-grid">
  <div class="foot-brand">{brand("f")}<p>{SITE["slogan"]} Atendimento veterinário com carinho, tecnologia e transparência para cães e gatos.</p></div>
  <div><h4>Navegue</h4><ul><li><a href="index.html">Início</a></li><li><a href="sobre.html">Sobre nós</a></li><li><a href="servicos.html">Serviços</a></li><li><a href="precos.html">Preços</a></li><li><a href="localizacao.html">Localização</a></li><li><a href="contato.html">Contato</a></li></ul></div>
  <div><h4>Serviços</h4><ul><li><a href="consultas.html">Consultas veterinárias</a></li><li><a href="banho-e-tosa.html">Banho e tosa</a></li><li><a href="tratamentos.html">Tratamentos</a></li><li><a href="agendar.html">Agendar atendimento</a></li></ul></div>
  <div><h4>Área do tutor</h4><ul><li><a href="cadastro.html">Criar conta</a></li><li><a href="login.html">Entrar</a></li><li><a href="conta.html">Meus animais</a></li><li><a href="recuperar-senha.html">Recuperar senha</a></li></ul></div>
  <div><h4>Fale conosco</h4><ul>
   <li class="foot-line">{ico("wa")}<a href="{wa_link()}" target="_blank" rel="noopener noreferrer">WhatsApp {e(SITE["whatsapp_label"])}</a></li>
   <li class="foot-line">{ico("pin")}<span>{e(addr_text())}</span></li>
   <li class="foot-line">{ico("clock")}<span><ul style="gap:2px">{hours}</ul></span></li>{extra}
  </ul></div>
 </div>
 <div class="foot-bottom"><span>© 2026 Amora Pet · {SITE["slogan"]}</span><span>Este site não substitui avaliação veterinária. Em urgências, contate a clínica imediatamente.</span></div>
</div></footer>
<a class="wa-float no-print" href="{wa_link()}" target="_blank" rel="noopener noreferrer" aria-label="Conversar pelo WhatsApp">{ico("wa")}</a>
<div class="toast-wrap" id="toasts" aria-live="polite"></div>'''

def page(fname, title, desc, body, scripts=(), noindex=False, body_page=""):
    robots = '<meta name="robots" content="noindex,nofollow">' if noindex else ""
    sc = "".join(f'<script src="assets/js/{s}" defer></script>\n' for s in scripts)
    doc = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#5B2A86">
{robots}
<link rel="icon" type="image/svg+xml" href="assets/img/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;0,9..144,700;1,9..144,500;1,9..144,600&family=Manrope:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="assets/css/amora.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body data-page="{body_page or fname.replace('.html','')}">
{header(fname)}
<main id="conteudo">
{body}
</main>
{footer()}
<script src="assets/js/config.js"></script>
<script src="{SUPABASE_JS}" defer></script>
<script src="assets/js/app.js" defer></script>
{sc}</body>
</html>
'''
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f: f.write(doc)

def page_hero(title, sub, crumb):
    return f'''<section class="page-hero"><div class="container">
 <div class="crumbs"><a href="index.html">Início</a> / {e(crumb)}</div>
 <h1>{title}</h1><p>{sub}</p></div></section>'''

def cta_band(title="Pronto para cuidar de quem você ama?", text="Crie sua conta, cadastre seu pet e agende em poucos minutos."):
    return f'''<section class="section tight"><div class="container"><div class="cta-band reveal">
 <div><h2>{title}</h2><p>{text}</p></div>
 <div class="row"><a class="btn btn-light btn-lg" href="agendar.html">{ico("calendar")} Agendar agora</a><a class="btn btn-lg" style="background:rgba(255,255,255,.14)" href="{wa_link()}" target="_blank" rel="noopener noreferrer">{ico("wa")} WhatsApp</a></div>
</div></div></section>'''

def loc_card():
    hrs = "".join(f"<li><span>{e(d)}</span><span>{e(h)}</span></li>" for d,h in SITE["hours"])
    if SITE["maps_query"]:
        from urllib.parse import quote
        m = f'<iframe class="map-frame" title="Mapa da localização da Amora Pet" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={quote(SITE["maps_query"])}&output=embed"></iframe>'
    else:
        m = f'<div class="map-empty"><div>{ico("pin")}<p style="margin:10px 0 0"><b>Mapa em breve</b><br>Fale com a equipe pelo WhatsApp para receber a localização.</p></div></div>'
    return m, hrs

# ===================== PÁGINAS PÚBLICAS =====================
def build_index():
    cards = [
     ("steth","","Consultas veterinárias","Avaliação clínica e orientação para acompanhar a saúde do seu pet em cada fase da vida.","consultas.html"),
     ("drop","rose","Banho e tosa","Higiene e conforto com atenção ao bem-estar, à pelagem e ao temperamento de cada animal.","banho-e-tosa.html"),
     ("shield","green","Vacinação e prevenção","Calendário vacinal registrado na carteirinha digital, sempre ao seu alcance.","tratamentos.html"),
     ("flask","","Exames e tratamentos","Informações sobre exames e tratamentos definidos após avaliação profissional.","tratamentos.html"),
    ]
    sv = "".join(f'''<a class="card reveal" style="--d:{i*.07}s" href="{h}"><div class="ib {c}">{ico(i_)}</div><h3>{t}</h3><p>{d}</p><span class="more">Saiba mais {ico("arrow")}</span></a>''' for i,(i_,c,t,d,h) in enumerate(cards))
    diffs = [
     ("calendar","","Agendamento online","Escolha serviço, dia e horário disponível sem depender de troca de mensagens."),
     ("card","green","Carteirinha digital de vacinação","Vacinas e próximas doses registradas pela clínica, com versão para imprimir."),
     ("file","rose","Histórico de atendimentos","Consultas e procedimentos de cada animal reunidos em um só lugar."),
     ("lock","","Dados protegidos","Cada tutor acessa somente as informações dos próprios animais."),
     ("heart","green","Cães e gatos","Atendimento pensado para o jeitinho de cada espécie e de cada pet."),
     ("chat","rose","Confirmação pela equipe","Todo pedido é analisado e confirmado pela clínica, com contato direto quando precisar."),
    ]
    df = "".join(f'<div class="feature reveal" style="--d:{i*.06}s"><div class="ib {c}">{ico(ic)}</div><div><h3>{t}</h3><p>{d}</p></div></div>' for i,(ic,c,t,d) in enumerate(diffs))
    mapb, hrs = loc_card()
    body = f'''
<section class="hero"><div class="container hero-grid">
 <div>
  <span class="eyebrow reveal">{ico("paw")} Clínica veterinária · cães e gatos</span>
  <h1 class="reveal" style="--d:.08s">Cuidado que <em>conecta</em> vidas.</h1>
  <p class="lead reveal" style="--d:.16s">Consultas, vacinação, banho e tosa e o acompanhamento da saúde do seu pet — com agendamento online e carteirinha digital num só lugar.</p>
  <div class="row reveal" style="--d:.24s"><a class="btn btn-lg" href="agendar.html">{ico("calendar")} Agendar atendimento</a><a class="btn btn-ghost btn-lg" href="servicos.html">Conhecer serviços</a></div>
  <ul class="trust reveal" style="--d:.32s"><li>{ico("check")} Agendamento online</li><li>{ico("check")} Carteirinha digital</li><li>{ico("check")} Dados protegidos</li></ul>
 </div>
 <div class="hero-art reveal" style="--d:.15s">
  <div class="blob"></div>{hero_pets()}
  <img class="hero-photo" src="assets/img/hero.jpg" alt="Animais de estimação na Amora Pet" onerror="this.remove()" loading="eager">
  <div class="float-card a"><span class="ib">{ico("shield")}</span><span>Carteirinha digital<small>Vacinas sempre à mão</small></span></div>
  <div class="float-card b"><span class="ib">{ico("calendar")}</span><span>Agende online<small>Confirmação pela equipe</small></span></div>
 </div>
</div></section>

<section class="section white"><div class="container split">
 <div class="panel-art reveal">{about_art()}<img src="assets/img/clinica.jpg" alt="Ambiente da clínica Amora Pet" onerror="this.remove()" loading="lazy"></div>
 <div class="reveal" style="--d:.1s">
  <span class="eyebrow rose">A clínica</span>
  <h2 style="margin:16px 0">Tecnologia a serviço do carinho.</h2>
  <p class="lead">A Amora Pet une atendimento veterinário acolhedor a ferramentas digitais simples: você cadastra seus animais, agenda atendimentos e consulta o histórico de saúde quando quiser.</p>
  <ul class="checklist" style="margin:22px 0 28px">
   <li>{ico("check")}<span>Acolhimento para o tutor e para o pet.</span></li>
   <li>{ico("check")}<span>Registro organizado de vacinas e atendimentos.</span></li>
   <li>{ico("check")}<span>Transparência: valores e horários confirmados com a equipe.</span></li>
  </ul>
  <a class="btn btn-ghost" href="sobre.html">Conheça a Amora Pet {ico("arrow")}</a>
 </div>
</div></section>

<section class="section"><div class="container">
 <div class="section-head center reveal"><span class="eyebrow">Serviços</span><h2>Um cuidado para cada momento</h2><p>Do check-up ao banho, tudo que seu companheiro precisa — com a atenção que ele merece.</p></div>
 <div class="grid c4">{sv}</div>
 <p class="center" style="margin-top:30px"><a class="btn btn-ghost" href="servicos.html">Ver todos os serviços {ico("arrow")}</a></p>
</div></section>

<section class="section tint"><div class="container">
 <div class="section-head center reveal"><span class="eyebrow green">Diferenciais</span><h2>Por que escolher a Amora Pet</h2><p>Pensamos em cada detalhe para facilitar a rotina de quem cuida de um pet.</p></div>
 <div class="grid c3" style="gap:30px 28px">{df}</div>
</div></section>

<section class="section white"><div class="container">
 <div class="section-head center reveal"><span class="eyebrow rose">Como funciona</span><h2>Agendar é simples</h2></div>
 <div class="steps">
  <div class="step reveal"><h3>Crie sua conta</h3><p>Cadastro rápido de tutor, com e-mail e senha.</p></div>
  <div class="step reveal" style="--d:.1s"><h3>Cadastre seu pet</h3><p>Nome, espécie, raça e dados básicos para o atendimento.</p></div>
  <div class="step reveal" style="--d:.2s"><h3>Escolha o horário</h3><p>Veja os horários livres e envie o pedido. A clínica confirma.</p></div>
 </div>
</div></section>

<section class="section" id="localizacao"><div class="container split">
 <div class="reveal">
  <span class="eyebrow">Localização</span>
  <h2 style="margin:16px 0">Venha nos visitar</h2>
  <p class="lead">{e(addr_text())}</p>
  <ul class="hours" style="max-width:420px;margin:18px 0 26px">{hrs}</ul>
  <div class="row"><a class="btn" href="agendar.html">{ico("calendar")} Agendar</a><a class="btn btn-ghost" href="localizacao.html">Como chegar</a></div>
 </div>
 <div class="reveal" style="--d:.1s">{mapb}</div>
</div></section>
{cta_band()}
'''
    page("index.html", "Amora Pet | Cuidado que conecta vidas", "Amora Pet: clínica veterinária com agendamento online, carteirinha digital de vacinação e acompanhamento da saúde de cães e gatos.", body, ["public.js"], body_page="home")

def build_sobre():
    vals = [("heart","rose","Acolhimento","Tratamos cada pet como parte da família — e cada tutor com paciência e clareza."),
            ("shield","green","Cuidado responsável","Decisões clínicas são sempre de profissionais habilitados, com orientação ao tutor."),
            ("sparkle","","Transparência","Valores, horários e condições confirmados com a equipe, sem surpresas."),
            ("cpu","","Tecnologia útil","Ferramentas digitais simples para agendar, registrar e consultar a saúde do pet.")]
    v = "".join(f'<div class="card reveal" style="--d:{i*.07}s"><div class="ib {c}">{ico(ic)}</div><h3>{t}</h3><p>{d}</p></div>' for i,(ic,c,t,d) in enumerate(vals))
    body = page_hero("Sobre a Amora Pet", "Uma clínica veterinária criada para conectar tutores, animais e profissionais de forma mais próxima e organizada.", "Sobre nós") + f'''
<section class="section"><div class="container split">
 <div class="reveal"><span class="eyebrow">Nossa história</span><h2 style="margin:16px 0">Cuidado que conecta vidas.</h2>
  <p class="lead">A Amora Pet nasceu da ideia de que cuidar de um animal vai além da consulta: é acompanhar, lembrar, registrar e estar por perto. Por isso unimos atendimento veterinário acolhedor a uma plataforma que organiza vacinas, agendamentos e histórico de cada pet.</p>
  <p class="muted">O nome e o símbolo — uma pata cuja almofada é uma amora — resumem a proposta: afeto pelos animais e uma identidade própria, doce e moderna.</p></div>
 <div class="panel-art reveal" style="--d:.1s">{about_art()}<img src="assets/img/clinica.jpg" alt="Clínica Amora Pet" onerror="this.remove()" loading="lazy"></div>
</div></section>
<section class="section tint"><div class="container"><div class="section-head center reveal"><span class="eyebrow rose">Valores</span><h2>No que acreditamos</h2></div><div class="grid c4">{v}</div></div></section>
{cta_band()}'''
    page("sobre.html", "Sobre nós | Amora Pet", "Conheça a Amora Pet: clínica veterinária com cuidado acolhedor e tecnologia a serviço dos animais e de seus tutores.", body, ["public.js"])

def services_block(category=None, mode="cards"):
    cat = f' data-category="{category}"' if category else ""
    return f'<div class="grid c3" data-services data-mode="{mode}"{cat}><div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div></div>'

def build_servicos():
    body = page_hero("Nossos serviços", "Atendimento veterinário, banho e tosa, vacinação e mais. Escolha o serviço e agende pela plataforma.", "Serviços") + f'''
<section class="section"><div class="container">
 <div class="chips no-print" id="svc-filter" style="margin-bottom:26px" role="group" aria-label="Filtrar por categoria">
  <button class="chip on" type="button" data-cat="">Todos</button><button class="chip" type="button" data-cat="consulta">Consultas</button><button class="chip" type="button" data-cat="banho_tosa">Banho e tosa</button><button class="chip" type="button" data-cat="tratamento">Tratamentos</button>
 </div>
 {services_block(None, "cards")}
 <div class="grid c3" style="margin-top:44px">
  <a class="card reveal" href="consultas.html"><div class="ib">{ico("steth")}</div><h3>Consultas veterinárias</h3><p>Saiba como funciona e quando procurar.</p><span class="more">Ver página {ico("arrow")}</span></a>
  <a class="card reveal" style="--d:.08s" href="banho-e-tosa.html"><div class="ib rose">{ico("drop")}</div><h3>Banho e tosa</h3><p>Higiene e conforto para o seu pet.</p><span class="more">Ver página {ico("arrow")}</span></a>
  <a class="card reveal" style="--d:.16s" href="tratamentos.html"><div class="ib green">{ico("shield")}</div><h3>Tratamentos</h3><p>Vacinação, exames e acompanhamento.</p><span class="more">Ver página {ico("arrow")}</span></a>
 </div>
</div></section>{cta_band()}'''
    page("servicos.html", "Serviços | Amora Pet", "Consultas veterinárias, banho e tosa, vacinação, exames e tratamentos na Amora Pet. Agende online.", body, ["public.js"])

def build_consultas():
    body = page_hero("Consultas veterinárias", "Avaliação clínica e orientação profissional para prevenir, acompanhar e cuidar da saúde do seu pet.", "Consultas veterinárias") + f'''
<section class="section"><div class="container split">
 <div class="reveal"><span class="eyebrow">O atendimento</span><h2 style="margin:16px 0">Uma conversa cuidadosa sobre a saúde do seu pet</h2>
  <p class="lead">Na consulta, o veterinário avalia o animal, conversa com o tutor sobre rotina, alimentação e queixas e orienta os próximos passos.</p>
  <ul class="checklist" style="margin:20px 0 28px"><li>{ico("check")}<span>Avaliação clínica e histórico do animal.</span></li><li>{ico("check")}<span>Orientações de prevenção, alimentação e bem-estar.</span></li><li>{ico("check")}<span>Registro no histórico digital do pet.</span></li><li>{ico("check")}<span>Encaminhamento para exames ou tratamentos, quando necessário.</span></li></ul>
  <a class="btn btn-lg" href="agendar.html?servico=consulta-veterinaria">{ico("calendar")} Agendar consulta</a></div>
 <div class="stack reveal" style="--d:.1s">
  <div class="card"><div class="ib rose">{ico("heart")}</div><h3>Quando procurar a clínica?</h3><p>Mudança de apetite ou comportamento, vômitos ou diarreia persistentes, coceira, feridas, dificuldade para andar, check-up de rotina e atualização de vacinas.</p></div>
  <div class="note-box rose">{ico("clock")}<span><b>Urgência?</b> Se o seu pet precisa de atendimento imediato, fale agora com a clínica pelo WhatsApp ou procure um serviço de emergência veterinária. O agendamento online depende de confirmação.</span></div>
 </div>
</div></section>
<section class="section tint"><div class="container"><div class="section-head reveal"><span class="eyebrow green">Disponíveis</span><h2>Consultas e orientações</h2></div>{services_block("consulta","cards")}</div></section>{cta_band()}'''
    page("consultas.html", "Consultas veterinárias | Amora Pet", "Consultas veterinárias para cães e gatos na Amora Pet. Agende online e acompanhe o histórico de saúde do seu pet.", body, ["public.js"])

def build_banho():
    body = page_hero("Banho e tosa", "Higiene, conforto e cuidado com a pelagem — com paciência e respeito ao jeito de cada animal.", "Banho e tosa") + f'''
<section class="section"><div class="container split">
 <div class="reveal"><span class="eyebrow rose">Cuidado com carinho</span><h2 style="margin:16px 0">Um pet limpo, confortável e feliz</h2>
  <p class="lead">O banho e a tosa são parte da saúde: ajudam a manter a pele e a pelagem em ordem e permitem observar o animal de perto.</p>
  <ul class="checklist" style="margin:20px 0 28px"><li>{ico("check")}<span>Banho e higiene de acordo com a espécie e o tipo de pelo.</span></li><li>{ico("check")}<span>Tosa conforme a necessidade e o conforto do animal.</span></li><li>{ico("check")}<span>Valores e prazos confirmados com a equipe — podem variar com porte e pelagem.</span></li></ul>
  <a class="btn btn-lg" href="agendar.html?servico=banho-e-tosa">{ico("calendar")} Agendar banho e tosa</a></div>
 <div class="card reveal" style="--d:.1s"><div class="ib green">{ico("sparkle")}</div><h3>Antes de vir</h3><p>Avise a equipe sobre alergias, feridas, medo de barulho ou qualquer comportamento importante. Informe também se o pet está com vacinas em dia — isso ajuda a cuidar de todos os animais.</p></div>
</div></section>
<section class="section tint"><div class="container"><div class="section-head reveal"><span class="eyebrow">Disponíveis</span><h2>Opções de banho e tosa</h2></div>{services_block("banho_tosa","cards")}</div></section>{cta_band()}'''
    page("banho-e-tosa.html", "Banho e tosa | Amora Pet", "Banho e tosa para cães e gatos na Amora Pet. Agende online e confirme valores com a equipe.", body, ["public.js"])

def build_tratamentos():
    body = page_hero("Tratamentos", "Vacinação, exames e acompanhamento definidos após avaliação profissional.", "Tratamentos") + f'''
<section class="section"><div class="container">
 <div class="grid c3">
  <div class="card reveal"><div class="ib green">{ico("shield")}</div><h3>Vacinação</h3><p>Prevenção com calendário vacinal registrado na <b>carteirinha digital</b>, com data de aplicação e próxima dose.</p></div>
  <div class="card reveal" style="--d:.08s"><div class="ib">{ico("flask")}</div><h3>Exames</h3><p>Exames e encaminhamentos conforme a avaliação do veterinário responsável.</p></div>
  <div class="card reveal" style="--d:.16s"><div class="ib rose">{ico("file")}</div><h3>Acompanhamento</h3><p>Cada atendimento fica registrado no histórico do animal, para consulta pelo tutor.</p></div>
 </div>
 <div class="note-box" style="margin-top:28px">{ico("shield")}<span>Tratamentos e medicações são prescritos apenas por veterinários habilitados após avaliação do animal. Este site não oferece diagnóstico.</span></div>
</div></section>
<section class="section tint"><div class="container"><div class="section-head reveal"><span class="eyebrow green">Disponíveis</span><h2>Tratamentos e prevenção</h2></div>{services_block("tratamento","cards")}</div></section>{cta_band()}'''
    page("tratamentos.html", "Tratamentos | Amora Pet", "Vacinação, exames e acompanhamento para cães e gatos. Carteirinha digital de vacinação na Amora Pet.", body, ["public.js"])

def build_precos():
    body = page_hero("Preços", "Valores dos serviços cadastrados pela clínica. Quando um valor não estiver publicado, consulte a equipe.", "Preços") + f'''
<section class="section"><div class="container">
 <div class="table-wrap reveal"><div class="table-scroll"><table class="table stack" id="price-table"><thead><tr><th>Serviço</th><th>Categoria</th><th>Duração</th><th>Valor</th></tr></thead><tbody><tr><td colspan="4"><div class="skeleton"></div></td></tr></tbody></table></div></div>
 <div class="note-box" style="margin-top:22px">{ico("tag")}<span>Os valores podem variar conforme porte, pelagem, idade e necessidades do animal. Confirme com a equipe antes do atendimento.</span></div>
</div></section>{cta_band()}'''
    page("precos.html", "Preços | Amora Pet", "Tabela de preços dos serviços da Amora Pet: consultas, banho e tosa, vacinação e tratamentos.", body, ["public.js"])

def build_contato():
    mapb, hrs = loc_card()
    body = page_hero("Contato", "Tire dúvidas, peça orientações ou confirme detalhes do atendimento com a nossa equipe.", "Contato") + f'''
<section class="section"><div class="container split" style="align-items:start">
 <div class="stack reveal">
  <div class="card"><div class="ib green">{ico("wa")}</div><h3>WhatsApp</h3><p>{e(SITE["whatsapp_label"])}</p><a class="more" href="{wa_link()}" target="_blank" rel="noopener noreferrer">Abrir conversa {ico("arrow")}</a></div>
  <div class="card"><div class="ib rose">{ico("pin")}</div><h3>Endereço</h3><p>{e(addr_text())}</p></div>
  <div class="card"><div class="ib">{ico("clock")}</div><h3>Horários</h3><ul class="hours" style="margin-top:8px">{hrs}</ul></div>
 </div>
 <form class="form-card reveal" style="--d:.1s" id="contact-form" novalidate>
  <h2 style="font-size:1.7rem;margin-bottom:6px">Envie uma mensagem</h2><p class="muted">Ao enviar, o WhatsApp será aberto com a sua mensagem pronta para você revisar e enviar.</p>
  <div class="form-grid" style="margin-top:18px">
   <div class="field"><label for="c-name">Seu nome</label><input id="c-name" name="name" maxlength="80" autocomplete="name" required><div class="err">Informe seu nome.</div></div>
   <div class="field"><label for="c-msg">Mensagem</label><textarea id="c-msg" name="msg" maxlength="600" required placeholder="Como podemos ajudar?"></textarea><div class="err">Escreva sua mensagem.</div></div>
  </div>
  <button class="btn btn-lg btn-block" style="margin-top:20px" type="submit">{ico("wa")} Continuar no WhatsApp</button>
 </form>
</div></section>'''
    page("contato.html", "Contato | Amora Pet", "Fale com a Amora Pet pelo WhatsApp e tire dúvidas sobre consultas, banho e tosa e vacinação.", body, ["public.js"])

def build_localizacao():
    mapb, hrs = loc_card()
    body = page_hero("Localização", "Saiba onde estamos e em quais horários atendemos.", "Localização") + f'''
<section class="section"><div class="container split" style="align-items:start">
 <div class="reveal">{mapb}</div>
 <div class="stack reveal" style="--d:.1s">
  <div class="card"><div class="ib rose">{ico("pin")}</div><h3>Onde estamos</h3><p>{e(addr_text())}</p></div>
  <div class="card"><div class="ib">{ico("clock")}</div><h3>Horário de atendimento</h3><ul class="hours" style="margin-top:8px">{hrs}</ul><p class="muted" style="margin-top:12px;font-size:.85rem">Horários sujeitos a alteração em feriados. Confirme pelo WhatsApp.</p></div>
  <div class="row"><a class="btn" href="agendar.html">{ico("calendar")} Agendar</a><a class="btn btn-green" href="{wa_link('Olá! Gostaria de saber como chegar à Amora Pet.')}" target="_blank" rel="noopener noreferrer">{ico("wa")} Pedir orientação</a></div>
 </div>
</div></section>'''
    page("localizacao.html", "Localização | Amora Pet", "Endereço, horários e como chegar à clínica Amora Pet.", body, ["public.js"])

# ===================== ÁREA DO CLIENTE =====================
def field(id_, label, type_="text", extra="", err="", hint=""):
    h = f'<div class="hint">{hint}</div>' if hint else ""
    return f'<div class="field"><label for="{id_}">{label}</label><input id="{id_}" name="{id_}" type="{type_}" {extra}>{h}<div class="err">{err}</div></div>'

def pw_field(id_, label, auto, err="Informe a senha.", hint=""):
    h = f'<div class="hint">{hint}</div>' if hint else ""
    return f'<div class="field"><label for="{id_}">{label}</label><div class="pw"><input id="{id_}" name="{id_}" type="password" autocomplete="{auto}" required minlength="6"><button type="button" data-toggle-pw="{id_}" aria-label="Mostrar ou ocultar senha">Mostrar</button></div>{h}<div class="err">{err}</div></div>'

def build_cadastro():
    body = f'''<section class="auth-wrap"><div class="container"><div class="auth-card form-card reveal">
 <span class="eyebrow">{ico("paw")} Área do tutor</span><h1>Criar conta</h1><p class="sub">Cadastre-se para agendar atendimentos e acompanhar a saúde dos seus animais.</p>
 <form id="signup-form" novalidate><div class="form-grid">
  {field("full_name","Nome completo","text",'autocomplete="name" maxlength="100" required',"Informe seu nome completo.")}
  {field("phone","Telefone / WhatsApp","tel",'autocomplete="tel" inputmode="tel" maxlength="20" placeholder="(98) 99999-9999" required',"Informe um telefone válido com DDD.")}
  {field("email","E-mail","email",'autocomplete="email" maxlength="120" required',"Informe um e-mail válido.")}
  {pw_field("password","Senha","new-password","A senha precisa ter ao menos 8 caracteres.","Mínimo de 8 caracteres.")}
  {pw_field("password2","Confirmar senha","new-password","As senhas não conferem.")}
  <label class="check"><input type="checkbox" id="terms" required><span>Concordo em informar meus dados e os dos meus animais para uso no atendimento e no agendamento, conforme a LGPD.</span></label>
 </div>
 <button class="btn btn-lg btn-block" style="margin-top:22px" type="submit">Criar minha conta</button>
 <div class="alert" id="form-msg" role="status" hidden></div></form>
 <div class="auth-links"><span>Já tem conta? <a href="login.html">Entrar</a></span></div>
</div></div></section>'''
    page("cadastro.html", "Criar conta | Amora Pet", "Crie sua conta de tutor na Amora Pet.", body, ["auth.js"], noindex=True)

def build_login():
    body = f'''<section class="auth-wrap"><div class="container"><div class="auth-card form-card reveal">
 <span class="eyebrow">{ico("user")} Área do tutor</span><h1>Entrar</h1><p class="sub">Acesse sua conta para ver seus animais e agendamentos.</p>
 <form id="login-form" novalidate><div class="form-grid">
  {field("email","E-mail","email",'autocomplete="email" required',"Informe um e-mail válido.")}
  {pw_field("password","Senha","current-password")}
 </div>
 <button class="btn btn-lg btn-block" style="margin-top:22px" type="submit">Entrar</button>
 <div class="alert" id="form-msg" role="status" hidden></div></form>
 <div class="auth-links"><a href="recuperar-senha.html">Esqueci minha senha</a><a href="cadastro.html">Criar conta</a></div>
</div></div></section>'''
    page("login.html", "Entrar | Amora Pet", "Entre na sua conta Amora Pet.", body, ["auth.js"], noindex=True)

def build_recuperar():
    body = f'''<section class="auth-wrap"><div class="container"><div class="auth-card form-card reveal">
 <span class="eyebrow">{ico("lock")} Segurança</span><h1>Recuperar senha</h1><p class="sub">Informe seu e-mail e enviaremos um link para criar uma nova senha.</p>
 <form id="recover-form" novalidate><div class="form-grid">{field("email","E-mail cadastrado","email",'autocomplete="email" required',"Informe um e-mail válido.")}</div>
 <button class="btn btn-lg btn-block" style="margin-top:22px" type="submit">Enviar link</button>
 <div class="alert" id="form-msg" role="status" hidden></div></form>
 <div class="auth-links"><a href="login.html">Voltar ao login</a></div>
</div></div></section>'''
    page("recuperar-senha.html", "Recuperar senha | Amora Pet", "Recupere o acesso à sua conta Amora Pet.", body, ["auth.js"], noindex=True)

def build_redefinir():
    body = f'''<section class="auth-wrap"><div class="container"><div class="auth-card form-card reveal">
 <span class="eyebrow">{ico("lock")} Segurança</span><h1>Nova senha</h1><p class="sub" id="reset-sub">Validando o link de recuperação…</p>
 <form id="reset-form" novalidate hidden><div class="form-grid">
  {pw_field("password","Nova senha","new-password","A senha precisa ter ao menos 8 caracteres.","Mínimo de 8 caracteres.")}
  {pw_field("password2","Confirmar nova senha","new-password","As senhas não conferem.")}
 </div><button class="btn btn-lg btn-block" style="margin-top:22px" type="submit">Salvar nova senha</button></form>
 <div class="alert" id="form-msg" role="status" hidden></div>
 <div class="auth-links"><a href="login.html">Voltar ao login</a><a href="recuperar-senha.html">Pedir novo link</a></div>
</div></div></section>'''
    page("redefinir-senha.html", "Nova senha | Amora Pet", "Defina uma nova senha para a sua conta Amora Pet.", body, ["auth.js"], noindex=True)

def build_conta():
    body = f'''<section class="app-head"><div class="container">
 <span class="eyebrow">{ico("paw")} Área do tutor</span>
 <h1 style="margin-top:14px" id="hello">Minha conta</h1>
 <div class="tabs no-print" role="tablist" id="tabs">
  <button class="on" data-tab="pets" role="tab">Meus animais</button>
  <button data-tab="appts" role="tab">Agendamentos <span class="count" id="cnt-appts" hidden></span></button>
  <button data-tab="history" role="tab">Histórico</button>
  <button data-tab="profile" role="tab">Meu perfil</button>
 </div></div></section>
<section class="section tight" style="padding-top:0"><div class="container" id="view"><div class="grid c3"><div class="skeleton"></div><div class="skeleton"></div></div></div></section>'''
    page("conta.html", "Minha conta | Amora Pet", "Área do tutor Amora Pet.", body, ["client.js"], noindex=True)

def build_animal():
    body = f'''<section class="app-head"><div class="container"><div class="crumbs no-print"><a href="conta.html">Minha conta</a> / Animal</div></div></section>
<section class="section tight" style="padding-top:14px"><div class="container" id="view"><div class="skeleton"></div></div></section>'''
    page("animal.html", "Perfil do animal | Amora Pet", "Perfil e carteirinha digital do animal.", body, ["client.js"], noindex=True)

def build_agendar():
    body = page_hero("Agendar atendimento", "Escolha o serviço, o dia e um horário disponível. A clínica confirma o seu pedido.", "Agendar") + f'''
<section class="section tight"><div class="container" style="max-width:820px" id="view"><div class="skeleton"></div></div></section>'''
    page("agendar.html", "Agendar | Amora Pet", "Agende consultas, banho e tosa e vacinação na Amora Pet.", body, ["client.js"], noindex=True)

def build_admin():
    tabs = [("dash","Dashboard"),("appts","Agendamentos"),("clients","Clientes"),("pets","Animais"),("schedule","Horários"),("services","Serviços"),("prices","Preços")]
    t = "".join(f'<button data-tab="{k}"{" class=\"on\"" if k=="dash" else ""}>{v}</button>' for k,v in tabs)
    body = f'''<section class="app-head"><div class="container">
 <span class="eyebrow rose">{ico("grid")} Administração</span><h1 style="margin-top:14px">Painel Amora Pet</h1>
 <div class="tabs no-print" id="tabs" role="tablist">{t}</div></div></section>
<section class="section tight" style="padding-top:0"><div class="container" id="view"><div class="skeleton"></div></div></section>'''
    page("admin.html", "Painel administrativo | Amora Pet", "Painel administrativo Amora Pet.", body, ["admin.js"], noindex=True)

def build_404():
    body = f'''<section class="auth-wrap"><div class="container center"><div style="margin:0 auto 18px;width:88px">{logo_mark(88,"nf")}</div><h1 style="font-size:3rem">Página não encontrada</h1><p class="lead" style="margin:14px auto 26px">Esse endereço não existe — mas seu pet continua esperando por você.</p><a class="btn btn-lg" href="index.html">Voltar ao início</a></div></section>'''
    page("404.html", "Página não encontrada | Amora Pet", "Página não encontrada.", body, [], noindex=True, body_page="404")

def write_assets():
    os.makedirs(os.path.join(ROOT, "assets/js"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "assets/img"), exist_ok=True)
    cfg = {"SUPABASE_URL": SUPABASE_URL, "SUPABASE_KEY": SUPABASE_KEY, "WHATSAPP": SITE["whatsapp"],
           "WHATSAPP_LABEL": SITE["whatsapp_label"], "BRAND": SITE["name"]}
    with open(os.path.join(ROOT, "assets/js/config.js"), "w", encoding="utf-8") as f:
        f.write("/* Gerado por tools/build.py. A chave abaixo é a chave PÚBLICA (publishable/anon). Nunca use service_role aqui. */\nwindow.AMORA_CONFIG = " + json.dumps(cfg, indent=2, ensure_ascii=False) + ";\n")
    svg = logo_mark(64, "fv").replace('role="img" aria-label="Logotipo Amora Pet"', 'xmlns="http://www.w3.org/2000/svg"')
    with open(os.path.join(ROOT, "assets/img/favicon.svg"), "w", encoding="utf-8") as f: f.write(svg)
    full = logo_mark(512, "lg").replace('role="img" aria-label="Logotipo Amora Pet"', 'xmlns="http://www.w3.org/2000/svg"')
    with open(os.path.join(ROOT, "assets/img/logo-amora-pet.svg"), "w", encoding="utf-8") as f: f.write(full)
    open(os.path.join(ROOT, ".nojekyll"), "w").close()

if __name__ == "__main__":
    write_assets()
    for fn in (build_index, build_sobre, build_servicos, build_consultas, build_banho, build_tratamentos, build_precos,
               build_contato, build_localizacao, build_cadastro, build_login, build_recuperar, build_redefinir,
               build_conta, build_animal, build_agendar, build_admin, build_404):
        fn()
    print("OK — páginas geradas em", ROOT)
