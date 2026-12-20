"""The picture: a reindeer fast asleep on its back in the snow, one harness
strap buckled and the other trailing loose, while Santa sits in the waiting
sleigh holding a ringing alarm clock over it. Wordless gag, big silhouettes.
"""
import math
import random

from canvas import Canvas, mix

# palette
SKY_TOP = (16, 24, 64)
SKY_LOW = (64, 84, 150)
MOON = (250, 240, 200)
SNOW = (238, 244, 255)
SNOW_SH = (186, 205, 238)
PINE = (24, 74, 62)
PINE_D = (16, 54, 48)
BROWN = (146, 92, 54)
BROWN_D = (110, 66, 38)
CREAM = (240, 214, 176)
ANTLER = (96, 64, 40)
RED = (198, 40, 44)
RED_D = (150, 26, 34)
GOLD = (240, 184, 64)
GREEN = (42, 140, 84)
SKIN = (248, 196, 160)
WHITE = (252, 252, 250)
INK = (38, 30, 34)
LEATHER = (120, 70, 36)


def star(c, x, y, r, color=(255, 246, 210)):
    c.poly([(x, y - r), (x + r * 0.28, y - r * 0.28), (x + r, y),
            (x + r * 0.28, y + r * 0.28), (x, y + r),
            (x - r * 0.28, y + r * 0.28), (x - r, y),
            (x - r * 0.28, y - r * 0.28)], color)


def pine(c, x, base, h, color=PINE):
    w = h * 0.42
    c.poly([(x - 8, base), (x + 8, base), (x + 6, base - h * 0.18),
            (x - 6, base - h * 0.18)], (90, 60, 38))
    for i, (fy, fw) in enumerate(((0.12, 1.0), (0.42, 0.74), (0.68, 0.46))):
        yb = base - h * fy
        yt = base - h * (fy + 0.42)
        c.poly([(x - w * fw / 2, yb), (x + w * fw / 2, yb), (x, yt)],
               color if i % 2 == 0 else PINE_D)
        c.poly([(x - w * fw / 2, yb), (x + w * fw / 2, yb),
                (x + w * fw * 0.28, yb - 10), (x - w * fw * 0.28, yb - 10)],
               SNOW, alpha=0.85)


def background(c):
    c.vgrad(SKY_TOP, SKY_LOW, 0, 720)
    rng = random.Random(1224)
    for _ in range(130):
        x, y = rng.uniform(0, 1024), rng.uniform(0, 560)
        r = rng.uniform(1.2, 3.4)
        c.circle(x, y, r, (255, 250, 225), alpha=rng.uniform(0.35, 0.95))
    for x, y, r in ((120, 110, 13), (330, 70, 10), (700, 90, 12),
                    (940, 200, 10), (520, 150, 9)):
        star(c, x, y, r)
    # moon with a sleepy crescent shadow
    c.circle(880, 128, 62, MOON)
    c.circle(852, 112, 54, mix(SKY_TOP, SKY_LOW, 0.25))
    c.circle(902, 150, 9, (232, 218, 178))
    c.circle(918, 112, 6, (232, 218, 178))
    # far rooftops and chimneys
    for x, w, top in ((-30, 300, 612), (210, 260, 646), (760, 320, 626)):
        c.poly([(x, 730), (x, top + 60), (x + w / 2, top),
                (x + w, top + 60), (x + w, 730)], (34, 42, 84))
        c.poly([(x - 8, top + 66), (x + w / 2, top - 6), (x + w + 8, top + 66),
                (x + w - 26, top + 66), (x + w / 2, top + 16),
                (x + 26, top + 66)], SNOW_SH)
        for wx in (x + w * 0.3, x + w * 0.62):
            c.rrect(wx, top + 96, 30, 40, 6, (255, 196, 92))
            c.line((wx + 15, top + 96), (wx + 15, top + 136), 4, (34, 42, 84))
    c.rrect(96, 540, 42, 84, 4, (52, 48, 88))
    c.rrect(88, 528, 58, 18, 6, SNOW)
    for i, (x, y, r) in enumerate(((118, 506, 16), (132, 472, 22),
                                   (154, 430, 29))):
        c.circle(x, y, r, (210, 220, 245), alpha=0.55)
    pine(c, 52, 760, 300)
    pine(c, 968, 780, 340)
    pine(c, 640, 724, 190, PINE_D)
    # snow ground: two drifts
    c.ellipse(240, 900, 620, 250, SNOW_SH)
    c.ellipse(820, 930, 640, 260, mix(SNOW_SH, SNOW, 0.55))
    c.ellipse(512, 1010, 760, 300, SNOW)
    for x, y, rx in ((180, 860, 120), (860, 900, 150), (520, 960, 190)):
        c.ellipse(x, y, rx, 26, SNOW_SH, alpha=0.5)


