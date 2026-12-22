"""Build the three static Lockery client-review sites using only the standard library."""
from html import escape
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "site"

# The designed On the Move homepage. It is edited in ../otml-static and copied into
# otml-home/ so that CI, which only has this folder, can build it. Commit otml-home/.
OTML_SOURCE = ROOT.parent / "otml-static"
OTML_HOME = ROOT / "otml-home"
OTML_PHOTOS = [
    "OnTheMove-Laundry-Logo 200.png", "happy staff.jpeg", "curtain job.jpeg",
    "drivers at work.jpeg", "company fleet.jpeg", "delivery to client.jpeg",
    "OTML Vans.jpeg", "happ client.jpg", "delivering client.jpg",
    "small/nvp panel van.jpg", "driver tools.jpeg",
]


def otml_home():
    """Replace the OTML wireframe homepage with the designed one."""
    if (OTML_SOURCE / "home-new.html").is_file():
        for name in ["home-new.html", *(f"otml pics/{photo}" for photo in OTML_PHOTOS)]:
            target = OTML_HOME / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(OTML_SOURCE / name, target)
    shutil.copytree(OTML_HOME / "otml pics", OUT / "otml" / "otml pics", dirs_exist_ok=True)
    html = (OTML_HOME / "home-new.html").read_text(encoding="utf-8")
    html = html.replace('href="home-new.html"', 'href="index.html"')
    html = html.replace('<a href="faq.html">FAQ</a>', '<a href="journey.html">How it works</a>')
    (OUT / "otml" / "index.html").write_text(html, encoding="utf-8")

ACP_UI = ROOT / "acp-ui"


def sync_sources():
    """Copy files edited outside this folder, when present, so CI has them too."""
    for source, target in [
        (ROOT.parent / "design-system" / "index.html", ROOT / "design-system" / "index.html"),
        (ROOT.parent / "landing-preview" / "index.html", ACP_UI / "dashboard.html"),
    ]:
        if source.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
    # The sign-in background is authored as a PNG at the project root. It is
    # re-encoded as a JPEG for the web so the page stays light.
    background = ROOT.parent / "bg-3.png"
    if background.is_file():
        try:
            from PIL import Image
        except ImportError:
            return
        with Image.open(background) as image:
            image.convert("RGB").save(ACP_UI / "bg-3.jpg", "JPEG", quality=82, optimize=True, progressive=True)
    # On the Move Laundry brings its own photo for the sign-in background.
    otml_photo = ROOT.parent / "otml-static" / "otml pics" / "drivers at work.jpeg"
    if otml_photo.is_file():
        try:
            from PIL import Image
        except ImportError:
            return
        with Image.open(otml_photo) as image:
            image.convert("RGB").save(ACP_UI / "bg-otml.jpg", "JPEG", quality=82, optimize=True, progressive=True)


def acp_ui():
    """Replace the ACP wireframes with the designed sign-in screens and dashboard."""
    folder = OUT / "acp"
    login = (ACP_UI / "login.html").read_text(encoding="utf-8")
    for name in ("index.html", "sign-in.html"):
        (folder / name).write_text(login, encoding="utf-8")
    shutil.copyfile(OTML_HOME / "otml pics" / "OnTheMove-Laundry-Logo 200.png", folder / "logo.png")
    for asset in ("afrotrack-logo.png", "afrotrack-logo-white.png", "bg-3.jpg", "bg-otml.jpg"):
        shutil.copyfile(ACP_UI / asset, folder / asset)
    # Each company has its own dashboard, reached from its logo on the sign-in card.
    for name in ("dashboard-afrotrack.html", "dashboard-otml.html"):
        (folder / name).write_text((ACP_UI / name).read_text(encoding="utf-8"), encoding="utf-8")
    html = (ACP_UI / "dashboard.html").read_text(encoding="utf-8")
    for old, new in [
        ("../otml-static/otml%20pics/OnTheMove-Laundry-Logo%20200.png", "logo.png"),
        ("../afrotrack-static/index.html", "../afro/index.html"),
        ("../otml-static/index.html", "../otml/index.html"),
        ('<span class="who">Signed in as staff member</span>', '<a class="who" href="sign-in.html#signedout">Sign out</a>'),
        # On the acp hostname the other sites are not under the same root.
        ("</body>", '<script>if(location.hostname.startsWith("acp."))document.querySelectorAll(".site").forEach(a=>a.href=a.getAttribute("href").includes("afro")?"https://afro.afrotrack.co.za/":"https://otml.afrotrack.co.za/")</script></body>'),
    ]:
        html = html.replace(old, new)
    (folder / "dashboard.html").write_text(html, encoding="utf-8")


