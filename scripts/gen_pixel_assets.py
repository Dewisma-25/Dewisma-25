# Generator banner SVG pixel-art untuk README profile DEWISMA-25
# Font 5x7 digambar sebagai kotak-kotak (rect) -> kesan pixelated
import random, os

# Aset keluaran -> folder assets/ (ikut ter-push ke repo)
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets')
os.makedirs(OUT, exist_ok=True)

# ---------- Font 5x7 (baris atas -> bawah, '1' = kotak hidup) ----------
GLYPH = {
 'A':["01110","10001","10001","11111","10001","10001","10001"],
 'B':["11110","10001","10001","11110","10001","10001","11110"],
 'C':["01110","10001","10000","10000","10000","10001","01110"],
 'D':["11110","10001","10001","10001","10001","10001","11110"],
 'E':["11111","10000","10000","11110","10000","10000","11111"],
 'F':["11111","10000","10000","11110","10000","10000","10000"],
 'G':["01110","10001","10000","10111","10001","10001","01111"],
 'H':["10001","10001","10001","11111","10001","10001","10001"],
 'I':["11111","00100","00100","00100","00100","00100","11111"],
 'J':["00111","00010","00010","00010","00010","10010","01100"],
 'K':["10001","10010","10100","11000","10100","10010","10001"],
 'L':["10000","10000","10000","10000","10000","10000","11111"],
 'M':["10001","11011","10101","10101","10001","10001","10001"],
 'N':["10001","11001","10101","10011","10001","10001","10001"],
 'O':["01110","10001","10001","10001","10001","10001","01110"],
 'P':["11110","10001","10001","11110","10000","10000","10000"],
 'Q':["01110","10001","10001","10001","10101","10010","01101"],
 'R':["11110","10001","10001","11110","10100","10010","10001"],
 'S':["01111","10000","10000","01110","00001","00001","11110"],
 'T':["11111","00100","00100","00100","00100","00100","00100"],
 'U':["10001","10001","10001","10001","10001","10001","01110"],
 'V':["10001","10001","10001","10001","10001","01010","00100"],
 'W':["10001","10001","10001","10101","10101","11011","10001"],
 'X':["10001","10001","01010","00100","01010","10001","10001"],
 'Y':["10001","10001","01010","00100","00100","00100","00100"],
 'Z':["11111","00001","00010","00100","01000","10000","11111"],
 '0':["01110","10001","10011","10101","11001","10001","01110"],
 '1':["00100","01100","00100","00100","00100","00100","01110"],
 '2':["01110","10001","00001","00110","01000","10000","11111"],
 '3':["11111","00010","00100","00010","00001","10001","01110"],
 '4':["00010","00110","01010","10010","11111","00010","00010"],
 '5':["11111","10000","11110","00001","00001","10001","01110"],
 '6':["00110","01000","10000","11110","10001","10001","01110"],
 '7':["11111","00001","00010","00100","01000","01000","01000"],
 '8':["01110","10001","10001","01110","10001","10001","01110"],
 '9':["01110","10001","10001","01111","00001","00010","01100"],
 '-':["00000","00000","00000","11111","00000","00000","00000"],
 '>':["10000","01000","01100","01110","01100","01000","10000"],
 '.':["00000","00000","00000","00000","00000","00000","00100"],
 '(':["00100","01000","10000","10000","10000","01000","00100"],
 ')':["00100","00010","00001","00001","00001","00010","00100"],
 '%':["11001","11010","00010","00100","01000","01011","10011"],
 ' ':["00000","00000","00000","00000","00000","00000","00000"],
}

# Palet colorful (gaya pixel retro)
BG      = "#1A1C2C"
PINK    = "#FF004D"
ORANGE  = "#FFA300"
YELLOW  = "#FFEC27"
GREEN   = "#00E436"
BLUE    = "#29ADFF"
CYAN    = "#73EFF7"
VIOLET  = "#5D275D"
WHITE   = "#F4F4F4"
RAINBOW = [PINK, ORANGE, YELLOW, GREEN, CYAN, BLUE]

def text_rects(text, x, y, scale, colors=None, gap=1):
    """Gambar teks jadi rect. colors: warna per-huruf (default putih)."""
    out = []
    cx = x
    for i, ch in enumerate(text.upper()):
        g = GLYPH.get(ch, GLYPH[' '])
        c = colors[i % len(colors)] if colors else WHITE
        for ry, row in enumerate(g):
            for rx, bit in enumerate(row):
                if bit == '1':
                    out.append(f'<rect x="{cx+rx*scale}" y="{y+ry*scale}" width="{scale}" height="{scale}" fill="{c}"/>')
        cx += (5 + gap) * scale
    return out, cx - gap * scale  # lebar akhir

