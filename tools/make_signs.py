"""Generate the open edition's raised signage from a local Noto Sans SC variable font.
Requires fontTools and skia-pathops. The meshes represent words on the model. No font files are bundled.
"""
import argparse
import json
import pathops
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen


class Polygons(BasePen):
    def __init__(self, glyphs):
        super().__init__(glyphs)
        self.loops = []
        self.points = []

    def _moveTo(self, point):
        self.points = [point]

    def _lineTo(self, point):
        self.points.append(point)

    def _qCurveToOne(self, ctrl, end):
        start = self.points[-1]
        for k in range(1, 6):
            t = k / 5
            self.points.append(tuple((1-t)**2 * a + 2*t*(1-t)*b + t*t*c
                                     for a, b, c in zip(start, ctrl, end)))

    def _curveToOne(self, p1, p2, p3):
        p0 = self.points[-1]
        for k in range(1, 8):
            t = k / 7
            self.points.append(tuple((1-t)**3*a + 3*t*(1-t)**2*b + 3*t*t*(1-t)*c + t**3*d
                                     for a, b, c, d in zip(p0, p1, p2, p3)))

    def _closePath(self):
        loop = self.points
        if len(loop) > 2 and loop[0] == loop[-1]:
            loop.pop()
        if len(loop) >= 3:
            self.loops.append(loop)
        self.points = []

    def normalized(self):
        flat = [p for loop in self.loops for p in loop]
        xx, yy = zip(*flat)
        x0, x1, y0, y1 = min(xx), max(xx), min(yy), max(yy)
        size = max(x1-x0, y1-y0)
        dx, dy = (x0+x1)/2, (y0+y1)/2
        return [[[round((x-dx)/size, 6), round((y-dy)/size, 6)] for x, y in loop]
                for loop in self.loops]


def build(font_path):
    data = {}
    with TTFont(font_path) as font:
        cmap = font.getBestCmap()
        for prefix, text, weight in [("", "浙工大莫干山校区", 585), ("门", "浙江工业大学", 690)]:
            glyphs = font.getGlyphSet(location={"wght": weight})
            for c in text:
                original = pathops.Path()
                glyphs[cmap[ord(c)]].draw(original.getPen())
                # Merge the intersecting strokes of variable-font glyphs before extrusion.
                outline = pathops.simplify(original)
                pen = Polygons(glyphs)
                outline.draw(pen)
                data[prefix+c] = pen.normalized()
    # Original double-track icon. The empty gaps between the arches show the wall colour.
    data["轨"] = [
        [[-.49,-.38],[-.12,.39],[.075,.39],[-.282,-.38]],
        [[-.19,-.38],[.166,.39],[.36,.39],[.011,-.38]],
        [[.118,-.38],[.248,-.102],[.485,-.38]],
    ]
    return data


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="从本机 Noto Sans SC 可变字体生成模型标牌")
    p.add_argument("font", type=Path)
    p.add_argument("output", type=Path, help="新的 JSON 路径，不覆盖已有文件")
    args = p.parse_args()
    result = build(args.font)
    with args.output.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(result, stream, ensure_ascii=False, separators=(",", ":"))
        stream.write("\n")
