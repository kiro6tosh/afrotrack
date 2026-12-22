"""Page chrome for the Afrotrack site: header, mega menus, footer, page shell.

Kept separate from build.py so the layout can be edited as design work while
the build script stays a plain pipeline.
"""
from html import escape

ARROW = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHEVRON = '<svg class="nav__chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'


def _icon(path, size=20):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>')


# Icon paths used across the site.
ICONS = {
    "pin": '<path d="M12 21s7-5.5 7-11a7 7 0 1 0-14 0c0 5.5 7 11 7 11Z"/><circle cx="12" cy="10" r="2.5"/>',
    "gauge": '<path d="M12 14l4-4"/><path d="M4.5 18a9 9 0 1 1 15 0"/>',
    "shield": '<path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6l7-3Z"/>',
    "fuel": '<path d="M4 21V5a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v16"/><path d="M3 21h12"/><path d="M14 9h3a2 2 0 0 1 2 2v5a1.5 1.5 0 0 0 3 0V9l-3-3"/>',
    "bell": '<path d="M18 9a6 6 0 1 0-12 0c0 5-2 6-2 6h16s-2-1-2-6"/><path d="M10.5 20a2 2 0 0 0 3 0"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "satellite": '<path d="M5 12a7 7 0 0 1 7-7M8 15a4 4 0 0 1 4-4"/><circle cx="12" cy="18" r="2"/><path d="M14 6l4-3 3 3-3 4"/>',
    "route": '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H14a4 4 0 0 0 0-8h-4a4 4 0 0 1 0-8h5.5"/>',
    "check": '<path d="M4 12.5l5 5L20 6.5"/>',
    "phone": '<path d="M21 16.9v2.5a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 1.1 3.7 2 2 0 0 1 3.1 1.5h2.5a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L7 9.3a16 16 0 0 0 6 6l1.2-1.8a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2Z"/>',
    "mail": '<rect x="2.5" y="4.5" width="19" height="15" rx="2"/><path d="M3 6l9 6.5L21 6"/>',
    "building": '<path d="M4 21V5a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v16"/><path d="M15 9h3a2 2 0 0 1 2 2v10"/><path d="M2 21h20"/><path d="M8 7h2M8 11h2M8 15h2"/>',
    "truck": '<path d="M2 6.5A1.5 1.5 0 0 1 3.5 5H14v11H2V6.5Z"/><path d="M14 9h4l4 3.5V16h-8V9Z"/><circle cx="7" cy="18.5" r="2"/><circle cx="17.5" cy="18.5" r="2"/>',
    "hammer": '<path d="M14 4l6 6-3 3-6-6 3-3Z"/><path d="M11 7L3 15v4h4l8-8"/>',
    "key": '<circle cx="8" cy="12" r="4"/><path d="M12 12h9l-1.5 2.5L21 12"/><path d="M17 12v3"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5.2l3.2 2"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "close": '<path d="M6 6l12 12M18 6L6 18"/>',
    "download": '<path d="M12 3v12M7.5 10.5L12 15l4.5-4.5"/><path d="M4 20h16"/>',
    "lock": '<rect x="4.5" y="10" width="15" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.5 2.6 2.5 15 0 18-2.5-3-2.5-15.4 0-18Z"/>',
    "wifi": '<path d="M2.5 8.5a15 15 0 0 1 19 0"/><path d="M6 12.5a10 10 0 0 1 12 0"/><path d="M9.5 16.5a5 5 0 0 1 5 0"/><circle cx="12" cy="20" r="1"/>',
    "camera": '<path d="M3 8.5A1.5 1.5 0 0 1 4.5 7h2.2l1.3-2h8l1.3 2h2.2A1.5 1.5 0 0 1 21 8.5v9A1.5 1.5 0 0 1 19.5 19h-15A1.5 1.5 0 0 1 3 17.5v-9Z"/><circle cx="12" cy="13" r="3.5"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
}


def icon(name, cls=""):
    path = ICONS.get(name, "")
    if not path:
        return ""
    style = f' class="{cls}"' if cls else ""
    return f'<svg{style} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'


NAV = [
    ("index.html", "Home", "home"),
    ("solutions.html", "Solutions", "solutions"),
    ("industries.html", "Industries", "industries"),
    ("products.html", "Catalogue", "products"),
    ("pricing.html", "Pricing", "pricing"),
    ("about.html", "About", "about"),
]

MEGA_SOLUTIONS = [
    ("Fleet Tracking", "Live location, trip history and geofencing.", "solutions.html#tracking", "pin"),
    ("Fuel Management", "Fuel readings, refills and exception reporting.", "solutions.html#fuel", "fuel"),
    ("Fleet Security", "Alerts, monitoring and safe response.", "solutions.html#security", "shield"),
    ("Driver Behaviour", "Scoring, harsh events and coaching.", "solutions.html#driver", "user"),
    ("Remote Immobilisation", "Disable a vehicle the moment it is stolen.", "solutions.html#security", "lock"),
    ("Route & Utilisation", "Route planning and asset utilisation.", "solutions.html#tracking", "route"),
]