def gift(c, x, y, w, h, box, ribbon, rot=0.0):
    cr, sr = math.cos(rot), math.sin(rot)

    def pt(dx, dy):
        return (x + dx * cr - dy * sr, y + dx * sr + dy * cr)

    c.poly([pt(-w / 2, -h / 2), pt(w / 2, -h / 2), pt(w / 2, h / 2),
            pt(-w / 2, h / 2)], box)
    c.poly([pt(-w / 2 - 5, -h / 2 - 12), pt(w / 2 + 5, -h / 2 - 12),
            pt(w / 2 + 5, -h / 2 + 6), pt(-w / 2 - 5, -h / 2 + 6)],
           mix(box, WHITE, 0.18))
    c.poly([pt(-9, -h / 2 - 12), pt(9, -h / 2 - 12), pt(9, h / 2),
            pt(-9, h / 2)], ribbon)
    bx, by = pt(0, -h / 2 - 16)
    c.ellipse(bx - 16, by, 18, 10, ribbon, rot=rot - 0.5)
    c.ellipse(bx + 16, by, 18, 10, ribbon, rot=rot + 0.5)
    c.circle(bx, by, 7, mix(ribbon, WHITE, 0.25))


def sleigh_and_santa(c):
    # waiting sleigh, right side, nose pointing left toward the reindeer
    c.ellipse(790, 872, 215, 30, SNOW_SH, alpha=0.65)          # shadow
    # runners
    c.curve((590, 856), (760, 884), (960, 856), 13, GOLD)
    c.curve((590, 856), (566, 830), (588, 806), 13, GOLD)      # curled front
    c.circle(592, 802, 13, GOLD)
    for x in (660, 790, 905):
        c.line((x, 862), (x - 8, 800), 11, mix(GOLD, INK, 0.25))
    # hull
    c.poly([(596, 724), (640, 800), (700, 838), (880, 838), (946, 792),
            (962, 700), (918, 664), (700, 676), (622, 696)], RED)
    c.poly([(596, 724), (622, 696), (700, 676), (918, 664), (962, 700),
            (946, 726), (700, 714), (618, 740)], RED_D)
    c.curve((612, 752), (780, 796), (950, 742), 9, GOLD)
    for x in (680, 780, 880):                                   # gold studs
        star(c, x, 786, 15, GOLD)
    c.rrect(688, 640, 238, 44, 20, (120, 30, 40))               # seat rim
    # sack of presents behind Santa
    c.ellipse(902, 612, 84, 92, GREEN)
    c.ellipse(902, 612, 84, 92, mix(GREEN, INK, 0.25), alpha=0.0)
    c.poly([(856, 548), (948, 548), (924, 500), (880, 500)], mix(GREEN, WHITE, 0.15))
    gift(c, 872, 528, 62, 52, (64, 110, 210), GOLD, rot=-0.18)
    gift(c, 936, 540, 54, 46, (150, 70, 190), (255, 220, 120), rot=0.22)
    c.curve((848, 560), (902, 592), (956, 560), 10, GOLD)
    # Santa seated, leaning toward the reindeer
    c.ellipse(756, 668, 86, 96, RED)                            # coat body
    c.poly([(700, 600), (812, 600), (792, 756), (720, 756)], RED)
    c.rrect(742, 600, 30, 150, 12, WHITE)                       # coat trim
    c.rrect(694, 700, 124, 30, 12, INK)                         # belt
    c.rrect(738, 704, 38, 24, 5, GOLD)
    c.rrect(748, 709, 18, 14, 3, INK)
    c.ellipse(756, 540, 62, 66, SKIN)                           # head
    c.ellipse(756, 596, 66, 62, WHITE)                          # beard
    c.ellipse(756, 560, 44, 34, SKIN)
    c.ellipse(756, 584, 30, 14, WHITE)                          # moustache
    c.circle(756, 566, 13, (240, 150, 130))                     # nose
    c.ellipse(726, 590, 15, 10, (250, 170, 160), alpha=0.8)     # cheeks
    c.ellipse(786, 590, 15, 10, (250, 170, 160), alpha=0.8)
    # exasperated eyes looking left at the sleeper, raised brows
    for ex in (732, 776):
        c.ellipse(ex, 540, 13, 15, WHITE)
        c.circle(ex - 5, 544, 6, INK)
    c.line((714, 516), (744, 508), 8, WHITE)
    c.line((764, 508), (794, 516), 8, WHITE)
    c.curve((742, 606), (756, 598), (770, 606), 6, (170, 90, 90))  # flat mouth
    # hat flopped sideways
    c.poly([(694, 512), (818, 512), (800, 446), (730, 420), (700, 462)], RED)
    c.curve((800, 446), (852, 452), (856, 510), 34, RED)
    c.circle(858, 524, 24, WHITE)
    c.rrect(688, 498, 136, 30, 15, WHITE)
    # left arm stretched out holding a ringing alarm clock over the reindeer
    c.line((706, 640), (612, 596), 40, RED)
    c.circle(606, 594, 22, WHITE)
    c.circle(584, 576, 20, SKIN)
    alarm_clock(c, 540, 540)
    # right arm: hand pressed to forehead
    c.line((812, 646), (856, 576), 40, RED)
    c.line((856, 576), (806, 512), 34, RED)
    c.circle(802, 506, 21, SKIN)
    # boot poking out of the sleigh front
    c.line((706, 742), (636, 760), 38, RED_D)
    c.poly([(648, 738), (596, 744), (588, 776), (600, 792), (652, 788)], INK)
    c.rrect(640, 734, 26, 52, 10, WHITE)


