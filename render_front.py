"""Render the Monday 7 December 2026 front page to entry.png (1024x1024).

Draws everything in code with Pillow — no photographs. Run:
    python3 render_front.py
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 230)
INK = (20, 20, 20)
MUTED = (90, 84, 72)
RED = (164, 22, 35)
RULE = (60, 55, 45)
SEA = (39, 75, 99)
SEA_LT = (64, 110, 138)
FLAME = (232, 89, 12)
FLAME_Y = (242, 160, 7)
SMOKE = (120, 120, 118)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, x1, y, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


def kicker(draw, x, y, text):
    f = font(SANS_B, 15)
    draw.text((x, y), text, font=f, fill=RED)
    return y + 22


def headline(draw, x, y, text, size, max_w, leading=None):
    f = font(SERIF_B, size)
    return para(draw, x, y, text, f, max_w, leading or size + 6)


def body(draw, x, y, text, size, max_w, leading=None):
    f = font(SANS, size)
    return para(draw, x, y, text, f, max_w, leading or size + 6)


def source(draw, x, y, text):
    f = font(SANS, 13)
    draw.text((x, y), text, font=f, fill=MUTED)
    return y + 18


def draw_tanker(draw, x, y, w, h, flame=True):
    """Small schematic tanker: dark hull, deck boxes, flame + smoke."""
    hull = [(x, y + h * 0.45), (x + w, y + h * 0.45),
            (x + w - w * 0.12, y + h), (x + w * 0.06, y + h)]
    draw.polygon(hull, fill=(28, 32, 38))
    draw.rectangle([x + w * 0.15, y + h * 0.18, x + w * 0.45, y + h * 0.45],
                   fill=(70, 76, 84))
    draw.rectangle([x + w * 0.55, y + h * 0.25, x + w * 0.78, y + h * 0.45],
                   fill=(70, 76, 84))
    if flame:
        fx, fy = x + w * 0.3, y + h * 0.18
        draw.polygon([(fx - 16, fy), (fx, fy - 34), (fx + 8, fy - 12),
                      (fx + 18, fy - 30), (fx + 26, fy)],
                     fill=FLAME)
        draw.polygon([(fx - 6, fy), (fx + 2, fy - 18), (fx + 12, fy)],
                     fill=FLAME_Y)
        draw.ellipse([fx - 26, fy - 52, fx - 6, fy - 32], fill=SMOKE)
        draw.ellipse([fx - 14, fy - 66, fx + 6, fy - 46], fill=SMOKE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 30  # margin

    # ---- Masthead ----
    f_mast = font(SERIF_B, 58)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 22), title, font=f_mast, fill=INK)
    f_date = font(SANS_B, 16)
    d.text((mx, 96), "MONDAY 7 DECEMBER 2026", font=f_date, fill=INK)
    right = "LATEST REPORTS AS OF 00:30 WIB"
    d.text((W - mx - d.textlength(right, font=f_date), 96), right,
           font=f_date, fill=RED)
    rule(d, mx, W - mx, 122, 3)
    rule(d, mx, W - mx, 128, 1)

    # ---- Lead story (left) + illustration (right) ----
    y = 142
    y = kicker(d, mx, y, "LEAD  ·  STRAIT OF HORMUZ")
    y = headline(d, mx, y, "SIXTH TANKER HITS MINE AS FIVE BURN IN THE STRAIT",
                 36, 610)
    y += 6
    y = body(d, mx, y,
             "Iran's Revolutionary Guard says five tankers caught fire in "
             "the eastern Strait of Hormuz on Saturday, accusing them of "
             "illicit crude transfers with their tracking switched off.",
             16, 610)
    y = body(d, mx, y,
             "A sixth tanker struck a mine on Sunday, state media said. "
             "Britain's UKMTO confirmed three vessels struck; Iran named "
             "no ships, and the claims could not be independently verified.",
             16, 610)
    y += 4
    source(d, mx, y, "Reuters / AP / UKMTO / IRNA — 5–6 Dec 2026")

    # Illustration panel: schematic strait with burning tankers
    px0, py0, px1, py1 = 668, 142, W - mx, 452
    d.rectangle([px0, py0, px1, py1], fill=SEA)
    d.rectangle([px0, py0, px1, py0 + 26], fill=(30, 58, 80))
    d.text((px0 + 10, py0 + 4), "STRAIT OF HORMUZ — SCHEMATIC",
           font=font(SANS_B, 12), fill=(220, 228, 235))
    # waves
    for i, wy in enumerate(range(py0 + 120, py1 - 20, 26)):
        d.arc([px0 + 8 + (i % 2) * 20, wy, px0 + 48 + (i % 2) * 20, wy + 14],
              0, 180, fill=SEA_LT, width=2)
    draw_tanker(d, px0 + 18, py0 + 150, 120, 62)
    draw_tanker(d, px0 + 168, py0 + 190, 120, 62)
    draw_tanker(d, px0 + 90, py0 + 250, 120, 52, flame=False)
    d.rectangle([px0, py1 - 30, px1, py1], fill=(20, 20, 20))
    d.text((px0 + 10, py1 - 26), "BRENT CRUDE  $91.63   ▼ 1.4%",
           font=font(SANS_B, 14), fill=(245, 240, 225))

    # ---- Row 2: Israel | Gaza ----
    rule(d, mx, W - mx, 478, 2)
    y2 = 492
    col_w = 466
    # Israel
    yy = kicker(d, mx, y2, "ISRAEL  ·  GOVERNMENT")
    yy = headline(d, mx, yy, "EISENKOT'S MIDNIGHT GAMBLE", 22, col_w)
    yy = body(d, mx, yy + 2,
              "Gadi Eisenkot has until midnight Sunday to announce a "
              "coalition to unseat Netanyahu — or ask for a 14-day "
              "extension. His Yashar party holds 27 seats, level with "
              "Likud, but his bloc has 47 of the 61 needed.",
              15, col_w)
    source(d, mx, yy + 2, "AP / Reuters — 6 Dec 2026")
    # Gaza
    gx = mx + col_w + 32
    d.line([(gx - 16, 492), (gx - 16, 668)], fill=RULE, width=1)
    yy = kicker(d, gx, y2, "GAZA")
    yy = headline(d, gx, yy, "HAMAS MILITARY CHIEF KILLED, ISRAEL SAYS", 22, col_w)
    yy = body(d, gx, yy + 2,
              "An overnight Israeli strike in Gaza killed the head of "
              "Hamas's armed wing, the military said. Two more Hamas "
              "operatives were reported killed in Khan Yunis and "
              "Gaza City.",
              15, col_w)
    source(d, gx, yy + 2, "IDF / Reuters — 6 Dec 2026")

    # ---- Row 3: Pakistan | Papua (background) ----
    rule(d, mx, W - mx, 682, 2)
    y3 = 696
    yy = kicker(d, mx, y3, "PAKISTAN  ·  BALOCHISTAN")
    yy = headline(d, mx, yy, "EIGHT HOSTAGES KILLED AT PAKISTAN MINE", 22, col_w)
    yy = body(d, mx, yy + 2,
              "Gunmen attacked the Reko Diq mine; eight hostages were "
              "killed and all attackers are dead, the government said.",
              15, col_w)
    source(d, mx, yy + 2, "Government of Pakistan — 6 Dec 2026")
    yy = kicker(d, gx, y3, "PAPUA  ·  BACKGROUND")
    yy = headline(d, gx, yy, "PAPUA TOLL 62 AS UNREST EBBS", 22, col_w)
    yy = body(d, gx, yy + 2,
              "Police confirmed 62 dead — 39 in Wamena — and 69 injured "
              "after days of unrest that followed 1 Dec anniversary "
              "rallies; 11,111 people displaced.",
              15, col_w)
    source(d, gx, yy + 2, "Indonesian National Police — 4 Dec 2026")

    # ---- Bottom row: three minis ----
    rule(d, mx, W - mx, 852, 2)
    y4 = 860
    mw = 300
    cxs = [mx, mx + mw + 22, mx + 2 * (mw + 22)]
    minis = [
        ("UNITED STATES", "FIRST U.S. MILITARY FIRING SQUAD SINCE 1961",
         "The 2009 Fort Hood gunman was executed in Texas on Saturday.",
         "AP — 6 Dec 2026"),
        ("MARKETS", "BITCOIN $44,341 — DOWN 26% IN FIVE DAYS",
         "Crypto slid on AI-encryption fears; S&P 500 −1.5%, Nikkei −2.7%.",
         "Market data — 6 Dec 2026"),
        ("SPORT & POLITICS", "HADJAR TAKES MAIDEN F1 POLE",
         "Hadjar starts the Abu Dhabi finale ahead of Verstappen.",
         "F1 — 6 Dec 2026"),
    ]
    for cx, (kick, head, txt, src) in zip(cxs, minis):
        yy = kicker(d, cx, y4, kick)
        yy = headline(d, cx, yy, head, 16, mw)
        yy = body(d, cx, yy + 2, txt, 13, mw)
        f_src = font(SANS, 12)
        d.text((cx, yy + 2), src, font=f_src, fill=MUTED)

    # ---- Footer ----
    rule(d, mx, W - mx, 992, 1)
    f_foot = font(SANS, 12)
    foot = ("Sources: Reuters · AP · UKMTO · IRNA · IDF · Indonesian National Police · market data.  "
            "Stories as reported 5–6 Dec 2026; page dated Monday 7 Dec 2026.")
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, 1000), foot, font=f_foot, fill=MUTED)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
