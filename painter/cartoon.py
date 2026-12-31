"""Optional flat cartoon head and expression drawings for new characters."""
from functools import lru_cache
from PIL import Image, ImageDraw

INK = "#29223b"
SKIN = "#fff8ed"
MOUTH = "#713e50"
TONGUE = "#d58d96"


def head(pn, ry=1.04):
    from .ink.vec import ellipse
    outline = ellipse(pn.ox, pn.oy, pn.R, pn.R * ry, n=160,
                      wob=[(3, .009, 1.57), (4, .006, 3.14)])
    return pn.cv.shape(outline, SKIN, INK, pn.w(.06))


@lru_cache(maxsize=6)
def make_face(name):
    """Transparent face in the same coordinate system as the painter overlays."""
    if name not in ("smile", "talk", "mad", "shock", "panic", "dead"):
        raise ValueError("Unknown expression: " + name)
    scale = 2
    im = Image.new("RGBA", (876 * scale, 574 * scale))
    d = ImageDraw.Draw(im)

    def box(b):
        return tuple(round(v * scale) for v in b)

    def oval(b, fill, outline=None, width=8):
        d.ellipse(box(b), fill=fill, outline=outline, width=width * scale)

    def stroke(points, width=12, color=INK):
        p = [(round(x * scale), round(y * scale)) for x, y in points]
        d.line(p, fill=color, width=width * scale, joint="curve")
        r = width * scale / 2
        for x, y in (p[0], p[-1]):
            d.ellipse((x-r, y-r, x+r, y+r), fill=color)

    def curve(a, c, b):
        return [tuple((1-t)**2*a[j] + 2*(1-t)*t*c[j] + t*t*b[j]
                      for j in range(2)) for t in (i/32 for i in range(33))]

    def line(a, c, b, width=12, color=INK):
        stroke(curve(a, c, b), width, color)

    def area(points, fill, width=9):
        d.polygon([(round(x*scale), round(y*scale)) for x,y in points], fill=fill)
        stroke(points + [points[0]], width)

    def eye(x, y, rx, ry, gaze=0):
        oval((x-rx,y-ry,x+rx,y+ry), "#ffffff", INK)
        px = x + gaze
        oval((px-rx*.38,y-ry*.53,px+rx*.38,y+ry*.56), INK)
        oval((px-rx*.16,y-ry*.39,px+rx*.03,y-ry*.18), "#ffffff")

    if name == "dead":
        for x in (265, 565):
            stroke([(x-43,143),(x+43,224)], 14)
            stroke([(x+43,143),(x-43,224)], 14)
        line((360,367),(434,357),(510,367))
    elif name in ("shock", "panic"):
        for x in (265, 565):
            eye(x, 186, 82, 113 if name == "panic" else 105)
        line((173,65),(257,20),(345,65), 15)
        line((482,65),(568,20),(652,65), 15)
        if name == "shock":
            oval((363,291,511,485), MOUTH, INK, 10)
            oval((390,422,483,472), TONGUE)
        else:
            area(curve((285,377),(429,275),(577,375)) +
                 curve((577,375),(451,505),(285,377)), MOUTH)
            stroke([(319,376),(382,353),(454,344),(533,363)], 19, "#ffffff")
            oval((397,411,496,451), TONGUE)
    else:
        for x in (265, 565):
            eye(x, 185, 74, 96 if name == "talk" else 85)
        if name == "mad":
            stroke([(173,88),(349,139)], 17)
            stroke([(483,139),(659,88)], 17)
            area(curve((308,395),(429,292),(556,395)) +
                 curve((556,395),(430,445),(308,395)), "#ffffff")
        else:
            line((176,83),(252,38),(341,76), 14)
            line((488,76),(566,38),(651,83), 14)
            if name == "talk":
                oval((362,306,513,456), MOUTH, INK, 10)
                oval((389,402,484,447), TONGUE)
                stroke([(382,333),(488,333)], 17, "#ffffff")
            else:
                area(curve((275,320),(432,378),(586,309)) +
                     curve((586,309),(446,516),(275,320)), MOUTH)
                stroke([(310,339),(376,357),(449,362),(519,345),(553,332)], 20, "#ffffff")
                oval((401,407,495,437), TONGUE)
    return im.resize((876,574), Image.Resampling.LANCZOS)
