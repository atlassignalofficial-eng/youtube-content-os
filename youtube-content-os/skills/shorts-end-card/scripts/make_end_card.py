"""Make a branded Shorts end card for any channel: a still PNG and a 1.5 s animated MP4 (ping rings + button bounce + sound).

  python3 make_end_card.py --name "MY CHANNEL" --line1 "SEE THE" --line2 "FULL VIDEO" \
      --sub "Watch the whole story" --button "TAP BELOW" --bg "#111A30" --accent "#DDB55C" --out end_card

Then add it to a Short:  sh add_end_card.sh short.mp4 short_with_card.mp4 end_card.mp4
Needs: Pillow, numpy, ffmpeg. Fonts: pass --font-bold / --font-reg (any .ttf), default Poppins if installed, else DejaVu.
"""
import argparse, math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument('--name', default='YOUR CHANNEL'); ap.add_argument('--line1', default='SEE THE'); ap.add_argument('--line2', default='FULL VIDEO')
ap.add_argument('--sub', default='Watch the whole story'); ap.add_argument('--button', default='TAP BELOW')
ap.add_argument('--bg', default='#111A30'); ap.add_argument('--accent', default='#DDB55C'); ap.add_argument('--text', default='#FFFFFF')
ap.add_argument('--icon', default='', help='optional square PNG logo; default is a drawn globe')
ap.add_argument('--font-bold', default=''); ap.add_argument('--font-reg', default=''); ap.add_argument('--out', default='end_card')
a = ap.parse_args()

def font(path, fallbacks, size):
    for p in [path] + fallbacks:
        if p and os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()
BOLD = ['/usr/share/fonts/truetype/google-fonts/Poppins-Black.ttf', '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
REG = ['/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf', '/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']
hx = lambda h: tuple(int(h.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4))
BG, AC, TX = hx(a.bg), hx(a.accent), hx(a.text)
W, H, S = 1080, 1920, 2           # draw at 2x, downsample
GX, GY, GR = 600, 517, 220        # globe centre/radius (1x); ping origin is its left edge

def fit(text, path, fb, size, maxw, d):
    while size > 20:
        f = font(path, fb, size)
        if d.textlength(text, font=f) <= maxw: return f
        size -= 4
    return font(path, fb, size)

def base(with_button):
    im = Image.new('RGB', (W * S, H * S), BG); d = ImageDraw.Draw(im)
    def ctext(y, t, f, col, spacing=0):
        if spacing:
            ws = [d.textlength(c, font=f) for c in t]; x = (W * S - sum(ws) - spacing * (len(t) - 1)) / 2
            for c, w_ in zip(t, ws): d.text((x, y), c, font=f, fill=col); x += w_ + spacing
        else: d.text(((W * S - d.textlength(t, font=f)) / 2, y), t, font=f, fill=col)
    ctext(150 * S, a.name.upper(), fit(a.name.upper(), a.font_bold, BOLD, 58 * S, 760 * S, d), AC, spacing=14 * S)
    if a.icon:
        ic = Image.open(a.icon).convert('RGBA').resize((2 * GR * S, 2 * GR * S)); im.paste(ic, ((GX - GR) * S, (GY - GR) * S), ic)
    else:
        lw = 9 * S; cx, cy, r = GX * S, GY * S, GR * S
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=AC, width=lw)
        for k in (0.55, 0.0): d.ellipse([cx - r * k, cy - r, cx + r * k, cy + r], outline=AC, width=lw) if k else d.line([cx, cy - r, cx, cy + r], fill=AC, width=lw)
        for yy in (-0.5, 0, 0.5):
            hw = r * math.sqrt(1 - yy * yy); d.line([cx - hw, cy + yy * r, cx + hw, cy + yy * r], fill=AC, width=lw)
        d.ellipse([cx - r - 22 * S, cy - 22 * S, cx - r + 22 * S, cy + 22 * S], fill=AC)
    ctext(820 * S, a.line1.upper(), fit(a.line1.upper(), a.font_bold, BOLD, 120 * S, 900 * S, d), TX)
    ctext(960 * S, a.line2.upper(), fit(a.line2.upper(), a.font_bold, BOLD, 130 * S, 960 * S, d), AC)
    ctext(1115 * S, a.sub, fit(a.sub, a.font_reg, REG, 50 * S, 900 * S, d), TX)
    if with_button: d.alpha_composite if False else im.paste(button(), (230 * S, 1200 * S), button())
    return im