def alarm_clock(c, x, y):
    for dx, dy in ((-34, -52), (34, -52)):                      # bells
        c.ellipse(x + dx, y + dy, 26, 17, GOLD, rot=0.6 if dx < 0 else -0.6)
    c.line((x - 16, y - 44), (x - 30, y - 58), 7, INK)
    c.line((x + 16, y - 44), (x + 30, y - 58), 7, INK)
    c.circle(x, y - 66, 9, INK)                                 # hammer
    c.line((x - 34, y + 52), (x - 48, y + 82), 10, INK)         # legs
    c.line((x + 34, y + 52), (x + 48, y + 82), 10, INK)
    c.circle(x, y, 62, RED)
    c.circle(x, y, 50, WHITE)
    for i in range(12):                                         # tick marks
        a = i * math.pi / 6
        c.line((x + 40 * math.sin(a), y - 40 * math.cos(a)),
               (x + 46 * math.sin(a), y - 46 * math.cos(a)), 5, INK)
    c.line((x, y), (x, y - 34), 8, INK)                         # hands: midnight
    c.line((x, y), (x + 10, y - 26), 8, RED)
    c.circle(x, y, 7, INK)
    for r, a0, a1 in ((86, -2.6, -1.9), (104, -2.7, -1.8),
                      (86, -1.25, -0.55), (104, -1.35, -0.45)):
        c.ring(x, y, r, 7, GOLD, a0=a0, a1=a1)                  # ringing arcs


def antler(c, x, y, flip, scale=1.0):
    s = flip * scale
    main = [(x, y), (x + 10 * s, y - 62 * scale), (x + 34 * s, y - 116 * scale),
            (x + 66 * s, y - 152 * scale)]
    c.path(main, 15 * scale, ANTLER)
    for (bx, by), (tx, ty) in (
            ((x + 6 * s, y - 40 * scale), (x - 34 * s, y - 78 * scale)),
            ((x + 20 * s, y - 88 * scale), (x - 16 * s, y - 134 * scale)),
            ((x + 44 * s, y - 130 * scale), (x + 34 * s, y - 182 * scale))):
        c.line((bx, by), (tx, ty), 11 * scale, ANTLER)
        c.circle(tx, ty, 6 * scale, ANTLER)


def leg_up(c, hip, knee, hoof, color=BROWN):
    c.line(hip, knee, 44, color)
    c.line(knee, hoof, 36, color)
    c.ellipse(hoof[0], hoof[1] - 8, 27, 20, INK, rot=0.4)
    c.line((hoof[0] - 4, hoof[1] - 26), (hoof[0] - 2, hoof[1] + 8), 6, SNOW_SH)


