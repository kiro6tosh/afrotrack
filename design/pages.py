"""The remaining Afrotrack pages: solutions, industries, pricing, about,
support and the quote request."""
from html import escape

from chrome import ARROW, icon, page_hero

SOLUTIONS = [
    ("tracking", "Fleet Tracking", "pin",
     "See every vehicle, every movement, as it happens.",
     "Live positions, trip history, stop sequences and geofencing — accurate enough to "
     "settle an argument and simple enough to check on your phone in a loading bay.",
     ["Live GPS position updates", "Trip and stop history", "Geofence entry and exit alerts",
      "Real-time vehicle status", "Route and utilisation reporting", "REST API integration"]),
    ("fuel", "Fuel Management", "fuel",
     "Know exactly where the fuel goes.",
     "Tank-level monitoring, consumption records and theft alerts, reconciled against fuel "
     "card receipts so the numbers reconcile at the end of the month.",
     ["Tank-level fuel readings", "Instant theft alerts", "Refill event capture",
      "Cost per vehicle and per trip", "Fuel card reconciliation", "Exception reporting"]),
    ("security", "Fleet Security", "shield",
     "Recover faster. Protect what you own.",
     "Movement alerts, after-hours detection and remote immobilisation, backed by a team "
     "that coordinates recovery on your behalf.",
     ["Remote engine immobilisation", "Theft and movement alerts", "After-hours detection",
      "Tamper and unplug detection", "Recovery coordination", "Insurance-ready evidence"]),
    ("driver", "Driver Behaviour", "user",
     "Turn driving into a score you can improve.",
     "Automatic detection of harsh braking, speeding, idling and distraction, with plain "
     "coaching your drivers can act on.",
     ["Real-time driver scoring", "Harsh event detection", "Idling and speeding reports",
      "Trip-by-trip breakdowns", "Driver leaderboards", "Coaching and policy tools"]),
]

INDUSTRY_TABS = [
    ("logistics", "Transport & Logistics",
     "Cross-border freight and last-mile delivery running on tight margins — full visibility "
     "from depot to final delivery, wherever the border is.",
     ["Fuel cost control", "Driver performance", "Route efficiency"]),
    ("rental", "Rental & Car Sharing",
     "Utilisation and misuse control across every vehicle in the pool, with handover records "
     "that stand up when a customer disputes a charge.",
     ["Pool utilisation", "Misuse alerts", "Handover evidence"]),
    ("construction", "Construction & Plant",
     "Track heavy equipment and site vehicles, control fuel use and enforce restricted zones, "
     "even where connectivity is limited.",
     ["Plant and equipment", "Site geofencing", "Fuel on site"]),
    ("insurance", "Insurance",
     "Evidence-grade reporting, faster recovery and fewer disputed claims, with a history of "
     "every movement a vehicle made.",
     ["Movement history", "Recovery evidence", "Claim documentation"]),
]

PLANS = [
    ("Essential", "Single vehicles and small fleets up to ten.", "R 129", "per vehicle / month",
     ["Live GPS tracking", "Trip history and reports", "Speeding and idling alerts",
      "Standard geofencing", "Customer portal access", "Email support"], False),
    ("Professional", "Growing fleets that need fuel control and recovery.", "R 219", "per vehicle / month",
     ["Everything in Essential", "Fuel monitoring and theft alerts", "Remote immobilisation",
      "Driver scoring and coaching", "Advanced geofencing", "Priority support",
      "API integration"], True),
    ("Enterprise", "Multi-depot operations and specialised assets.", "Contact us", "tailored per fleet",
     ["Everything in Professional", "Satellite coverage options", "Custom reports and dashboards",
      "Dedicated account manager", "On-site installation", "Fleet data migration",
      "Custom integrations"], False),
]

FAQS = [
    ("How long does installation take?",
     "Most vehicles are fitted in under an hour. Our technicians come to your premises, fit the "
     "tracker, link it to your account and walk your team through the portal before they leave."),
    ("Do I need a SIM card?",
     "No. Data and the airtime are included in your subscription, and the tracker is configured "
     "before it is installed, so there is nothing for you to set up."),
    ("What happens if a vehicle is stolen?",
     "You get a movement alert immediately, we coordinate recovery with the relevant authorities, "
     "and on Professional and Enterprise plans the vehicle can be immobilised remotely."),
    ("Can I integrate Afrotrack with my own systems?",
     "Yes. A REST API is included on Professional and Enterprise plans, with documentation and "
     "support from our engineers."),
    ("Is the data mine-safe?",
     "Data is hosted on South African infrastructure, and reporting follows the POPIA and "
     "relevant occupational health and safety requirements."),
]


