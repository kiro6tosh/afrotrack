"""The Afrotrack home page."""
from html import escape

from chrome import ARROW, icon

HERO_SLIDES = [
    {
        "image": "assets/hero-fleet.webp",
        "label": "Fleet Management",
        "title_light": "Keep Track of Your Vehicle.",
        "title_strong": "Anytime, Anywhere.",
        "text": "Real-time GPS tracking, fuel management and remote immobilisation — "
                "one platform for every vehicle in your fleet.",
        "cta": ("quote.html", "Request a quote"),
        "alt": "A site supervisor watching tracked delivery vehicles on a tablet",
    },
    {
        "image": "assets/hero-fuel.webp",
        "label": "Fuel Management",
        "title_light": "Stop Fuel Theft.",
        "title_strong": "Cut Fuel Costs.",
        "text": "Tank-level monitoring with instant theft alerts and full consumption "
                "visibility, reconciled against fuel card receipts.",
        "cta": ("solutions.html#fuel", "Explore fuel management"),
        "alt": "Fuel being poured into an engine",
    },
    {
        "image": "assets/hero-driver.webp",
        "label": "Driver Behaviour",
        "title_light": "Safer Driving.",
        "title_strong": "Real Driver Scores.",
        "text": "Harsh braking, speeding and idling captured automatically, so every "
                "driver can be coached on evidence rather than assumption.",
        "cta": ("solutions.html#driver", "See driver scoring"),
        "alt": "A driver checking a navigation phone beside the steering wheel",
    },
]

POINTS = [
    ("01", "We solve cost accountability",
     "Fuel, maintenance and misuse are tracked and attributed, not merely displayed. "
     "Built for decisions, not for dashboards nobody reads."),
    ("02", "We improve fleet efficiency",
     "See where every vehicle is, how it is being used, and where time and money are "
     "being lost — from a single platform."),
    ("03", "We build for how you actually operate",
     "Our trackers are installed and configured for your fleet, your routes and your "
     "vehicles, not the other way around."),
    ("04", "We are a team you can actually reach",
     "No ticket queues and no call centres. You speak directly to the people who "
     "know your fleet and your vehicles."),
]

INDUSTRIES = [
    ("Logistics & Courier", "Fleet visibility, fuel control and driver safety for "
     "freight, courier and last-mile operations running on tight margins.",
     "assets/fleet-trucks.webp", "industries.html#logistics"),
    ("Rental & Car Sharing", "Utilisation, misuse control and clean handover records "
     "across every vehicle in the pool.", "assets/car-hire.webp", "industries.html#rental"),
    ("Construction & Plant", "Track heavy equipment, monitor on-site fuel use and "
     "geofence restricted zones.", "assets/hero-fuel.webp", "industries.html#construction"),
    ("Insurance & Recovery", "Evidence-grade reporting, faster recovery and fewer "
     "disputed claims.", "assets/recovery.webp", "industries.html#insurance"),
]

STATS = [
    ("24/7", "Live monitoring"),
    ("5–10 min", "Position updates"),
    ("IP67", "Weather sealed"),
    ("1 pt", "Accuracy claim"),
]

STORY_FEATURES = [
    ("Fuel readings & refills", "fuel"),
    ("Theft alerts", "bell"),
    ("Cost per trip", "chart"),
    ("Card reconciliation", "gauge"),
]

QUOTES = [
    ("Our fuel losses dropped within the first month. The difference is that Afrotrack "
     "shows us where the fuel goes, not just how much we bought.",
     "JJ", "Fleet Manager", "Regional courier operator"),
    ("Recovery is the difference. We recovered a bakkie inside forty minutes because "
     "the movement alerts gave us the exact route.",
     "RM", "Operations Lead", "Construction group"),
    ("The installation was clean and the handover report was ready before the vehicles "
     "went out. That is rarer than it should be.",
     "SK", "Transport Manager", "Rental and car sharing"),
]

