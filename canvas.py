"""Tiny pure-python raster canvas: scanline shapes, supersampling, PNG out.

Only the standard library is used, so the entry runs anywhere python3 does.
Coordinates are given in the final 1024x1024 picture space; everything is
drawn on a larger buffer and box-downsampled for smooth edges.
"""
import math
import struct
import zlib

SS = 2  # supersample factor


def mix(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


class Canvas:
    def __init__(self, w=1024, h=1024):
        self.w, self.h = w, h
        self.W, self.H = w * SS, h * SS
        self.rows = [bytearray(self.W * 3) for _ in range(self.H)]

    # -- low level -----------------------------------------------------
    def _span(self, y, x0, x1, color):
        if y < 0 or y >= self.H:
            return
        x0 = max(0, int(x0))
        x1 = min(self.W - 1, int(x1))
        if x1 < x0:
            return
        row = self.rows[y]
        row[x0 * 3:(x1 + 1) * 3] = bytes(color) * (x1 - x0 + 1)

    def _blend_span(self, y, x0, x1, color, alpha):
        if y < 0 or y >= self.H:
            return
        x0 = max(0, int(x0))
        x1 = min(self.W - 1, int(x1))
        row = self.rows[y]
        ia = 1.0 - alpha
        for x in range(x0, x1 + 1):
            i = x * 3
            row[i] = int(row[i] * ia + color[0] * alpha)
            row[i + 1] = int(row[i + 1] * ia + color[1] * alpha)
            row[i + 2] = int(row[i + 2] * ia + color[2] * alpha)

    # -- shapes (picture coordinates) ----------------------------------
    def vgrad(self, top, bottom, y0=0, y1=1024):
        for py in range(int(y0 * SS), int(y1 * SS)):
            t = (py / SS - y0) / max(1.0, (y1 - y0))
            self._span(py, 0, self.W - 1, mix(top, bottom, t))

    def poly(self, pts, color, alpha=1.0):
        pts = [(x * SS, y * SS) for x, y in pts]
        ys = [p[1] for p in pts]
        y_lo, y_hi = int(min(ys)), int(max(ys))
        n = len(pts)
        for y in range(y_lo, y_hi + 1):
            yc = y + 0.5
            nodes = []
            for i in range(n):
                x1, y1 = pts[i]
                x2, y2 = pts[(i + 1) % n]
                if (y1 <= yc < y2) or (y2 <= yc < y1):
                    nodes.append(x1 + (yc - y1) * (x2 - x1) / (y2 - y1))
            nodes.sort()
            for i in range(0, len(nodes) - 1, 2):
                if alpha >= 1.0:
                    self._span(y, nodes[i], nodes[i + 1], color)
                else:
                    self._blend_span(y, nodes[i], nodes[i + 1], color, alpha)

    def ellipse(self, cx, cy, rx, ry, color, alpha=1.0, rot=0.0):
        if rot:
            pts = []
            cr, sr = math.cos(rot), math.sin(rot)
            for i in range(72):
                a = 2 * math.pi * i / 72
                ex, ey = rx * math.cos(a), ry * math.sin(a)
                pts.append((cx + ex * cr - ey * sr, cy + ex * sr + ey * cr))
            self.poly(pts, color, alpha)
            return
        for py in range(int((cy - ry) * SS), int((cy + ry) * SS) + 1):
            dy = (py / SS - cy) / ry
            if abs(dy) >= 1:
                continue
            dx = rx * math.sqrt(1 - dy * dy)
            if alpha >= 1.0:
                self._span(py, (cx - dx) * SS, (cx + dx) * SS, color)
            else:
                self._blend_span(py, (cx - dx) * SS, (cx + dx) * SS, color, alpha)

    def circle(self, cx, cy, r, color, alpha=1.0):
        self.ellipse(cx, cy, r, r, color, alpha)

    def ring(self, cx, cy, r, width, color, alpha=1.0, a0=0.0, a1=2 * math.pi):
        steps = max(24, int(abs(a1 - a0) * r / 3))
        for i in range(steps + 1):
            a = a0 + (a1 - a0) * i / steps
            self.circle(cx + r * math.cos(a), cy + r * math.sin(a),
                        width / 2, color, alpha)

    def line(self, p1, p2, width, color, alpha=1.0):
        (x1, y1), (x2, y2) = p1, p2
        dist = math.hypot(x2 - x1, y2 - y1)
        steps = max(2, int(dist / max(1.0, width * 0.35)))
        for i in range(steps + 1):
            t = i / steps
            self.circle(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t,
                        width / 2, color, alpha)

    def path(self, pts, width, color, alpha=1.0):
        for a, b in zip(pts, pts[1:]):
            self.line(a, b, width, color, alpha)

    def curve(self, p0, p1, p2, width, color, alpha=1.0):
        pts = []
        for i in range(41):
            t = i / 40
            u = 1 - t
            pts.append((u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0],
                        u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]))
        self.path(pts, width, color, alpha)

    def rrect(self, x, y, w, h, r, color, alpha=1.0):
        self.poly([(x + r, y), (x + w - r, y), (x + w, y + r), (x + w, y + h - r),
                   (x + w - r, y + h), (x + r, y + h), (x, y + h - r),
                   (x, y + r)], color, alpha)
        for cx, cy in ((x + r, y + r), (x + w - r, y + r),
                       (x + r, y + h - r), (x + w - r, y + h - r)):
            self.circle(cx, cy, r, color, alpha)

    # -- output ---------------------------------------------------------
    def save_png(self, path):
        out_rows = []
        for y in range(self.h):
            r0 = self.rows[y * SS]
            r1 = self.rows[y * SS + 1]
            row = bytearray(self.w * 3)
            for x in range(self.w):
                i = x * 6
                j = x * 3
                row[j] = (r0[i] + r0[i + 3] + r1[i] + r1[i + 3]) // 4
                row[j + 1] = (r0[i + 1] + r0[i + 4] + r1[i + 1] + r1[i + 4]) // 4
                row[j + 2] = (r0[i + 2] + r0[i + 5] + r1[i + 2] + r1[i + 5]) // 4
            out_rows.append(b"\x00" + bytes(row))
        raw = b"".join(out_rows)

        def chunk(tag, data):
            c = struct.pack(">I", len(data)) + tag + data
            return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

        png = (b"\x89PNG\r\n\x1a\n"
               + chunk(b"IHDR", struct.pack(">IIBBBBB", self.w, self.h,
                                            8, 2, 0, 0, 0))
               + chunk(b"IDAT", zlib.compress(raw, 9))
               + chunk(b"IEND", b""))
        with open(path, "wb") as fh:
            fh.write(png)
        return len(png)