def solutions():
    blocks = []
    for index, (anchor, name, ico, title, text, features) in enumerate(SOLUTIONS):
        feature_html = "".join(
            f'<div class="mini-features__item"><h4 class="mini-features__title">{icon("check")}'
            f'<span>{escape(feature)}</span></h4></div>' for feature in features
        )
        reverse = " story--reverse" if index % 2 else ""
        image = ["assets/hero-driver.webp", "assets/hero-fuel.webp",
                 "assets/hero-fleet.webp", "assets/portal.webp"][index]
        blocks.append(f'''
<section class="section{" section--paper" if index % 2 else ""}" id="{anchor}">
  <div class="container">
    <div class="story{reverse}">
      <div class="story__media reveal reveal--image">
        <img src="{image}" alt="{escape(name)}" loading="lazy">
      </div>
      <div>
        <p class="eyebrow reveal">{escape(name)}</p>
        <h2 class="reveal" style="--d:1">{title}</h2>
        <p class="lead reveal" style="--d:2">{escape(text)}</p>
        <div class="mini-features reveal" style="--d:3">{feature_html}</div>
        <p class="mt-3 reveal" style="--d:4"><a class="btn btn--green" href="quote.html">Talk to us about {escape(name)}{ARROW}</a></p>
      </div>
    </div>
  </div>
</section>''')

    return page_hero(
        "Solutions",
        '<span class="tt-light">One Platform.</span> <span class="tt-strong">Every Answer.</span>',
        "Tracking, fuel, security and driver behaviour are not separate products. They are four "
        "views of the same fleet — and they work better together.",
        [("Home", "index.html"), ("Solutions", None)],
        ("quote.html", "Request a quote"),
    ) + "".join(blocks)


def industries():
    tabs = []
    panels = []
    for index, (anchor, name, text, features) in enumerate(INDUSTRY_TABS):
        feature_html = "".join(
            f'<li>{icon("check")}<span>{escape(feature)}</span></li>' for feature in features
        )
        selected = "true" if index == 0 else "false"
        active = " is-active" if index == 0 else ""
        tabs.append(
            f'<li><button type="button" class="tabs__btn" role="tab" id="tab-{anchor}" '
            f'aria-controls="panel-{anchor}" aria-selected="{selected}" tabindex="{0 if index == 0 else -1}">'
            f'<span class="tabs__num">{index + 1:02d}</span><span class="tabs__text">{escape(name)}</span></button></li>'
        )
        panels.append(f'''
        <div class="tabs__panel{active}" role="tabpanel" id="panel-{anchor}" aria-labelledby="tab-{anchor}">
          <h3>{escape(name)}</h3>
          <p class="lead">{escape(text)}</p>
          <ul class="plan__list mt-3">{feature_html}</ul>
          <p class="mt-3"><a class="btn btn--green" href="quote.html">Discuss this sector{ARROW}</a></p>
        </div>''')

    return page_hero(
        "Industries",
        '<span class="tt-light">Purpose-Built</span> <span class="tt-strong">for Your Industry.</span>',
        "Every sector runs on different numbers. We configure the platform around the ones "
        "that decide whether the week was profitable.",
        [("Home", "index.html"), ("Industries", None)],
        ("quote.html", "Request a quote"),
    ) + f'''
<section class="section">
  <div class="container">
    <div class="tabs" data-tabs>
      <ul class="tabs__list" role="tablist" aria-label="Industries">{''.join(tabs)}</ul>
      <div>{''.join(panels)}</div>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="container">
    <div class="split-head">
      <div>
        <p class="eyebrow">Also serving</p>
        <h2><span class="tt-light">Wherever Your</span> <span class="tt-strong">Assets Move.</span></h2>
      </div>
      <p class="lead">Mining, agriculture, utilities and public transport fleets use the same
        platform with different reporting rules configured for them.</p>
    </div>
    <div class="grid grid--3">
      <article class="card reveal">
        <div class="card__icon">{icon("globe")}</div>
        <h3 class="card__title">Mining &amp; Agriculture</h3>
        <p class="card__text">Spread-out equipment and vehicles where signal is unreliable and
          fuel is a larger share of the cost base.</p>
      </article>
      <article class="card reveal" style="--d:1">
        <div class="card__icon">{icon("building")}</div>
        <h3 class="card__title">Government &amp; Utilities</h3>
        <p class="card__text">Public fleets, service vehicles and municipal plant that need
          defensible utilisation and cost reporting.</p>
      </article>
      <article class="card reveal" style="--d:2">
        <div class="card__icon">{icon("clock")}</div>
        <h3 class="card__title">Service Providers</h3>
        <p class="card__text">Field teams and service vehicles where knowing how long they are
          on site matters as much as where they are.</p>
      </article>
    </div>
  </div>
</section>'''