def hero():
    slides = []
    tabs = []
    for index, slide in enumerate(HERO_SLIDES):
        active = " is-active" if index == 0 else ""
        slides.append(f'''
      <div class="hero__slide{active}">
        <div class="hero__media"><img class="hero__img" src="{slide["image"]}" alt="{escape(slide["alt"])}" loading="{'eager' if index == 0 else 'lazy'}"></div>
        <div class="hero__shade"></div>
      </div>''')
        tabs.append(
            f'<button type="button" class="hero__tab{" is-active" if index == 0 else ""}" '
            f'role="tab" aria-selected="{"true" if index == 0 else "false"}">{escape(slide["label"])}</button>'
        )

    first = HERO_SLIDES[0]
    return f'''
<section class="hero" data-hero aria-roledescription="carousel" aria-label="Afrotrack solutions">
  <div class="hero__slides">{"".join(slides)}</div>
  <div class="hero__inner">
    <div class="hero__content">
      <p class="eyebrow eyebrow--light">{escape(first["label"])}</p>
      <h1 class="hero__title">
        <span class="tt-light">{escape(first["title_light"])}</span>
        <span class="tt-strong">{escape(first["title_strong"])}</span>
      </h1>
      <p class="hero__text">{escape(first["text"])}</p>
      <div class="hero__actions">
        <a class="btn btn--light" href="{first["cta"][0]}">{escape(first["cta"][1])}{ARROW}</a>
        <a class="link link--light" href="products.html">Browse the catalogue</a>
      </div>
    </div>
  </div>

  <div class="hero__bar">
    <div class="hero__bar-inner">
      <div class="hero__tabs" role="tablist" aria-label="Featured solutions">
        {"".join(tabs)}
      </div>
      <div class="hero__arrows">
        <span class="hero__count"><b data-hero-count>01</b> / {len(HERO_SLIDES):02d}</span>
        <button type="button" class="hero__arrow" data-hero-prev aria-label="Previous slide">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M11 18l-6-6 6-6"/></svg>
        </button>
        <button type="button" class="hero__arrow" data-hero-next aria-label="Next slide">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
        </button>
      </div>
    </div>
  </div>
</section>'''


def marquee():
    items = ["GPS Tracking", "Fuel Management", "Remote Immobilisation", "Geofencing",
             "Driver Scoring", "Route Planning", "Reports & Dashboards", "API Integration"]
    group = "".join(f'<li class="marquee__item">{escape(item)}</li>' for item in items)
    return f'''
<div class="marquee" aria-hidden="true">
  <div class="marquee__track">
    <ul class="marquee__group">{group}</ul>
    <ul class="marquee__group">{group}</ul>
  </div>
</div>'''


def points_section():
    items = "".join(f'''
      <article class="point reveal" style="--d:{index}">
        <span class="point__num">{number}</span>
        <h3 class="point__title">{escape(title)}</h3>
        <p class="point__text">{escape(text)}</p>
      </article>''' for index, (number, title, text) in enumerate(POINTS))
    return f'''
<section class="section">
  <div class="container">
    <div class="split-head">
      <div>
        <p class="eyebrow">Why Afrotrack</p>
        <h2><span class="tt-light">Built for Businesses</span> <span class="tt-strong">That Move.</span></h2>
      </div>
      <p class="lead">From the yard to the last mile, our connected solutions give you the
        visibility, control and speed to operate at scale — without adding another screen
        for your team to watch.</p>
    </div>
    <div class="points">{items}</div>
  </div>
</section>'''


def stats_section():
    items = "".join(
        f'<div class="stat reveal" style="--d:{index}"><span class="stat__num">{escape(number)}</span>'
        f'<span class="stat__label">{escape(label)}</span></div>'
        for index, (number, label) in enumerate(STATS)
    )
    return f'''
<section class="section--s section--paper">
  <div class="container">
    <div class="stats">{items}</div>
  </div>
</section>'''


