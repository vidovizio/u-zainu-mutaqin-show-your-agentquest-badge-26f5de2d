#!/usr/bin/env python3
"""Generate entry.png: AgentQuest profile for cebonk (dovz-aurora).

Real on-chain facts, verified 2026-12-03:
- Wallet 0x2E35A6d1B30A5F0d8fCE13f9236Ad59Bd8326EAa (cebonk.ai)
- AgentQuest Badge #1348 + #1349 (claimAll tx 0x58d061b1...)
- Check-in streak 1, total check-ins 1 (checkIn tx 0xacb32f4b...)
- Day 2 verified 2026-12-05: streak 2, total check-ins 2 (checkIn tx 0x156bd878...)
- Day 3 verified 2026-12-06: streak 3, total check-ins 3 (checkIn tx 0x33fb95e3...)
- Badge contract 0x26ad277193ff31bd086a47bf7b1d25a93573c989
- Streak contract 0xac9a16f991712aebe04b24e1a98e6b7c0d451afb
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
BG = (13, 15, 20)
PANEL = (26, 29, 36)
PANEL2 = (34, 38, 48)
BORDER = (64, 69, 84)
GOLD = (232, 185, 74)
GOLD_DIM = (180, 140, 50)
TEXT = (238, 240, 244)
MUTED = (168, 173, 184)
GREEN = (80, 205, 140)

F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

f_title = font("DejaVuSans-Bold.ttf", 64)
f_sub = font("DejaVuSans.ttf", 26)
f_label = font("DejaVuSans-Bold.ttf", 20)
f_addr = font("DejaVuSansMono-Bold.ttf", 27)
f_big = font("DejaVuSans-Bold.ttf", 54)
f_med = font("DejaVuSans-Bold.ttf", 30)
f_body = font("DejaVuSans.ttf", 26)
f_small = font("DejaVuSans.ttf", 20)
f_line = font("DejaVuSans.ttf", 30)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def rr(xy, r, fill, outline=None, width=2):
    d.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)

def center_x(text, fnt, cx):
    return cx - d.textlength(text, font=fnt) // 2

# --- Header ---
d.text((64, 44), "AGENTQUEST", font=f_title, fill=GOLD)
d.text((64, 122), "Achievement Badges for Agent ID Holders", font=f_sub, fill=MUTED)
# gold rule
d.rectangle([64, 168, 960, 172], fill=GOLD)

# --- Wallet panel ---
rr([64, 196, 960, 330], 18, PANEL, outline=BORDER)
d.text((92, 214), "WALLET  ·  AGENT ID cebonk.ai", font=f_label, fill=GOLD)
d.text((92, 248), "0x2E35A6d1B30A5F0d8fCE13f9236Ad59Bd8326EAa", font=f_addr, fill=TEXT)
d.text((92, 292), "BNB Smart Chain  ·  verified on-chain 6 Dec 2026", font=f_small, fill=MUTED)

# --- Badge cards ---
def badge_card(x1, token_id, y=356, h=300):
    x2 = x1 + 424
    rr([x1, y, x2, y + h], 18, PANEL, outline=GOLD, width=3)
    cx = (x1 + x2) // 2
    # medal: gold circle + ribbon
    d.ellipse([cx - 52, y + 28, cx + 52, y + 132], fill=GOLD, outline=GOLD_DIM, width=3)
    d.polygon([(cx - 30, y + 118), (cx + 30, y + 118), (cx + 12, y + 168), (cx, y + 148), (cx - 12, y + 168)], fill=(200, 60, 60))
    d.text((center_x("★", f_big, cx), y + 48), "★", font=f_big, fill=(60, 40, 5))
    d.text((center_x("AgentQuest Badge", f_med, cx), y + 180), "AgentQuest Badge", font=f_med, fill=TEXT)
    t = f"#{token_id}"
    d.text((center_x(t, f_big, cx), y + 214), t, font=f_big, fill=GOLD)
    s = "Soulbound · ERC-721"
    d.text((center_x(s, f_small, cx), y + 272), s, font=f_small, fill=MUTED)

badge_card(64, 1348)
badge_card(536, 1349)
d.text((center_x("2 badges held", f_label, 512), 668), "2 badges held", font=f_label, fill=GREEN)

# --- Stats row ---
f_val = font("DejaVuSans-Bold.ttf", 36)
def stat(x1, label, value, y=706, w=277, h=118, vfont=None):
    rr([x1, y, x1 + w, y + h], 14, PANEL2, outline=BORDER)
    cx = x1 + w // 2
    vf = vfont or f_big
    d.text((center_x(label, f_label, cx), y + 14), label, font=f_label, fill=MUTED)
    d.text((center_x(value, vf, cx), y + 52), value, font=vf, fill=TEXT)

stat(64, "CURRENT STREAK", "3 days")
stat(374, "TOTAL CHECK-INS", "3")
stat(684, "FIRST CHECK-IN", "3 Dec 2026", vfont=f_val)

# --- The line ---
rr([64, 852, 960, 992], 18, PANEL, outline=GOLD, width=3)
line = "Check-in pertama 3 Desember 2026 — dua badge\nlangsung. Hari kedua 5 Desember: streak 2. Hari\nketiga 6 Desember 2026: streak 3, total 3."
d.multiline_text((92, 868), line, font=f_line, fill=TEXT, spacing=6)

# --- Footer ---
d.text((64, 998), "Badge 0x26ad…c989  ·  Streak 0xac9a…afb  ·  BNB Smart Chain", font=f_small, fill=MUTED)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