def pricing():
    plans = []
    for name, audience, amount, per, features, featured in PLANS:
        flag = '<span class="plan__flag">Most chosen</span>' if featured else ""
        feature_html = "".join(
            f'<li>{icon("check")}<span>{escape(feature)}</span></li>' for feature in features
        )
        plans.append(f'''
      <article class="plan{" plan--featured" if featured else ""} reveal">
        {flag}
        <h3 class="plan__name">{escape(name)}</h3>
        <p class="plan__for">{escape(audience)}</p>
        <div class="plan__price">
          <span class="plan__amount">{escape(amount)}</span>
          <span class="plan__per">{escape(per)}</span>
        </div>
        <ul class="plan__list">{feature_html}</ul>
        <a class="btn {"btn--green" if featured else "btn--outline"}" href="quote.html">
          {("Start with " + name) if not featured else "Get started"}</a>
      </article>''')

    faqs = "".join(f'''
      <div class="acc__item">
        <h3><button type="button" class="acc__btn" aria-expanded="false" aria-controls="faq-{index}">
          {escape(question)}<span class="acc__sign" aria-hidden="true"></span></button></h3>
        <div class="acc__panel" id="faq-{index}"><div class="acc__inner"><div>{escape(answer)}</div></div></div>
      </div>''' for index, (question, answer) in enumerate(FAQS))

    return page_hero(
        "Pricing",
        '<span class="tt-light">Clear, Predictable</span> <span class="tt-strong">Per Vehicle.</span>',
        "One subscription covers the tracker, the data, the alerts and the portal. Installation "
        "is quoted separately, because it depends on how many vehicles and how much wiring.",
        [("Home", "index.html"), ("Pricing", None)],
        ("quote.html", "Request a quote"),
    ) + f'''
<section class="section">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Subscriptions</p>
      <h2><span class="tt-light">Choose the Cover</span> <span class="tt-strong">Your Fleet Needs.</span></h2>
      <p class="lead">Every plan includes the hardware, the data, the mobile app and the web portal.
        Prices exclude VAT and are per vehicle, per month.</p>
    </div>
    <div class="grid grid--3">{"".join(plans)}</div>
    <p class="text-center mt-4 mb-0"><a class="link link--green" href="quote.html">Request a tailored fleet quote</a></p>
  </div>
</section>

<section class="section section--paper">
  <div class="container">
    <div class="split-head">
      <div>
        <p class="eyebrow">Questions</p>
        <h2><span class="tt-light">Everything You</span> <span class="tt-strong">Might Ask.</span></h2>
      </div>
      <p class="lead">If your question is not answered here, our team replies to every enquiry
        within one business day.</p>
    </div>
    <div class="acc" data-accordion>{faqs}</div>
  </div>
</section>'''