def text_width(text, scale, gap=1):
    return (len(text) * (5 + gap) - gap) * scale

def pixel_border(w, h, block, colors):
    """Border kotak-kotak pelangi keliling."""
    out = []
    nx, ny = w // block, h // block
    idx = 0
    for i in range(nx):
        for (bx, by) in [(i*block, 0), (i*block, h-block)]:
            out.append(f'<rect x="{bx}" y="{by}" width="{block}" height="{block}" fill="{colors[idx%len(colors)]}"/>')
            idx += 1
    for j in range(1, ny-1):
        for (bx, by) in [(0, j*block), (w-block, j*block)]:
            out.append(f'<rect x="{bx}" y="{by}" width="{block}" height="{block}" fill="{colors[idx%len(colors)]}"/>')
            idx += 1
    return out

def stars(w, h, n, seed, block=6, twinkle=True):
    """Bintang pixel acak (deterministik).
    twinkle=True -> tiap bintang berkedip (SMIL animate opacity, durasi/delay acak)
    supaya banner kelap-kelip saat dirender GitHub (SMIL jalan di konteks <img>)."""
    random.seed(seed)
    out = []
    palette = [CYAN, YELLOW, WHITE, PINK, GREEN]
    for _ in range(n):
        x = random.randrange(block, w - block * 2) // block * block
        y = random.randrange(block, h - block * 2) // block * block
        c = random.choice(palette)
        if twinkle:
            dur = round(random.uniform(1.6, 3.6), 2)
            delay = round(random.uniform(0, 3), 2)
            out.append(
                f'<rect x="{x}" y="{y}" width="{block}" height="{block}" fill="{c}" opacity="0.85">'
                f'<animate attributeName="opacity" values="0.12;0.95;0.12" dur="{dur}s" '
                f'begin="{delay}s" repeatCount="indefinite"/></rect>'
            )
        else:
            out.append(f'<rect x="{x}" y="{y}" width="{block}" height="{block}" fill="{c}" opacity="0.85"/>')
    return out

def git_graph(y, w, block=14):
    """Motif graf commit: garis + kotak warna-warni (aksen bawah banner)."""
    out = []
    cols = [PINK, ORANGE, YELLOW, GREEN, CYAN, BLUE, VIOLET]
    x = 60
    i = 0
    while x < w - 60:
        c = cols[i % len(cols)]
        out.append(f'<rect x="{x}" y="{y}" width="{block}" height="{block}" fill="{c}"/>')
        # penghubung
        out.append(f'<rect x="{x+block}" y="{y+block//2-2}" width="{block}" height="4" fill="{c}" opacity="0.6"/>')
        # kadang naik
        if i % 3 == 2:
            out.append(f'<rect x="{x+block//2-2}" y="{y-block}" width="4" height="{block}" fill="{c}" opacity="0.6"/>')
            out.append(f'<rect x="{x+block//2-4}" y="{y-block-4}" width="{block//2+8}" height="{block//2+8}" fill="{c}"/>')
        x += block * 2
        i += 1
    return out

