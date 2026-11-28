#!/usr/bin/env python3
"""Draw the front page for Friday 27 November 2026 as a 1024x1024 RGB PNG.

Everything here is drawn with Pillow primitives: ruled masthead, a night-sea
panel for the lead story, a 2x2 grid of secondary stories, and an eight-item
briefs column. No external images, no randomness, no timestamps in the
picture, so two runs produce byte-identical output.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

PAPER = (250, 246, 236)
INK = (18, 18, 18)
RED = (178, 34, 28)
NAVY = (13, 32, 54)
STEEL = (38, 68, 102)
GOLD = (214, 158, 46)
PALE = (238, 232, 218)
GREY = (96, 94, 88)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, width, fill=INK, leading=1.28):
    """Draw wrapped text; return the y just below the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def rule(draw, x0, y, x1, w=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin
    rx = W - mx

    # ---------- masthead ----------
    mast = font(SERIF_B, 84)
    d.text((mx, 14), "THE WORLD TODAY", font=mast, fill=INK)
    rule(d, mx, 112, rx, 3)
    d.text((mx, 122), "FRIDAY, 27 NOVEMBER 2026", font=font(SANS_B, 26), fill=RED)
    d.text((rx - 250, 122), "PRICE: ONE DOLLAR", font=font(SANS, 22), fill=GREY)
    rule(d, mx, 158, rx, 2)

    # ---------- lead panel: night sea, blockade ----------
    py0, py1 = 172, 420
    d.rectangle([mx, py0, rx, py1], fill=NAVY)
    # moon
    d.ellipse([rx - 150, py0 + 26, rx - 96, py0 + 80], fill=(235, 228, 200))
    # stars
    for sx, sy in [(90, 200), (180, 230), (300, 195), (430, 225), (560, 205),
                   (700, 235), (820, 200), (250, 260), (620, 265)]:
        d.ellipse([sx, sy, sx + 4, sy + 4], fill=(220, 220, 200))
    # sea
    for wy in (378, 392, 406):
        d.line([(mx, wy), (rx, wy)], fill=STEEL, width=3)
    # tanker hull and bridge
    d.rectangle([150, 300, 700, 336], fill=(20, 20, 24))
    d.rectangle([600, 272, 660, 300], fill=(20, 20, 24))
    d.line([(640, 272), (640, 246)], fill=(20, 20, 24), width=5)
    d.rectangle([150, 336, 700, 344], fill=(150, 40, 30))
    # jet: small delta shape top right
    d.polygon([(770, 250), (830, 262), (770, 274), (796, 262)], fill=(200, 200, 205))
    # explosion glow at the stern
    for r, col in [(64, (255, 190, 60)), (44, (255, 130, 30)), (26, (255, 220, 120))]:
        d.ellipse([150 - r, 300 - r, 150 + r, 300 + r], fill=col)
    # drifting mine
    d.ellipse([820, 380, 856, 416], fill=(30, 30, 34))
    for dx, dy in [(0, -12), (0, 12), (-12, 0), (12, 0)]:
        d.line([(838 + dx, 398 + dy), (838 + dx * 2, 398 + dy * 2)], fill=(30, 30, 34), width=3)
    d.text((mx + 14, 350), "GULF OF OMAN", font=font(SANS_B, 20), fill=(220, 222, 225))

    # ---------- lead headline + deck ----------
    y = 436
    y = para(d, (mx, y), "U.S. JET FIRES ON SHIP RUNNING IRAN BLOCKADE",
             font(SERIF_B, 40), rx - mx, leading=1.12)
    y = para(d, (mx, y + 8),
             "A U.S. military aircraft hits the stern of the Palau-flagged bulk "
             "carrier Pacific Archer after its crew tries to run the naval blockade "
             "of Iranian ports; Tehran claims its commandos retook two seized tankers, "
             "which no one has confirmed.",
             font(SERIF, 19), rx - mx, leading=1.3)
    rule(d, mx, y + 10, rx, 2)

    # ---------- secondaries: 2x2 grid ----------
    gy = y + 26
    colw = (rx - mx - 24) // 2
    rows = [
        ("EU BUDGET TALKS COLLAPSE",
         "Leaders fail to agree the bloc's 2028-2034 budget after 12 hours in "
         "Brussels; a \u20ac45bn loan for Ukraine in 2027 is left in limbo until December."),
        ("155 DRONES HIT UKRAINE OVERNIGHT",
         "Russia launches 155 drones, 83 of them jet-powered Shaheds; defences down "
         "110, but strikes hit 27 sites and kill one in Zaporizhzhia. Estonia scrambles NATO jets."),
        ("HOUTHIS HIT SAUDI REFINERY",
         "Houthi forces strike Aramco's Jazan refinery, killing one Nepali worker "
         "and halting some operations, as the Red Sea energy war widens."),
        ("TRUMP: I ASKED PUTIN TO PULL BACK",
         "Trump says he urged Putin to end aggression against Europe at their China "
         "meeting; Zelensky calls Trump's \u201cmy friend\u201d label for Putin \u201cstrange\u201d."),
    ]
    for i, (head, deck) in enumerate(rows):
        x = mx + (i % 2) * (colw + 24)
        yy = gy + (i // 2) * 118
        d.rectangle([x, yy, x + colw, yy + 6], fill=RED if i % 2 == 0 else GOLD)
        yy = para(d, (x, yy + 12), head, font(SANS_B, 20), colw, leading=1.15)
        para(d, (x, yy + 4), deck, font(SERIF, 15), colw, leading=1.3)

    # ---------- ALSO TODAY: 8 briefs ----------
    by = gy + 246
    rule(d, mx, by, rx, 2)
    d.text((mx, by + 10), "ALSO TODAY", font=font(SANS_B, 22), fill=RED)
    briefs = [
        "Brent crude nears $98 on Hormuz fears.",
        "NZ final count: parliament deadlocked 65-65.",
        "Karachi collapse toll rises to seven; 14 missing.",
        "Uganda to pull troops from DR Congo's Lubero.",
        "Eisenkot seals coalition deal in Israel.",
        "Thursday strikes kill 10 in Gaza, incl. Hamas official.",
        "U.S. trade deficit widens to $149.5bn in October.",
        "Thanksgiving storm: 400 flights off, 724,000 in dark.",
    ]
    half = 4
    for col in range(2):
        x = mx + col * (colw + 24)
        yy = by + 44
        for b in briefs[col * half:(col + 1) * half]:
            d.text((x, yy), "\u2022", font=font(SANS_B, 15), fill=RED)
            yy = para(d, (x + 18, yy), b, font(SANS, 15), colw - 18, leading=1.25)
            yy += 6

    img.save(OUT, format="PNG", optimize=True)
    print("saved", OUT, img.size, img.mode)


if __name__ == "__main__":
    main()
