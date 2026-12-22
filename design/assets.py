"""Prepare the Afrotrack site imagery.

Source images are downloaded from the live Afrotrack site and the project root,
then re-encoded for the web so the pages stay light. Product photography keeps
a white background (it is shot on white) and is cropped square.
"""
from pathlib import Path
import io
import shutil
import urllib.request

from PIL import Image

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT.parent / "assets"
# The repository root is the folder that holds bg-3.png.
PROJECT = next(p for p in ROOT.parents if (p / "bg-3.png").is_file())
CACHE = PROJECT / "tmp" / "afro-assets"

BASE = "https://afrotrack.co.za/wp-content/uploads"

# name -> source URL or local file
SOURCES = {
    "logo": f"{BASE}/2024/09/logo.png",
    "logo-white": f"{BASE}/2024/09/w_logo.png",
    "hero-fleet": PROJECT / "bg-3.png",
    "hero-fuel": f"{BASE}/2019/02/p2-1.jpg",
    "hero-driver": f"{BASE}/2019/02/row-background-1.jpg",
    "hero-mobile": f"{BASE}/2019/02/br3.png",
    "portal": f"{BASE}/2024/09/Afro-portal.png",
    "fleet-trucks": f"{BASE}/2024/09/fleetmgt_cover.png",
    "car-hire": f"{BASE}/2019/03/gallery2.jpg",
    "recovery": f"{BASE}/2019/03/truck-mechanic.jpg",
    "product-afro-125": f"{BASE}/2024/09/800px-AFRO-125_INT.png",
    "product-afro-230": f"{BASE}/2024/09/800px-AFRO-230.png",
    "product-afro-965": f"{BASE}/2024/09/AFRO-965.png",
    "product-afro-920": f"{BASE}/2024/09/AFRO-920-web.png",
    "product-afrosat": f"{BASE}/2024/09/AFRO-SAT-1.png",
}

# Images that stay transparent and untouched.
TRANSPARENT = {"logo", "logo-white", "product-afro-125", "product-afro-965", "product-afrosat"}

# Catalogue photography: the PNG source is converted to a white-backed WebP.
PRODUCTS = ["product-afro-125", "product-afro-230", "product-afro-965",
            "product-afro-920", "product-afrosat"]

# Crop window (left, top, right, bottom) as fractions, used to remove baked-in
# logo text from the hero artwork. The wordmark sits across the middle band of
# the artwork, so the top strip is kept and the rest is rebuilt from the
# cleaner lower region.
CROPS = {
    "hero-fleet": (0.0, 0.0, 1.0, 0.34),
    # The car is framed head-on in the middle of the frame; keep the crop
    # centred on it so the card shows the bonnet and the headlamp.
    "car-hire": (0.06, 0.16, 0.86, 0.94),
    # The truck cab and the mechanic sit in the left half of the shot.
    "recovery": (0.02, 0.04, 0.72, 0.98),
}


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def load(name, source):
    if isinstance(source, Path):
        return Image.open(source)
    CACHE.mkdir(parents=True, exist_ok=True)
    cached = CACHE / Path(source).name
    if not cached.is_file():
        cached.write_bytes(fetch(source))
    return Image.open(cached)


def save_jpeg(image, name, quality=78, width=None):
    out = image.convert("RGB")
    if width and out.width > width:
        height = round(out.height * width / out.width)
        out = out.resize((width, height), Image.LANCZOS)
    out.save(ASSETS / f"{name}.jpg", "JPEG", quality=quality, optimize=True, progressive=True)
    return out.size


def save_png(image, name, width=None):
    out = image
    if width and out.width > width:
        height = round(out.height * width / out.width)
        out = out.resize((width, height), Image.LANCZOS)
    out.save(ASSETS / f"{name}.png", "PNG", optimize=True)
    return out.size


def trim_transparency(name):
    """Crop the transparent margin around a logo so it renders at full size."""
    path = ASSETS / f"{name}.png"
    if not path.is_file():
        return None
    with Image.open(path) as image:
        rgba = image.convert("RGBA")
        box = rgba.split()[3].getbbox()
        if not box:
            return None
        cropped = rgba.crop(box)
        width, height = cropped.size
        pad = int(width * 0.02)
        out = Image.new("RGBA", (width + pad * 2, height + pad * 2), (255, 255, 255, 0))
        out.paste(cropped, (pad, pad), cropped)
        if out.height > 320:
            out = out.resize((round(out.width * 320 / out.height), 320), Image.LANCZOS)
        out.save(path, "PNG", optimize=True)
        return out.size