def reindeer(c):
    c.ellipse(360, 886, 280, 36, SNOW_SH, alpha=0.7)            # shadow
    # gift-box pillow under the head, spilled presents nearby
    gift(c, 150, 838, 190, 104, GREEN, GOLD, rot=-0.05)
    gift(c, 96, 922, 110, 76, (64, 110, 210), (255, 220, 120), rot=0.14)
    gift(c, 560, 912, 96, 68, (150, 70, 190), GOLD, rot=-0.2)
    c.circle(486, 946, 26, RED)                                 # bauble
    c.rrect(478, 914, 16, 12, 3, GOLD)
    star(c, 486, 946, 12, (255, 220, 150))
    # tail
    c.ellipse(566, 742, 44, 34, CREAM, rot=-0.5)
    # body on its back, round belly up
    c.ellipse(368, 772, 224, 118, BROWN, rot=-0.06)
    c.ellipse(372, 744, 168, 92, mix(BROWN, CREAM, 0.35), rot=-0.06)
    c.ellipse(378, 730, 128, 70, CREAM, rot=-0.06)
    c.circle(398, 742, 9, mix(CREAM, BROWN_D, 0.45))            # belly button
    for x, y in ((292, 700), (330, 676), (452, 692)):           # faint spots
        c.ellipse(x, y, 20, 13, mix(CREAM, BROWN, 0.4), alpha=0.7, rot=0.4)
    # all four legs kicked up in a dream gallop, drawn over the belly
    leg_up(c, (336, 692), (306, 596), (356, 536), BROWN_D)
    leg_up(c, (462, 692), (516, 606), (478, 532), BROWN_D)
    leg_up(c, (284, 718), (244, 628), (290, 556))
    leg_up(c, (404, 712), (390, 610), (444, 548))
    # near leg flopped over the belly
    c.line((470, 760), (548, 700), 44, BROWN)
    c.line((548, 700), (596, 756), 36, BROWN)
    c.ellipse(604, 766, 27, 20, INK, rot=0.7)
    # ---- harness, half on -------------------------------------------
    # buckled chest strap (the half that made it on)
    strap = [(486, 668), (522, 744), (510, 848), (462, 892)]
    c.path(strap, 34, RED)
    c.path(strap, 34, RED_D, alpha=0.0)
    for x, y in ((500, 706), (520, 772), (498, 836)):           # bells
        c.circle(x, y, 17, GOLD)
        c.line((x - 10, y + 8), (x + 10, y + 8), 5, mix(GOLD, INK, 0.4))
        c.circle(x, y + 13, 4, INK)
    c.rrect(496, 730, 44, 40, 8, GOLD)                          # buckle
    c.rrect(506, 739, 24, 22, 5, RED_D)
    # the other strap: slipped off, looped round a raised leg, trailing
    c.ring(266, 592, 42, 20, RED, a0=0.2, a1=5.6)
    c.circle(226, 620, 15, GOLD)
    c.circle(308, 562, 15, GOLD)
    # its strap end lies loose in the snow, buckle unfastened
    c.curve((348, 906), (520, 952), (656, 902), 16, LEATHER)
    c.rrect(648, 884, 40, 34, 7, GOLD, )                        # loose buckle
    c.rrect(658, 892, 20, 18, 4, SNOW)
    # slack reins from the sleigh drooping into the snow
    c.curve((612, 716), (560, 830), (516, 758), 9, LEATHER)
    c.curve((612, 736), (540, 902), (452, 946), 9, mix(LEATHER, INK, 0.3))
    # ---- head, upside-down-ish on the pillow -------------------------
    antler(c, 168, 648, -1, 0.95)
    antler(c, 238, 636, 1, 0.8)
    c.ellipse(118, 700, 34, 52, BROWN_D, rot=0.7)               # floppy ear
    c.ellipse(118, 704, 19, 36, (232, 160, 150), rot=0.7)
    c.ellipse(196, 716, 96, 80, BROWN, rot=0.35)                # head
    c.ellipse(128, 762, 62, 46, CREAM, rot=0.35)                # muzzle
    # glowing red nose, dimmed for sleep, with a snore bubble
    c.circle(84, 742, 34, RED, alpha=0.28)
    c.circle(84, 742, 24, RED)
    c.circle(76, 734, 8, (255, 190, 180))
    c.circle(46, 700, 20, (190, 225, 255), alpha=0.75)
    c.circle(40, 694, 6, WHITE, alpha=0.9)
    c.circle(24, 664, 12, (190, 225, 255), alpha=0.6)
    # closed happy eye, raised brow, tongue lolling out
    c.curve((176, 692), (200, 706), (226, 690), 9, INK)
    c.curve((178, 664), (202, 654), (224, 662), 7, BROWN_D)
    c.ellipse(238, 738, 22, 15, (250, 170, 160), alpha=0.85)    # cheek
    c.curve((112, 788), (140, 800), (168, 786), 8, INK)         # smile
    c.ellipse(146, 812, 20, 30, (244, 130, 150), rot=0.25)      # tongue
    c.line((146, 790), (150, 832), 5, (214, 96, 120))
    # sleep bubbles drifting up: little moons and stars, no letters
    for x, y, r in ((300, 560, 30), (356, 486, 42), (428, 398, 56)):
        c.circle(x, y, r, (200, 228, 255), alpha=0.5)
        c.ring(x, y, r, 5, (220, 240, 255), alpha=0.85)
    star(c, 356, 486, 20, GOLD)
    c.circle(428, 398, 22, MOON)
    c.circle(416, 390, 19, mix(SKY_TOP, SKY_LOW, 0.55))
    star(c, 300, 560, 13, GOLD)


def draw():
    c = Canvas()
    background(c)
    sleigh_and_santa(c)
    reindeer(c)
    # falling snow in front, sparse and soft
    rng = random.Random(25)
    for _ in range(90):
        c.circle(rng.uniform(0, 1024), rng.uniform(0, 1024),
                 rng.uniform(2, 5), WHITE, alpha=rng.uniform(0.35, 0.9))
    return c
