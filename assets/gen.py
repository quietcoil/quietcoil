#!/usr/bin/env python3
"""Genera los SVG del perfil (banner, tarjetas, stack, pie) con la estética de mi-shell:
negro, matriz de puntos, esquinas rectas y un solo acento. Uso: python3 gen.py"""
from pathlib import Path
from html import escape

OUT = Path(__file__).parent
ACCENT = "#d71921"      # rojo EVA
OK = "#7fb03a"          # verde EVA
BG = "#0a0a0a"
SURF = "#0e0e0e"
BORDER = "#2a2a2a"
TEXT = "#f0f0f0"
DIM = "#808080"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

# ── fuente de matriz de puntos 5×7 ─────────────────────────────
FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01111", "10000", "10000", "10011", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "W": ["10001", "10001", "10001", "10101", "10101", "10101", "01010"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    " ": ["00000"] * 7,
}

def dots(text, x, y, pitch, r, color, animate=False, delay0=0.0, step=0.018):
    """Texto en puntos. Con animate, cada columna aparece después de la anterior ("impresión")."""
    out, col = [], 0
    for ch in text:
        g = FONT[ch]
        for cx in range(5):
            for cy in range(7):
                if g[cy][cx] == "1":
                    px, py = x + (col + cx) * pitch, y + cy * pitch
                    if animate:
                        d = delay0 + (col + cx) * step * 3 + cy * step
                        out.append(f'<circle class="p" style="animation-delay:{d:.3f}s" cx="{px:.1f}" cy="{py:.1f}" r="{r}" fill="{color}"/>')
                    else:
                        out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r}" fill="{color}"/>')
        col += 6
    return "\n".join(out), col * pitch - pitch