# Each page has a title, purpose and proposed content sections.
SITES = {
    "afro": {
        "name": "Afrotrack",
        "intro": "Fleet tracking, fuel management and security for fleet operators.",
        "pages": {
            "index": ("Home", "Introduce the fleet package and guide visitors to a demo or quote.", [
                ("Fleet package", "Tracking, fuel management and security in one overview."),
                ("How it works", "Show the journey from vehicle data to alerts and reporting."),
                ("Next steps", "Book a demo, request a quote or visit customer support.")]),
            "solutions": ("Solutions", "Explain the problems each solution addresses.", [
                ("GPS tracking", "Location, trip history and geofencing."),
                ("Fuel management", "Fuel readings, refill and exception reporting."),
                ("Fleet security", "Alerts, monitoring and safe response procedures.")]),
            "industries": ("Industries", "Help buyers find relevant use cases.", [
                ("Logistics and courier", "Visibility across delivery fleets."),
                ("Rental and ride-hailing", "Vehicle utilisation and operational oversight."),
                ("Construction and insurance", "Equipment visibility and risk reporting.")]),
            "products": ("Products", "Present verified hardware specifications and datasheets.", [
                ("Tracker catalogue", "Afro 125, 230, 920, AfroSAT Duo and 965. Specifications require approval."),
                ("Product finder", "Choose asset type and required features to compare options.")]),
            "pricing": ("Pricing", "Explain packages or request a tailored estimate.", [
                ("Package comparison", "Publish approved prices and inclusions when available."),
                ("Fleet quote", "Collect fleet size, needs and region in the next phase.")]),
            "about": ("About", "Build confidence with verified company information.", [
                ("Company story", "History, regional presence and service approach."),
                ("Customer stories", "Publish approved testimonials and logos with permission.")]),
            "support": ("Support", "Direct existing customers to help.", [
                ("Customer portal", "Add the verified existing portal and app links."),
                ("Help centre", "Installation guidance, FAQs and WhatsApp contact.")]),
            "quote": ("Request a quote", "Preview the guided sales enquiry.", [
                ("Fleet", "Vehicle types and fleet size."),
                ("Requirements", "Tracking, fuel, security and country or installation site."),
                ("Contact", "Name, company and preferred contact method. Submission is planned.")]),
        },
    },
    "otml": {
        "name": "On the Move Laundry",
        "intro": "Laundry care with convenient collection and delivery.",
        "pages": {
            "index": ("Home", "Explain the service promise and make pickup enquiries easy.", [
                ("Our services", "Wash and fold, wash and iron, dry cleaning and garment care."),
                ("How it works", "Book, arrange collection, receive quality-checked laundry."),
                ("Book a pickup", "Preview the planned booking journey.")]),
            "services": ("Services", "Help customers choose an appropriate service.", [
                ("Residential", "Wash and fold, wash and iron, or ironing only."),
                ("Specialist care", "Dry cleaning and delicate garments, subject to service confirmation."),
                ("Commercial enquiries", "Hospitality, corporate and uniform services. Confirm availability.")]),
            "pricing": ("Pricing", "Show approved prices and pricing units.", [
                ("Service rates", "Rates, minimum orders and collection fees await approval."),
                ("Commercial work", "Request a tailored quote for recurring needs.")]),
            "booking": ("Book a pickup", "Preview the future customer booking form.", [
                ("Service", "Select service and describe items."),
                ("Collection", "Enter contact details, address and preferred pickup slot."),
                ("Delivery", "Choose a preferred return window and review the estimate."),
                ("Confirmation", "Receive a job reference after the booking service is connected.")]),
            "journey": ("How it works", "Explain the customer journey and quality checks.", [
                ("Collection and intake", "Confirm items and create a unique job ID."),
                ("Cleaning and quality", "Process items, inspect and resolve issues before release."),
                ("Delivery and feedback", "Confirm handover, record payment status and request feedback.")]),
            "about": ("About", "Introduce the business and its service standards.", [
                ("Our promise", "Professional service, on-time delivery and happy customers."),
                ("Our standards", "Care, delivery, improvement and sustainable growth.")]),
            "contact": ("Contact", "Provide approved support channels and service areas.", [
                ("Email", "info@otml.co.za, subject to confirmation."),
                ("Service area", "Confirm pickup coverage, contact number and operating hours.")]),
        },
    },
    "acp": {
        "name": "ACP · Shared administration",
        "intro": "A proposed workspace for authorised Afrotrack and OTML staff.",
        "pages": {
            "index": ("Overview", "Preview a single sign-in and business switcher.", [
                ("Business switcher", "Choose Afrotrack or On the Move Laundry according to staff permissions."),
                ("Afrotrack workspace", "Leads, quotes, installations and follow-ups."),
                ("OTML workspace", "Bookings, job tracking, production, dispatch and payments.")]),
            "sign-in": ("Sign in", "Preview the future staff sign-in screen.", [
                ("Staff access", "Email, password and multi-factor authentication are planned."),
                ("Permissions", "Access is limited to assigned businesses and roles.")]),
            "afro-workspace": ("Afrotrack workspace", "Preview the sales pipeline.", [
                ("Lead pipeline", "New lead → Contacted → Quoted → Install booked → Active client."),
                ("Quote details", "Fleet size, features, region, owner and next follow-up."),
                ("Installations", "Available slots, assigned team and appointment status.")]),
            "otml-workspace": ("OTML workspace", "Preview the laundry operations overview.", [
                ("Job board", "Each request receives a unique job ID and an accountable owner."),
                ("Production", "Track intake, cleaning, quality checks and ready-for-delivery status."),
                ("Dispatch", "Plan collections and deliveries and record handover.")]),
            "jobs": ("Job details", "Preview the proposed job record.", [
                ("Intake", "Customer, service, item count, collection and delivery windows."),
                ("Stage history", "Record stage, timestamp, owner and quality exceptions."),
                ("Payment and incidents", "Track payment status and escalate issues for resolution.")]),
            "reports": ("Reports", "Preview management reporting.", [
                ("Afrotrack", "Lead conversion, pending quotes and scheduled installations."),
                ("OTML", "Collections, turnaround, delivery success, quality checks and incidents."),
                ("Access and audit", "Show only authorised business data and record significant changes.")]),
        },
    },
}