MEGA_INDUSTRIES = [
    ("Transport & Logistics", "Visibility across courier and delivery fleets.", "industries.html#logistics", "truck"),
    ("Rental & Car Sharing", "Utilisation, misuse control and handover records.", "industries.html#rental", "key"),
    ("Construction & Plant", "Equipment visibility and site-level risk reporting.", "industries.html#construction", "hammer"),
    ("Insurance", "Evidence, recovery and claim-grade reporting.", "industries.html#insurance", "shield"),
    ("Mining & Agriculture", "Spread-out assets where signal is unreliable.", "industries.html#mining", "globe"),
    ("Government & Utilities", "Public fleets and service vehicles.", "industries.html#public", "building"),
]

MEGA_PRODUCTS = [
    ("Afro 125", "Fuel monitoring with RS232 and RS485.", "products.html#afro-125", "fuel"),
    ("Afro 230", "Compact IP67 tracker for every fleet size.", "products.html#afro-230", "gauge"),
    ("Afro 920", "Bluetooth dual-connectivity tracker.", "products.html#afro-920", "wifi"),
    ("Afro 965", "Rugged low-energy tracker for motorcycles.", "products.html#afro-965", "shield"),
    ("AfroSAT Duo", "Satellite fallback with GSM failover.", "products.html#afrosat", "satellite"),
    ("Compare Models", "Specifications, categories and fitment.", "products.html", "chart"),
]

MEGA_COMPANY = [
    ("About Afrotrack", "Who we are and how we work.", "about.html", "building"),
    ("Support", "Installation, help centre and customer portal.", "support.html", "user"),
    ("Request a Quote", "Tell us about your fleet.", "quote.html", "mail"),
    ("Customer Portal", "Sign in to the live platform.", "/acp/sign-in.html", "lock"),
]


def _mega_items(items):
    out = []
    for name, text, href, ico in items:
        out.append(
            f'<li><a class="mega__item" href="{href}">{icon(ico)}'
            f'<span><strong>{escape(name)}</strong><span>{escape(text)}</span></span></a></li>'
        )
    return "".join(out)


def mega_menu(menu_id, title, columns, modifier=""):
    """A three-column dropdown panel."""
    cols = []
    for index, (col_title, items) in enumerate(columns):
        divider = " mega__divider" if index == 1 else ""
        cols.append(
            f'<div class="mega__column{divider}"><p class="mega__col-title">{escape(col_title)}</p>'
            f'<ul class="mega__list">{_mega_items(items)}</ul></div>'
        )
    return (
        f'<div class="mega{" mega--" + modifier if modifier else ""}" data-mega="{menu_id}">'
        f'<button type="button" class="nav__item mega__trigger" aria-expanded="false" aria-haspopup="true">'
        f'{escape(title)}{CHEVRON}</button>'
        f'<div class="mega__panel" id="mega-{menu_id}">{"".join(cols)}</div></div>'
    )


def header(current="home"):
    """The fixed site header with desktop mega menus and a mobile drawer."""
    nav_links = []
    for href, label, key in NAV:
        mark = ' aria-current="page"' if key == current else ""
        nav_links.append(f'<a class="nav__item" href="{href}"{mark}>{escape(label)}</a>')

    drawer_items = []
    for href, label, key in NAV:
        mark = ' aria-current="page"' if key == current else ""
        drawer_items.append(f'<a class="drawer__link" href="{href}"{mark}>{escape(label)}</a>')

    def drawer_group(label, groups):
        subs = "".join(
            f'<li><a href="{href}">{escape(name)}</a></li>'
            for name, text, href, ico in groups
        )
        return (
            f'<div class="drawer__group"><button type="button" class="drawer__link" '
            f'data-drawer-link aria-expanded="false" aria-controls="drawer-{label.lower()}">'
            f'{escape(label)}{CHEVRON}</button>'
            f'<ul class="drawer__sub" id="drawer-{label.lower()}">{subs}</ul></div>'
        )

    return f'''
<a class="skip" href="#content">Skip to content</a>
<header class="header" data-header>
  <div class="header__inner">
    <a href="index.html" class="header__logo" aria-label="Afrotrack home">
      <img class="header__logo-dark" src="assets/logo-lockup.png" alt="Afrotrack" width="897" height="185" loading="eager">
      <img class="header__logo-light" src="assets/logo-lockup-white.png" alt="" width="897" height="185" loading="eager" aria-hidden="true">
    </a>

    <nav class="nav" aria-label="Main">
      {nav_links[0]}
      {mega_menu("solutions", "Solutions", [("Solutions", MEGA_SOLUTIONS[:3]), ("By outcome", MEGA_SOLUTIONS[3:])])}
      {mega_menu("industries", "Industries", [("Industries", MEGA_INDUSTRIES[:3]), ("More sectors", MEGA_INDUSTRIES[3:])])}
      {mega_menu("products", "Catalogue", [("Trackers", MEGA_PRODUCTS[:3]), ("Specialised", MEGA_PRODUCTS[3:])])}
      {nav_links[4]}
      {nav_links[5]}
      {mega_menu("company", "Company", [("Afrotrack", MEGA_COMPANY[:2]), ("Support", MEGA_COMPANY[2:])], modifier="right")}
    </nav>

    <div class="header__actions">
      <a class="btn btn--green btn--sm" href="quote.html">Request a quote</a>
      <button type="button" class="burger" data-burger aria-expanded="false" aria-label="Open menu" aria-controls="drawer">
        <span></span>
      </button>
    </div>
  </div>
</header>

<div class="drawer" id="drawer" data-drawer>
  <div class="drawer__group"><a class="drawer__link" href="index.html">Home</a></div>
  {drawer_group("Solutions", MEGA_SOLUTIONS)}
  {drawer_group("Industries", MEGA_INDUSTRIES)}
  {drawer_group("Catalogue", MEGA_PRODUCTS)}
  <div class="drawer__group"><a class="drawer__link" href="pricing.html">Pricing</a></div>
  <div class="drawer__group"><a class="drawer__link" href="about.html">About</a></div>
  {drawer_group("Company", MEGA_COMPANY)}
  <a class="btn btn--green btn--block" href="quote.html">Request a quote</a>
</div>'''