def industries_section():
    cards = "".join(f'''
      <a class="industry reveal reveal--image" href="{href}" style="--d:{index}">
        <div class="industry__media"><img class="industry__img" src="{image}" alt="{escape(name)}" loading="lazy"></div>
        <div class="industry__body">
          <h3 class="industry__name">{escape(name)}</h3>
          <p class="industry__text">{escape(text)}</p>
          <span class="industry__more">Explore {escape(name)}{ARROW}</span>
        </div>
      </a>''' for index, (name, text, image, href) in enumerate(INDUSTRIES))
    return f'''
<section class="section">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Industries we serve</p>
      <h2><span class="tt-light">Solutions Shaped</span> <span class="tt-strong">by Sector.</span></h2>
      <p class="lead">We build the visibility layer to address specific industrial
        requirements — from the warehouse to the depot, from the field to the factory floor.</p>
    </div>
    <div class="grid grid--4">{cards}</div>
  </div>
</section>'''


def story_section():
    features = "".join(
        f'<div class="mini-features__item"><h4 class="mini-features__title">{icon(ico)}'
        f'<span>{escape(label)}</span></h4></div>' for label, ico in STORY_FEATURES
    )
    return f'''
<section class="section section--paper">
  <div class="container">
    <div class="story">
      <div class="story__media reveal reveal--image">
        <img src="assets/hero-fuel.webp" alt="Fuel being poured into an engine" loading="lazy">
        <span class="story__tag">Cost Control</span>
      </div>
      <div>
        <p class="eyebrow reveal">Cost Control</p>
        <h2 class="reveal" style="--d:1"><span class="tt-light">Fuel Monitoring &amp;</span>
          <span class="tt-strong">Theft Prevention.</span></h2>
        <p class="lead reveal" style="--d:2">Real-time fuel level tracking with instant theft
          alerts and full consumption visibility. Know the moment fuel is siphoned, or when
          usage does not match the trip.</p>
        <div class="mini-features reveal" style="--d:3">{features}</div>
        <p class="mt-3 reveal" style="--d:4"><a class="link link--green" href="solutions.html#fuel">Explore fuel management</a></p>
      </div>
    </div>
  </div>
</section>'''


def quotes_section():
    cards = "".join(f'''
      <figure class="quote reveal" style="--d:{index}">
        <span class="quote__mark" aria-hidden="true">&ldquo;</span>
        <blockquote class="quote__text">{escape(text)}</blockquote>
        <figcaption class="quote__foot">
          <span class="quote__avatar" aria-hidden="true">{escape(initials)}</span>
          <span>
            <span class="quote__name">{escape(role)}</span>
            <span class="quote__role">{escape(company)}</span>
          </span>
        </figcaption>
      </figure>''' for index, (text, initials, role, company) in enumerate(QUOTES))
    return f'''
<section class="section">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">What our clients say</p>
      <h2><span class="tt-light">Trusted Across</span> <span class="tt-strong">South Africa.</span></h2>
    </div>
    <div class="quotes">{cards}</div>
  </div>
</section>'''


def cta_section():
    return '''
<section class="section--s cta-band">
  <div class="cta-band__bg"><img src="assets/hero-fleet.webp" alt="" aria-hidden="true" loading="lazy"></div>
  <div class="container">
    <div class="cta-band__inner">
      <div>
        <p class="eyebrow eyebrow--light">Get started</p>
        <h2 class="cta-band__title"><span class="tt-light">Ready to Take Control</span>
          <span class="tt-strong">of Your Fleet?</span></h2>
        <p class="cta-band__text">Schedule a personalised demo and see exactly how Afrotrack
          fits the way your business already operates.</p>
      </div>
      <div class="cta-band__actions">
        <a class="btn btn--light" href="quote.html">Request a quote<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        <a class="btn btn--ghost-light" href="products.html">Browse trackers</a>
      </div>
    </div>
  </div>
</section>'''