# Geometry of the source logo sheet (assets/logo.png, 927x320 after trimming).
# The green wordmark reads AFROTRACK with the "O" replaced by a red outline of
# Africa containing a yellow location pin. The letters sit on a cap band with
# the top edge at y=88 and the baseline at y=184.
WORD_CAP_TOP = 88
WORD_BASELINE = 184
# The map glyph spans the "O" slot and bleeds above and below the cap band.
MARK_BOX = (170, 10, 460, 308)
# The pin sits inside the map outline.
PIN_BOX = (290, 84, 372, 186)
# The wordmark is split by the map into two runs: AFR | TRACK.
WORD_LEFT_END = 283
WORD_RIGHT_START = 452


def _draw_o_glyph():
    """Redraw the "O" that the source logo replaces with the map emblem.

    The letters in the wordmark are flat bars with chamfered corners, so the
    O is a closed ring of the same construction: a chamfered outer rectangle
    with a chamfered counter cut out of it.
    """
    from PIL import ImageDraw

    width, height = 89, 88
    stroke = 15
    chamfer = 9
    glyph = Image.new("RGBA", (width, height), (255, 255, 255, 0))
    draw = ImageDraw.Draw(glyph)
    draw.polygon([
        (chamfer, 0), (width - 1 - chamfer, 0), (width - 1, chamfer),
        (width - 1, height - 1 - chamfer), (width - 1 - chamfer, height - 1),
        (chamfer, height - 1), (0, height - 1 - chamfer), (0, chamfer),
    ], fill=(13, 118, 60, 255))
    inner = (stroke, stroke, width - 1 - stroke, height - 1 - stroke)
    draw.polygon([
        (inner[0] + chamfer, inner[1]), (inner[2] - chamfer, inner[1]),
        (inner[2], inner[1] + chamfer), (inner[2], inner[3] - chamfer),
        (inner[2] - chamfer, inner[3]), (inner[0] + chamfer, inner[3]),
        (inner[0], inner[3] - chamfer), (inner[0], inner[1] + chamfer),
    ], fill=(255, 255, 255, 0))
    return glyph