FOOTER_COLUMNS = [
    ("Solutions", [("Fleet Tracking", "solutions.html#tracking"), ("Fuel Management", "solutions.html#fuel"),
                   ("Fleet Security", "solutions.html#security"), ("Driver Behaviour", "solutions.html#driver")]),
    ("Industries", [("Transport & Logistics", "industries.html#logistics"), ("Rental & Car Sharing", "industries.html#rental"),
                    ("Construction & Plant", "industries.html#construction"), ("Insurance", "industries.html#insurance")]),
    ("Catalogue", [("Afro 125", "products.html#afro-125"), ("Afro 230", "products.html#afro-230"),
                   ("Afro 920", "products.html#afro-920"), ("AfroSAT Duo", "products.html#afrosat")]),
    ("Company", [("About", "about.html"), ("Support", "support.html"), ("Request a Quote", "quote.html"),
                 ("Customer Portal", "/acp/sign-in.html")]),
]


def footer():
    columns = []
    for heading, links in FOOTER_COLUMNS:
        items = "".join(f'<li><a href="{href}">{escape(label)}</a></li>' for label, href in links)
        columns.append(f'<div><p class="footer__heading">{escape(heading)}</p><ul class="footer__list">{items}</ul></div>')
    return f'''
<footer class="footer">
  <div class="container">
    <div class="footer__top">
      <div>
        <a href="index.html" class="footer__logo" aria-label="Afrotrack home">
          <img src="assets/logo-lockup-white.png" alt="Afrotrack" width="897" height="185" loading="lazy">
        </a>
        <p class="footer__statement">
          Fleet tracking, fuel management and security for operators across South Africa —
          built for vehicles that cannot stop working.
        </p>
        <p class="footer__tagline">Track · Fuel · Secure</p>
      </div>
      {"".join(columns)}
    </div>
    <div class="footer__bottom">
      <p class="mb-0">© <span data-year>2026</span> Afrotrack. All rights reserved.</p>
      <p class="mb-0">Maintained by Amalgamate+ · <a href="sitemap.html">Sitemap</a> · <a href="support.html">Support</a></p>
    </div>
  </div>
</footer>'''


def page_shell(title, description, current, body, extra_head="", extra_class=""):
    """Wrap a page body in the shared chrome."""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | Afrotrack</title>
<meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#0d763c">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap">
<link rel="stylesheet" href="assets/afro.css">
{extra_head}
</head>
<body class="{extra_class}">
{header(current)}
<main id="content">
{body}
</main>
{footer()}
<script src="assets/afro.js" defer></script>
</body>
</html>'''


def crumbs(trail):
    items = []
    for index, (label, href) in enumerate(trail):
        if href and index < len(trail) - 1:
            items.append(f'<li><a href="{href}">{escape(label)}</a></li>')
        else:
            items.append(f'<li aria-current="page">{escape(label)}</li>')
    return f'<ol class="crumbs">{"".join(items)}</ol>'


def page_hero(eyebrow, title, text, trail=(), cta=None):
    trail_html = crumbs(trail) if trail else ""
    action = ""
    if cta:
        href, label = cta
        action = f'<div class="hero__actions mt-3"><a class="btn btn--light" href="{href}">{escape(label)}{ARROW}</a></div>'
    return f'''
<section class="page-hero">
  <div class="container">
    <div class="page-hero__inner">
      {trail_html}
      <p class="eyebrow eyebrow--light">{escape(eyebrow)}</p>
      <h1>{title}</h1>
      <p>{text}</p>
      {action}
    </div>
  </div>
</section>'''