# ==================== BANNER HEADER ====================
W, H = 1200, 320
s = []
s.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" shape-rendering="crispEdges">')
s.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
s += stars(W, H, 70, seed=25)
# judul DEWISMA-25, warna pelangi per huruf
title = "DEWISMA-25"
tscale = 11
tw = text_width(title, tscale)
tx = (W - tw) // 2
tr, _ = text_rects(title, tx, 70, tscale, colors=RAINBOW)
s += tr
# subtitle
sub = "NEW DAYS NEW COMMITS"
sscale = 5
sw = text_width(sub, sscale)
sr, _ = text_rects(sub, (W - sw) // 2, 195, sscale, colors=[WHITE, CYAN, YELLOW])
s += sr
# aksen graf commit di bawah
s += git_graph(282, W)
# border pelangi
s += pixel_border(W, H, 20, RAINBOW)
s.append('</svg>')
open(os.path.join(OUT, 'banner-header.svg'), 'w', encoding='utf-8').write('\n'.join(s))

# ==================== DIVIDER ====================
DW, DH = 960, 24
d = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{DW}" height="{DH}" viewBox="0 0 {DW} {DH}" shape-rendering="crispEdges">']
block, gapx = 24, 24
x, i = 0, 0
while x + block <= DW:
    d.append(f'<rect x="{x}" y="0" width="{block}" height="{block}" fill="{RAINBOW[i%len(RAINBOW)]}"/>')
    x += block + gapx
    i += 1
d.append('</svg>')
open(os.path.join(OUT, 'divider.svg'), 'w', encoding='utf-8').write('\n'.join(d))

# ==================== BANNER FOOTER ====================
FW, FH = 1200, 120
f = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{FW}" height="{FH}" viewBox="0 0 {FW} {FH}" shape-rendering="crispEdges">']
f.append(f'<rect width="{FW}" height="{FH}" fill="{BG}"/>')
f += stars(FW, FH, 25, seed=7, block=6)
ftext = "NEW DAYS NEW COMMITS"
fscale = 5
fw = text_width(ftext, fscale)
fr, _ = text_rects(ftext, (FW - fw) // 2, 42, fscale, colors=RAINBOW)
f += fr
f += pixel_border(FW, FH, 20, RAINBOW)
f.append('</svg>')
open(os.path.join(OUT, 'banner-footer.svg'), 'w', encoding='utf-8').write('\n'.join(f))

# ==================== KARTU STATS ====================
# Angka diambil dari GitHub API (publik). Cara refresh:
#   curl -s https://api.github.com/users/Dewisma-25
#   curl -s "https://api.github.com/users/Dewisma-25/repos?per_page=100"
REPOS, FOLLOWERS, STARS, SINCE = 4, 0, 0, "MAR 2026"
TOP_LANGS = [("BLADE", 2, ORANGE), ("PHP", 1, BLUE)]  # (label, jumlah repo, warna)
OTHER_REPOS = 2  # repo tanpa bahasa utama

SW, SH = 970, 170
st = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{SW}" height="{SH}" viewBox="0 0 {SW} {SH}" shape-rendering="crispEdges">']
st.append(f'<rect width="{SW}" height="{SH}" fill="{BG}"/>')
st += stars(SW, SH, 30, seed=11, block=6)

def label(txt, x, y, color=WHITE, scale=2):
    r, _ = text_rects(txt, x, y, scale, colors=[color])
    return r

def label_w(txt, scale=2):
    return text_width(txt, scale)

# --- panel kiri: PROFILE ---
st += label("PROFILE", 40, 26, YELLOW, 3)
x = 40
for lab, num, col in [("REPOS", str(REPOS), GREEN), ("FOLLOWERS", str(FOLLOWERS), CYAN), ("STARS", str(STARS), PINK)]:
    st += label(lab, x, 72, "#94B0C2", 2)
    nr, _ = text_rects(num, x, 96, 6, colors=[col])
    st += nr
    x += max(label_w(lab), 40) + 46
st += label(f"SINCE {SINCE}", 40, 146, "#94B0C2", 2)

# --- pemisah pixel ---
for yy in range(24, SH - 24, 24):
    st.append(f'<rect x="480" y="{yy}" width="8" height="12" fill="#5D275D"/>')

# --- panel kanan: TOP LANGS ---
RX = 520
st += label("TOP LANGS (BY REPO)", RX, 26, YELLOW, 3)
total_known = sum(n for _, n, _ in TOP_LANGS) + OTHER_REPOS
y = 68
for lab, n, col in TOP_LANGS + [("OTHER", OTHER_REPOS, "#94B0C2")]:
    st += label(lab, RX, y + 4, WHITE, 2)
    bx = RX + label_w(lab) + 18
    blocks = max(1, round((n / total_known) * 24))
    for i in range(blocks):
        st.append(f'<rect x="{bx + i*14}" y="{y}" width="14" height="18" fill="{col}"/>')
    pct = f"{round(n / total_known * 100)}%"
    st += label(pct, bx + blocks * 14 + 12, y + 4, col, 2)
    y += 34

st.append('</svg>')
# border pelangi biar konsisten dengan banner lain
st.insert(-1, '\n'.join(pixel_border(SW, SH, 10, RAINBOW)))
open(os.path.join(OUT, 'stats-card.svg'), 'w', encoding='utf-8').write('\n'.join(st))

print("OK: banner-header.svg, divider.svg, banner-footer.svg, stats-card.svg")