def grid(w, h, step=24, color="#161616", r=1.3):
    return "\n".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'
                     for x in range(step // 2, w, step) for y in range(step // 2, h, step))

def t(x, y, s, size=14, color=TEXT, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')

def svg(w, h, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
            f'<style>{style}</style>\n{body}\n</svg>\n')

# ── banner ─────────────────────────────────────────────────────
def banner():
    W, H = 1200, 340
    style = (".p{opacity:0;animation:on .01s linear forwards}"
             "@keyframes on{to{opacity:1}}"
             ".blink{animation:bl 1.1s steps(1) infinite}@keyframes bl{50%{opacity:0}}"
             ".fade{opacity:0;animation:fd .6s ease forwards}@keyframes fd{to{opacity:1}}"
             ".scan{animation:sc 2.2s ease-out forwards}@keyframes sc{from{transform:translateX(0)}to{transform:translateX(1200px)}}")
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', grid(W, H)]
    b.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="none" stroke="{BORDER}"/>')
    # HUD superior
    b.append(t(32, 40, "[ 01 ]", 13, DIM))
    b.append(t(100, 40, "// PROFILE", 13, DIM))
    b.append(t(W - 32, 40, "SPAIN · FULL-STACK · LINUX", 13, DIM, anchor="end"))
    b.append(f'<line x1="32" y1="56" x2="{W-32}" y2="56" stroke="{BORDER}"/>')
    # nombre en puntos, impreso columna a columna
    pitch, r = 15, 5.2
    word = "QUIETCOIL"
    width = (len(word) * 6 - 1) * pitch
    x0, y0 = 32 + 8, 104
    d, _ = dots(word, x0, y0, pitch, r, TEXT, animate=True, delay0=0.2)
    b.append(d)
    # punto de acento (cursor) al final
    cx = x0 + width + pitch * 1.6
    b.append(f'<rect class="blink" x="{cx:.1f}" y="{y0 + 6*pitch - 4:.1f}" width="{pitch*1.4:.1f}" height="{r*2:.1f}" fill="{ACCENT}"/>')
    # subtítulo
    b.append(f'<g class="fade" style="animation-delay:1.9s">'
             + t(40, 250, ">_ full-stack developer", 22, TEXT, 500)
             + t(40, 284, "building my own linux desktop, one QML file at a time", 16, DIM)
             + "</g>")
    # bloque de estado a la derecha
    sx = W - 300
    b.append(f'<g class="fade" style="animation-delay:2.3s">'
             f'<rect x="{sx}" y="96" width="268" height="168" fill="{SURF}" stroke="{BORDER}"/>'
             + t(sx + 18, 124, "// STATUS", 12, DIM)
             + f'<circle class="blink" cx="{sx+24}" cy="150" r="5" fill="{OK}"/>'
             + t(sx + 40, 155, "BUILDING mi-shell", 14, TEXT)
             + t(sx + 18, 184, "WORK", 13, DIM) + t(sx + 86, 184, "@ REPLYNEXT", 13, TEXT)
             + t(sx + 18, 206, "STACK", 13, DIM) + t(sx + 86, 206, "REACT · TS · NESTJS", 13, "#c8c8c8")
             + t(sx + 18, 228, "OS", 13, DIM) + t(sx + 86, 228, "CACHYOS + HYPRLAND", 13, "#c8c8c8")
             + t(sx + 18, 250, "THEME", 13, DIM) + t(sx + 86, 250, "EVA-01 × NOTHING", 13, "#c8c8c8")
             + "</g>")
    # línea inferior segmentada con acento
    segs = []
    x = 32
    for i, wseg in enumerate([220, 60, 420, 30, 300]):
        segs.append(f'<rect x="{x}" y="{H-34}" width="{wseg}" height="3" fill="{ACCENT if i == 1 else BORDER}"/>')
        x += wseg + 12
    b += segs
    # barra de escaneo que barre una vez
    b.append(f'<rect class="scan" x="-60" y="57" width="60" height="{H-92}" fill="url(#sg)"/>')
    b.insert(0, '<defs><linearGradient id="sg" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
                '<stop offset="1" stop-color="#fff" stop-opacity=".06"/></linearGradient></defs>')
    return svg(W, H, "\n".join(b), style)

# ── tarjetas de proyecto ───────────────────────────────────────
def card(num, title, lines, tags, lang, lang_color, W=580, H=226):
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', grid(W, H, 20, "#141414", 1.1),
         f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="none" stroke="{BORDER}"/>',
         f'<rect x="0" y="0" width="4" height="{H}" fill="{ACCENT}"/>']
    b.append(t(24, 34, f"[ {num:02d} ]", 12, DIM))
    b.append(t(W - 24, 34, "↗", 14, DIM, anchor="end"))
    d, _ = dots(title.upper(), 24, 56, 6, 2.1, TEXT)
    b.append(d)
    y = 120
    for ln in lines:
        b.append(t(24, y, ln, 14, "#c8c8c8"))
        y += 22
    # etiquetas
    x = 24
    for tag in tags:
        w = 16 + len(tag) * 8.4
        b.append(f'<rect x="{x}" y="{H-38}" width="{w:.0f}" height="22" fill="{SURF}" stroke="{BORDER}"/>')
        b.append(t(x + 8, H - 22, tag, 12, DIM))
        x += w + 8
    b.append(f'<circle cx="{W-24-len(lang)*8.4-14:.0f}" cy="{H-27}" r="5" fill="{lang_color}"/>')
    b.append(t(W - 24, H - 22, lang, 12, DIM, anchor="end"))
    return svg(W, H, "\n".join(b))

# ── stack ──────────────────────────────────────────────────────
def stack():
    groups = [
        ("FRONTEND", ["React", "TypeScript", "Vue", "Angular", "Tailwind", "Astro"]),
        ("BACKEND", ["NestJS", "Node.js", "Express", "C# / .NET", "MongoDB", "MySQL"]),
        ("TOOLS", ["Docker", "Git", "Jira", "Claude Code", "Python", "Linux", "QML"]),
    ]
    W, H = 1200, 196
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', grid(W, H, 24, "#141414", 1.1),
         f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="none" stroke="{BORDER}"/>']
    y = 30
    for gi, (name, items) in enumerate(groups):
        y = 26 + gi * 56
        b.append(t(28, y + 23, f"// {name}", 12, DIM))
        x = 220
        for i, it in enumerate(items):
            w = 24 + len(it) * 8.6
            first = i == 0
            b.append(f'<rect x="{x}" y="{y+4}" width="{w:.0f}" height="30" fill="{SURF}" stroke="{ACCENT if first else BORDER}"/>')
            b.append(t(x + 12, y + 24, it, 13, TEXT if first else "#c8c8c8"))
            x += w + 10
    return svg(W, H, "\n".join(b))


# ── experiencia ────────────────────────────────────────────────
def experience():
    jobs = [
        ("NOV 2025 — NOW", "REPLYNEXT", "Full-stack developer", True,
         ["End-to-end product features with React, TypeScript, NestJS and Docker, from technical design to review.",
          "Shipped a map-based local SEO tool; worked on competitor analysis, employee ranking and PDF reports."]),
        ("MAY — NOV 2025", "GRUPO OPER", "Full-stack developer", False,
         ["Internal tools with C#/.NET and Angular that automate reports and daily workflows across departments."]),
        ("DEC 2023 — DEC 2024", "REBOOT ACADEMY", "Full-stack developer · bootcamp instructor", False,
         ["Vue 3, React, Node.js, MongoDB and MySQL on Edukami.ai, WISE-C, Reboot Talent and Lab Tracker.",
          "Went from teaching assistant to lead instructor in intensive full-stack bootcamps."]),
    ]
    W = 1200
    rows = sum(48 + 22 * len(j[4]) for j in jobs)
    H = rows + 40
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>', grid(W, H, 24, "#141414", 1.1),
         f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="none" stroke="{BORDER}"/>']
    y = 28
    lx = 236
    b.append(f'<line x1="{lx}" y1="{y+10}" x2="{lx}" y2="{H-30}" stroke="{BORDER}" stroke-width="2"/>')
    for when, company, role, now, lines in jobs:
        b.append(t(28, y + 20, when, 12, DIM))
        b.append(f'<rect x="{lx-6}" y="{y+9}" width="12" height="12" fill="{ACCENT if now else SURF}" stroke="{ACCENT if now else BORDER}"/>')
        b.append(t(lx + 28, y + 20, company, 15, TEXT, 700))
        b.append(t(lx + 28 + len(company) * 9.6 + 14, y + 20, role, 13, DIM))
        yy = y + 46
        for ln in lines:
            b.append(t(lx + 28, yy, ln, 13, "#c8c8c8"))
            yy += 22
        y = yy + 4
    return svg(W, H, "\n".join(b))

# ── pie ────────────────────────────────────────────────────────
def footer():
    W, H = 1200, 64
    b = [f'<rect width="{W}" height="{H}" fill="{BG}"/>',
         f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="none" stroke="{BORDER}"/>']
    d, w = dots("QUIETCOIL", 28, 22, 3.2, 1.2, DIM)
    b.append(d)
    b.append(t(W // 2, 38, "thanks for stopping by", 13, DIM, anchor="middle"))
    b.append(f'<rect x="{W-48}" y="26" width="16" height="10" fill="{ACCENT}"/>')
    return svg(W, H, "\n".join(b))

(OUT / "banner.svg").write_text(banner())
(OUT / "stack.svg").write_text(stack())
(OUT / "footer.svg").write_text(footer())
(OUT / "experience.svg").write_text(experience())
(OUT / "card-dotfiles.svg").write_text(card(1, "dotfiles",
    ["mi-shell: my own desktop shell for Hyprland, in QML.",
     "Launcher, AI chat, lock + login, ASCII wallpapers."],
    ["qml", "quickshell", "hyprland"], "QML", "#44a51c"))
(OUT / "card-mansheai.svg").write_text(card(2, "mansheai",
    ["GitHub Action that reviews your commits with AI",
     "and leaves the feedback as a commit comment."],
    ["github-actions", "ai", "codestral"], "JavaScript", "#f1e05a"))
(OUT / "card-booktify.svg").write_text(card(3, "booktify",
    ["Book catalog with a personal reading log (WIP).",
     "Vue 3 + Express / MongoDB API, JWT auth, admin roles."],
    ["vue", "express", "mongodb"], "JavaScript", "#f1e05a"))
(OUT / "card-tower-defense.svg").write_text(card(4, "tower defense",
    ["Tower defense for the browser in vanilla JS.",
     "Team project: 3 turret types, money and score,", "enemies marching along a path on a 20×20 grid."],
    ["game", "vanilla-js"], "JavaScript", "#f1e05a"))
print("ok")