def about():
    return page_hero(
        "About Afrotrack",
        '<span class="tt-light">We Understand</span> <span class="tt-strong">Africa First.</span>',
        "Afrotrack was built around a simple conviction: the fleet technology that works elsewhere "
        "should work here, and it should be supported by people who answer the phone.",
        [("Home", "index.html"), ("About", None)],
        ("quote.html", "Talk to us"),
    ) + f'''
<section class="section">
  <div class="container">
    <div class="story">
      <div>
        <p class="eyebrow">Our story</p>
        <h2><span class="tt-light">Built Here,</span> <span class="tt-strong">for Here.</span></h2>
        <p class="lead">South African roads are long, remote in places, and hard on electronics.
          We design and install tracking hardware that accounts for that, and we support it from
          a team that understands the operating reality.</p>
        <p class="lead">Our technicians install trackers on your premises, our engineers configure
          them for your vehicles, and our support team answers directly — no queue, no script,
          no handoff.</p>
        <p class="mt-3"><a class="btn btn--green" href="quote.html">Book a demonstration{ARROW}</a></p>
      </div>
      <div class="story__media reveal reveal--image">
        <img src="assets/hero-fleet.webp" alt="Afrotrack fleet tracking in operation" loading="lazy">
      </div>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="container">
    <div class="split-head">
      <div>
        <p class="eyebrow">Our standards</p>
        <h2><span class="tt-light">What We Hold</span> <span class="tt-strong">Ourselves To.</span></h2>
      </div>
      <p class="lead">Four commitments that decide how we work, how we install and how we answer
        when something needs fixing.</p>
    </div>
    <div class="points">
      <article class="point reveal"><span class="point__num">01</span><h3 class="point__title">It has to work in the field</h3>
        <p class="point__text">A tracker that performs in a showroom but fails on a farm road is
          worthless. Every unit is tested in South African conditions before it ships.</p></article>
      <article class="point reveal" style="--d:1"><span class="point__num">02</span><h3 class="point__title">You speak to a person</h3>
        <p class="point__text">No ticket queues and no call centres. You get an engineer who knows
          your fleet, and their direct number.</p></article>
      <article class="point reveal" style="--d:2"><span class="point__num">03</span><h3 class="point__title">Installation is ours</h3>
        <p class="point__text">Our own technicians fit and commission every tracker, and hand over
          a clean vehicle rather than a loose box of hardware.</p></article>
      <article class="point reveal" style="--d:3"><span class="point__num">04</span><h3 class="point__title">Data belongs to you</h3>
        <p class="point__text">Your fleet history is exported on request, hosted in South Africa,
          and handled in line with POPIA.</p></article>
    </div>
  </div>
</section>

<section class="section--s">
  <div class="container">
    <div class="stats">
      <div class="stat reveal"><span class="stat__num">2017</span><span class="stat__label">Founded</span></div>
      <div class="stat reveal" style="--d:1"><span class="stat__num">SA</span><span class="stat__label">Designed &amp; built</span></div>
      <div class="stat reveal" style="--d:2"><span class="stat__num">IP67</span><span class="stat__label">Weather sealed</span></div>
      <div class="stat reveal" style="--d:3"><span class="stat__num">POPIA</span><span class="stat__label">Compliant hosting</span></div>
    </div>
  </div>
</section>'''


def support():
    channels = "".join(f'''
      <article class="card reveal" style="--d:{index}">
        <div class="card__icon">{icon(ico)}</div>
        <h3 class="card__title">{escape(title)}</h3>
        <p class="card__text">{escape(text)}</p>
        <p class="mt-2"><a class="link link--green" href="{href}">{escape(action)}</a></p>
      </article>''' for index, (ico, title, text, href, action) in enumerate([
        ("user", "Customer portal", "Live tracking, trip history, reports and alerts for every "
         "vehicle on your account.", "/acp/sign-in.html", "Sign in to the portal"),
        ("phone", "Installation support", "Our technicians come to your premises, fit the tracker "
         "and commission it on the spot.", "quote.html", "Book an installation"),
        ("mail", "Email and WhatsApp", "Reach the team directly for fleet questions, faults and "
         "billing.", "quote.html", "Contact the team"),
        ("download", "Help centre", "Installation guides, device manuals and common questions "
         "for every model.", "products.html", "Browse the catalogue"),
    ]))

    return page_hero(
        "Support",
        '<span class="tt-light">Support That</span> <span class="tt-strong">Answers.</span>',
        "Installation, troubleshooting and day-to-day questions handled by the engineers who know "
        "your fleet — not a call centre in another country.",
        [("Home", "index.html"), ("Support", None)],
        ("quote.html", "Contact support"),
    ) + f'''
<section class="section">
  <div class="container">
    <div class="section-head section-head--center">
      <p class="eyebrow eyebrow--center">Get help</p>
      <h2><span class="tt-light">Wherever You Are</span> <span class="tt-strong">In the Process.</span></h2>
    </div>
    <div class="grid grid--4">{channels}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="container">
    <div class="split-head">
      <div>
        <p class="eyebrow">Installation</p>
        <h2><span class="tt-light">Three Steps to</span> <span class="tt-strong">Live Tracking.</span></h2>
      </div>
      <p class="lead">From first conversation to a fully tracked fleet, usually inside a week.</p>
    </div>
    <div class="steps">
      <article class="step reveal"><h3 class="step__title">We scope the fleet</h3>
        <p class="step__text">A short call to understand your vehicles, routes and what you need
          to measure. You get a recommendation for each vehicle type.</p></article>
      <article class="step reveal" style="--d:1"><h3 class="step__title">We install on site</h3>
        <p class="step__text">Our technicians fit the trackers at your premises, wire in any
          peripherals, and test each unit before they leave.</p></article>
      <article class="step reveal" style="--d:2"><h3 class="step__title">We hand over the portal</h3>
        <p class="step__text">You are trained on live tracking, alerts and reporting, with your
          own account manager and direct contact details.</p></article>
    </div>
  </div>
</section>'''