def button():
    bw, bh = 620 * S, 153 * S; b = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], radius=bh // 2, fill=AC + (255,))
    f = fit('▶ ' + a.button.upper(), a.font_bold, BOLD, 60 * S, bw - 160 * S, d)
    t = a.button.upper(); tw = d.textlength(t, font=f); x = (bw - tw) / 2 + 20 * S; y = (bh - f.size * 1.2) / 2
    d.polygon([(x - 70 * S, bh / 2 - 26 * S), (x - 70 * S, bh / 2 + 26 * S), (x - 25 * S, bh / 2)], fill=BG + (255,))
    d.text((x, y), t, font=f, fill=BG + (255,)); return b

still = base(True).resize((W, H), Image.LANCZOS); still.save(f'{a.out}.png')
plate = base(False).resize((W, H), Image.LANCZOS).convert('RGBA'); btn = button().resize((620, 153), Image.LANCZOS)
BX, BY, DX, DY, FPS, DUR, PINGS = 230, 1200, GX - GR, GY, 30, 1.5, [0.12, 0.62]

def frame(t):
    im = plate.copy(); lay = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for p in PINGS:
        u = (t - p) / 0.7
        if 0 <= u <= 1:
            r = (30 + 260 * (1 - (1 - u) ** 3)) * S
            d.arc([DX * S - r, DY * S - r, DX * S + r, DY * S + r], 125, 235, fill=AC + (int(255 * (1 - u) ** 1.5),), width=int((10 - 6 * u) * S))
    im.alpha_composite(lay.resize((W, H), Image.LANCZOS))
    if t >= 0.35:
        u = min((t - 0.35) / 0.35, 1); s = (0.6 + 0.4 * u) if u < 0.25 else (1 + 0.26 * math.sin(u * math.pi) * (1 - u) if u < 1 else 1)
        if t > 1.05: s *= 1 + 0.05 * math.sin(min((t - 1.05) / 0.25, 1) * math.pi)
        b = btn.resize((max(1, int(620 * s)), max(1, int(153 * s))), Image.LANCZOS)
        im.alpha_composite(b, (BX + (620 - b.width) // 2, BY + (153 - b.height) // 2))
    return im.convert('RGB')

p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f'{a.out}_v.mp4'], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
p.stdin.close(); p.wait()

SR = 48000; n = int(DUR * SR); au = np.zeros(n)
def add(s, t0):
    i = int(t0 * SR); e = min(n, i + len(s)); au[i:e] += s[:e - i]
for t0 in PINGS:
    tt = np.arange(int(.9 * SR)) / SR; s = .35 * np.exp(-tt * 7) * (np.sin(2 * np.pi * 1568 * tt) + .35 * np.sin(2 * np.pi * 3151 * tt))
    for dl, g in [(0, 1), (.11, .35), (.22, .15)]: add(g * s, t0 + dl)
for t0, amp in [(0.35, .3), (1.05, .18)]:
    tt = np.arange(int(.12 * SR)) / SR; f = 500 + 900 * np.exp(-tt * 40); add(amp * np.exp(-tt * 35) * np.sin(2 * np.pi * np.cumsum(f) / SR), t0)
au = au / np.abs(au).max() * .7
with wave.open(f'{a.out}.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.c_[au, au] * 32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{a.out}_v.mp4', '-i', f'{a.out}.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{a.out}.mp4'], check=True)
os.remove(f'{a.out}_v.mp4'); os.remove(f'{a.out}.wav')
print(f'made {a.out}.png and {a.out}.mp4')