def page(site, slug, title, purpose, sections):
    nav = "".join(f'<li><a {"aria-current=page " if key == slug else ""}href="{key}.html">{escape(data[0])}</a></li>'
                  for key, data in site["pages"].items())
    cards = "".join(f"<section><h2>{escape(h)}</h2><p>{escape(t)}</p></section>" for h, t in sections)
    links = "".join(f'<li><a href="{key}.html">{escape(data[0])}</a> — {escape(data[1])}</li>'
                    for key, data in site["pages"].items())
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | {escape(site["name"])}</title><link rel="stylesheet" href="style.css"></head>
<body><header><p class="label">Lockery · Client review · Draft content structure</p>
<p class="brand">{escape(site["name"])}</p><nav aria-label="Pages"><ul>{nav}<li><a href="sitemap.html">Sitemap</a></li></ul></nav></header>
<main><h1>{escape(title)}</h1><p>{escape(purpose)}</p>{cards}</main>
<footer>Review preview · No live submissions or authentication</footer></body></html>'''

def build():
    sync_sources()
    css = """body{font:16px/1.55 system-ui,sans-serif;color:#202523;background:#fff;margin:0}header,main,footer{max-width:960px;margin:auto;padding:20px}header{border-bottom:1px solid #bbb}footer{border-top:1px solid #bbb;color:#555}.label{font-size:13px;color:#555}.brand{font-size:24px;font-weight:700}nav ul{display:flex;flex-wrap:wrap;gap:8px 18px;list-style:none;padding:0}a{color:#145c46}a[aria-current]{font-weight:700;text-decoration-thickness:3px}section{border:1px solid #ccc;padding:12px 18px;margin:14px 0}h1,h2{line-height:1.2}h2{font-size:20px}a:focus-visible{outline:3px solid #2463bd;outline-offset:3px}"""
    for key, site in SITES.items():
        folder = OUT / key
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "style.css").write_text(css, encoding="utf-8")
        for slug, (title, purpose, sections) in site["pages"].items():
            (folder / f"{slug}.html").write_text(page(site, slug, title, purpose, sections), encoding="utf-8")
        links = "".join(f'<li><a href="{slug}.html">{escape(data[0])}</a> — {escape(data[1])}</li>'
                        for slug, data in site["pages"].items())
        sitemap = page(site, "sitemap", "Sitemap", "Proposed page hierarchy for approval.", [])
        (folder / "sitemap.html").write_text(sitemap.replace("</main>", f"<ul>{links}</ul></main>"), encoding="utf-8")
        guide = folder / "design-system"
        guide.mkdir(exist_ok=True)
        shutil.copyfile(ROOT / "design-system" / "index.html", guide / "index.html")
    otml_home()
    acp_ui()
    links = "".join(f'<li><a href="{key}/index.html">{escape(site["name"])}</a></li>' for key, site in SITES.items())
    (OUT / "index.html").write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Lockery review</title><h1>Lockery client review</h1><ul>{links}</ul></html>', encoding="utf-8")

if __name__ == "__main__":
    build()