def build_logo_lockup():
    """Turn the wide source logo sheet into a usable header lockup.

    The downloaded logo is a 927x320 sheet: a green wordmark reading AFROTRACK
    with the "O" replaced by a red outline of Africa containing a yellow
    location pin, plus a tagline underneath. The map is drawn over the
    wordmark rather than beside it, so the sheet has to be cropped rather
    than split into a separate mark and word.

    The header needs the lockup to stay legible on the dark hero, so this
    produces:

      logo-lockup.png        the wordmark with the map glyph, in brand colours
      logo-lockup-white.png  white knockout of the same, for the dark hero
      logo-mark.png          the map glyph alone, used as the favicon source
    """
    source = ASSETS / "logo.png"
    if not source.is_file():
        return []
    report = []

    with Image.open(source) as image:
        sheet = image.convert("RGBA")
    alpha = sheet.split()[3]
    box = alpha.getbbox()
    if not box:
        return []
    sheet = sheet.crop(box)
    width, height = sheet.size
    src_px = sheet.load()

    def red_at(x, y):
        r, g, b, a = src_px[x, y]
        return a > 40 and r > 110 and g < 95 and b < 95

    def pin_at(x, y):
        r, g, b, a = src_px[x, y]
        return a > 40 and r > 185 and 120 < g < 215 and b < 110

    # The wordmark band. The letters run from y=76 to the baseline at y=184,
    # and the map glyph bleeds above and below that band. The tagline sits
    # below y=185 and is cropped away: it is illegible at header size.
    lockup = sheet.crop((0, 0, width, 185))
    lbox = lockup.split()[3].getbbox()
    if not lbox:
        return []
    lockup = lockup.crop(lbox)
    # Trim the vertical overhang so the glyph sits tight in its box.
    lbox = lockup.split()[3].getbbox()
    if lbox:
        lockup = lockup.crop(lbox)
    lockup.save(ASSETS / "logo-lockup.png", "PNG", optimize=True)
    report.append(f"logo-lockup.png {lockup.size}")

    # White knockout for the dark hero and the dark footer. The antialiased
    # alpha is kept so the edges stay smooth.
    white = lockup.convert("RGBA")
    pixels = white.load()
    for y in range(white.height):
        for x in range(white.width):
            r, g, b, a = pixels[x, y]
            if a:
                pixels[x, y] = (255, 255, 255, a)
    white.save(ASSETS / "logo-lockup-white.png", "PNG", optimize=True)
    report.append(f"logo-lockup-white.png {white.size}")

    # The map glyph alone, for the favicon and the social preview.
    mark = Image.new("RGBA", (width, height), (255, 255, 255, 0))
    mark_px = mark.load()
    for x in range(width):
        for y in range(height):
            if red_at(x, y) or pin_at(x, y):
                mark_px[x, y] = src_px[x, y]
    mbox = mark.split()[3].getbbox()
    if not mbox:
        return []
    mark = mark.crop(mbox)
    side = int(max(mark.size) * 1.04)
    canvas = Image.new("RGBA", (side, side), (255, 255, 255, 0))
    canvas.paste(mark, ((side - mark.width) // 2, (side - mark.height) // 2), mark)
    canvas = canvas.resize((512, 512), Image.LANCZOS)
    canvas.save(ASSETS / "logo-mark.png", "PNG", optimize=True)
    report.append(f"logo-mark.png {canvas.size}")

    white_mark = canvas.convert("RGBA")
    pixels = white_mark.load()
    for y in range(white_mark.height):
        for x in range(white_mark.width):
            r, g, b, a = pixels[x, y]
            if a:
                pixels[x, y] = (255, 255, 255, a)
    white_mark.save(ASSETS / "logo-mark-white.png", "PNG", optimize=True)
    report.append(f"logo-mark-white.png {white_mark.size}")
    return report


def build():
    ASSETS.mkdir(parents=True, exist_ok=True)
    report = []
    for name, source in SOURCES.items():
        image = load(name, source)
        crop = CROPS.get(name)
        if crop:
            left, top, right, bottom = crop
            width, height = image.size
            image = image.crop((int(left * width), int(top * height), int(right * width), int(bottom * height)))
        if name in TRANSPARENT:
            size = save_png(image, name, width=1400 if name.startswith("logo") else 900)
            report.append(f"{name}.png {size}")
        else:
            size = save_jpeg(image, name, quality=76, width=1800)
            report.append(f"{name}.jpg {size}")
            image.convert("RGB").save(ASSETS / f"{name}.webp", "WEBP", quality=82, method=6)
            report.append(f"{name}.webp {size}")

    # The logos carry a wide transparent margin that makes them render small.
    for name in ("logo", "logo-white"):
        size = trim_transparency(name)
        if size:
            report.append(f"{name}.png trimmed {size}")

    # Split the source wordmark into a usable mark and wordmark, and knock
    # both out in white for the dark hero and footer.
    report.extend(build_logo_lockup())

    # The catalogue photos are shot on white; trim the surround so the cards
    # read as one consistent set.
    for name in PRODUCTS:
        path = ASSETS / f"{name}.png"
        if not path.is_file():
            path = ASSETS / f"{name}.jpg"
        if not path.is_file():
            continue
        with Image.open(path) as image:
            rgb = image.convert("RGB")
            # Detect the near-white background and crop to the product bounds.
            grey = rgb.convert("L")
            mask = grey.point(lambda p: 0 if p > 242 else 255)
            box = mask.getbbox()
            if box:
                pad = 26
                box = (max(0, box[0] - pad), max(0, box[1] - pad),
                       min(rgb.width, box[2] + pad), min(rgb.height, box[3] + pad))
                cropped = rgb.crop(box)
            else:
                cropped = rgb
            cropped = cropped.resize((720, 720), Image.LANCZOS)
            cropped.save(ASSETS / f"{name}.webp", "WEBP", quality=88, method=6)
            report.append(f"{name}.webp {cropped.size}")

    # The industry cards sit under a dark gradient, so images that are already
    # dim in the source get lifted so they do not read as black rectangles.
    BRIGHTEN = {"recovery": 1.32, "car-hire": 1.12}
    for name, factor in BRIGHTEN.items():
        path = ASSETS / f"{name}.jpg"
        if not path.is_file():
            continue
        with Image.open(path) as image:
            rgb = image.convert("RGB")
        from PIL import ImageEnhance
        lifted = ImageEnhance.Brightness(rgb).enhance(factor)
        lifted = ImageEnhance.Contrast(lifted).enhance(0.94)
        lifted.save(ASSETS / f"{name}.jpg", "JPEG", quality=84, optimize=True, progressive=True)
        lifted.save(ASSETS / f"{name}.webp", "WEBP", quality=84, method=6)
        report.append(f"{name}.webp lifted x{factor}")

    # A simple favicon that matches the brand.
    (ASSETS / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
        '<rect width="64" height="64" rx="14" fill="#0d763c"/>'
        '<path d="M32 14c-9.4 0-17 7.6-17 17 0 12.6 17 25 17 25s17-12.4 17-25c0-9.4-7.6-17-17-17Z" '
        'fill="#f4c020"/>'
        '<circle cx="32" cy="31" r="6" fill="#0a5730"/></svg>',
        encoding="utf-8")
    report.append("favicon.svg")

    return report


if __name__ == "__main__":
    for line in build():
        print(line)