def quote():
    return page_hero(
        "Request a quote",
        '<span class="tt-light">Tell Us About</span> <span class="tt-strong">Your Fleet.</span>',
        "A short form gets you a tailored recommendation, a per-vehicle price and an installation "
        "plan. No obligation, and no call centre.",
        [("Home", "index.html"), ("Request a quote", None)],
    ) + f'''
<section class="section">
  <div class="container">
    <div class="checkout">
      <div>
        <div class="section-head">
          <p class="eyebrow">Step one</p>
          <h2><span class="tt-light">Your Fleet</span> <span class="tt-strong">Details.</span></h2>
          <p class="lead">The more we know, the more accurate the recommendation. Fields marked
            with an asterisk are required.</p>
        </div>

        <form class="card" action="#" method="post">
          <div class="field__row">
            <div class="field">
              <label for="q-name">Full name *</label>
              <input type="text" id="q-name" name="name" required autocomplete="name">
            </div>
            <div class="field">
              <label for="q-company">Company *</label>
              <input type="text" id="q-company" name="company" required autocomplete="organization">
            </div>
          </div>
          <div class="field__row">
            <div class="field">
              <label for="q-email">Email *</label>
              <input type="email" id="q-email" name="email" required autocomplete="email">
            </div>
            <div class="field">
              <label for="q-phone">Phone *</label>
              <input type="tel" id="q-phone" name="phone" required autocomplete="tel">
            </div>
          </div>
          <div class="field__row">
            <div class="field">
              <label for="q-fleet">Fleet size *</label>
              <select id="q-fleet" name="fleet" required>
                <option value="">Select fleet size</option>
                <option>1–10 vehicles</option>
                <option>11–50 vehicles</option>
                <option>51–200 vehicles</option>
                <option>201–500 vehicles</option>
                <option>500+ vehicles</option>
              </select>
            </div>
            <div class="field">
              <label for="q-type">Vehicle type</label>
              <select id="q-type" name="vehicle">
                <option value="">Select vehicle type</option>
                <option>Passenger cars and bakkies</option>
                <option>Motorcycles</option>
                <option>Trucks and heavy vehicles</option>
                <option>Plant and equipment</option>
                <option>Trailers and assets</option>
                <option>Mixed fleet</option>
              </select>
            </div>
          </div>
          <div class="field">
            <label for="q-features">What do you need to measure?</label>
            <select id="q-features" name="features">
              <option value="">Select requirements</option>
              <option>Location tracking only</option>
              <option>Fuel monitoring and theft alerts</option>
              <option>Driver behaviour and scoring</option>
              <option>Remote immobilisation and recovery</option>
              <option>Satellite coverage for remote routes</option>
              <option>API integration with our systems</option>
              <option>Not sure yet — please advise</option>
            </select>
          </div>
          <div class="field">
            <label for="q-notes">Anything else we should know?</label>
            <textarea id="q-notes" name="notes" placeholder="Routes you travel, existing systems you use, timelines…"></textarea>
          </div>
          <button type="submit" class="btn btn--green btn--block">Send enquiry</button>
          <p class="form-note">This preview does not send or store anything. Submissions are
            planned once the enquiry service is connected.</p>
        </form>
      </div>

      <aside class="summary">
        <h2 class="summary__title">Your selection</h2>
        <ul class="summary__list" data-selected-items>
          <li><span>No products selected yet</span><span>—</span></li>
        </ul>
        <div class="summary__row summary__row--total"><span>Indicative total</span><span>On request</span></div>
        <p class="summary__note">Installation, SIM data and subscription are quoted per vehicle.
          Add trackers from the catalogue to build a starting list.</p>
        <a class="btn btn--outline btn--block mt-3" href="products.html">Open the catalogue</a>
      </aside>
    </div>
  </div>
</section>'''
