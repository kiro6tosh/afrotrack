"""The Afrotrack product catalogue — a working shop front."""
from html import escape

from chrome import ARROW, icon

# name, category, category slug, price, tagline, description, specs, badge
PRODUCTS = [
    {
        "slug": "afro-125",
        "name": "Afro 125",
        "category": "Advanced Trackers",
        "cat": "advanced fuel",
        "price": 1850.00,
        "image": "assets/product-afro-125.webp",
        "alt": "Afro 125 GSM and wireless terminal tracker",
        "badge": ("Fuel ready", "green"),
        "tagline": "Compact and efficient GPS tracker",
        "text": "A versatile 2G tracker with RS232 and RS485 interfaces, built for fuel "
                "monitoring and external data reading across every fleet size.",
        "specs": [
            ("Connectivity", "2G GSM / GNSS"),
            ("Interfaces", "RS232, RS485, 1-Wire"),
            ("Protection", "IP67 rated casing"),
            ("Power", "6–30 V DC, 1 A max"),
            ("Backup", "Internal Li-ion battery"),
            ("Extras", "Bluetooth, DUALCAM support"),
        ],
        "ideal": "Fuel management, car-sharing fleets, theft prevention, rental and leasing.",
    },
    {
        "slug": "afro-230",
        "name": "Afro 230",
        "category": "Advanced Trackers",
        "cat": "advanced",
        "price": 1250.00,
        "image": "assets/product-afro-230.webp",
        "alt": "Afro 230 compact IP67 GPS tracker",
        "badge": ("Best seller", "yellow"),
        "tagline": "Compact and efficient GPS tracker",
        "text": "A small, smart GPS tracker featuring a water-resistant 2G design with flexible "
                "inputs — reliable, accurate and adaptable to varied fleet management needs.",
        "specs": [
            ("Connectivity", "2G GSM / GNSS"),
            ("Protection", "IP67 rated casing"),
            ("Antennas", "High-gain GNSS and GSM"),
            ("Backup", "Integrated backup battery"),
            ("Inputs", "Configurable digital inputs"),
            ("Use case", "General fleet tracking"),
        ],
        "ideal": "Van and light-vehicle fleets that need dependable day-to-day tracking.",
    },
    {
        "slug": "afro-920",
        "name": "Afro 920",
        "category": "Dual Connectivity Trackers",
        "cat": "dual bluetooth",
        "price": 1425.00,
        "image": "assets/product-afro-920.webp",
        "alt": "Afro 920 GPS tracker with Bluetooth connectivity",
        "badge": ("Bluetooth", "green"),
        "tagline": "Compact and efficient GPS tracker",
        "text": "A compact 2G tracker for all fleet sizes, with Bluetooth technology that "
                "extends the unit to external devices and operational accessories.",
        "specs": [
            ("Connectivity", "2G GSM / GNSS"),
            ("Wireless", "Bluetooth"),
            ("Protection", "IP67 rated casing"),
            ("Antennas", "High-gain GNSS and GSM"),
            ("Backup", "Integrated backup battery"),
            ("Use case", "Mixed fleet tracking"),
        ],
        "ideal": "Fleets pairing trackers with sensors, tablets and driver devices.",
    },
    {
        "slug": "afro-965",
        "name": "Afro 965",
        "category": "Rugged Trackers",
        "cat": "rugged",
        "price": 1095.00,
        "image": "assets/product-afro-965.webp",
        "alt": "Afro 965 rugged low-energy GPS tracker",
        "badge": ("Low energy", "green"),
        "tagline": "Compact and efficient GPS tracker",
        "text": "A low-energy, water-resistant tracker made for motorcycles and other exposed "
                "assets, with a power-off sleep mode drawing barely 1 mA.",
        "specs": [
            ("Connectivity", "2G GSM / GNSS"),
            ("Sleep current", "Ultra-low 1 mA"),
            ("Protection", "IP67 rated casing"),
            ("Backup", "Integrated backup battery"),
            ("Extras", "External device connectivity"),
            ("Use case", "Motorcycles and plant"),
        ],
        "ideal": "Motorcycle fleets, plant and equipment exposed to the elements.",
    },
    {
        "slug": "afrosat",
        "name": "AfroSAT Duo",
        "category": "Dual Connectivity Trackers",
        "cat": "dual satellite",
        "price": 3450.00,
        "image": "assets/product-afrosat.webp",
        "alt": "AfroSAT Duo satellite tracker with antenna",
        "badge": ("Satellite", "yellow"),
        "tagline": "Satellite solution with GSM failover",
        "text": "Complete mobile connectivity with a satellite network as fallback, designed "
                "for fleets that keep going where the cellular network stops.",
        "specs": [
            ("Network", "Iridium satellite + GSM"),
            ("Coverage", "Pole-to-pole"),
            ("Fallback", "Automatic GSM failover"),
            ("Mounting", "External antenna"),
            ("Use case", "Remote and cross-border"),
            ("Support", "Advanced technical support"),
        ],
        "ideal": "Mining, agriculture and cross-border fleets beyond reliable cellular coverage.",
    },
]

CATEGORIES = [
    ("all", "All trackers"),
    ("advanced", "Advanced"),
    ("dual", "Dual connectivity"),
    ("rugged", "Rugged"),
    ("fuel", "Fuel monitoring"),
    ("satellite", "Satellite"),
]


def _product_card(product, index):
    badge = ""
    if product.get("badge"):
        label, tone = product["badge"]
        badge = f'<span class="product__badge product__badge--{tone}">{escape(label)}</span>'
    specs = "".join(
        f"<li><b>{escape(key)}</b><span>{escape(value)}</span></li>"
        for key, value in product["specs"]
    )
    price = f"R{product['price']:,.2f}".replace(",", " ")
    return f'''
      <article class="product reveal" id="{product["slug"]}" data-product
               data-cat="{product["cat"]}" data-name="{escape(product["name"])}"
               data-price="{product["price"]}" data-order="{index}"
               data-search="{escape((product["name"] + " " + product["category"] + " " + product["tagline"] + " " + product["text"]).lower())}">
        <div class="product__media">
          {badge}
          <img class="product__img" src="{product["image"]}" alt="{escape(product["alt"])}" loading="lazy">
        </div>
        <div class="product__body">
          <p class="product__cat">{escape(product["category"])}</p>
          <h3 class="product__name">{escape(product["name"])}</h3>
          <p class="product__text">{escape(product["text"])}</p>
          <ul class="product__specs">{specs}</ul>
          <div class="product__foot">
            <p class="product__price mb-0">{price}<small>Excl. installation</small></p>
            <button type="button" class="product__add" data-add>
              {icon("plus")}<span data-add-label>Add</span>
            </button>
          </div>
        </div>
      </article>'''


def _filters():
    buttons = []
    for slug, label in CATEGORIES:
        count = len(PRODUCTS) if slug == "all" else len([p for p in PRODUCTS if slug in p["cat"].split()])
        active = " is-active" if slug == "all" else ""
        buttons.append(
            f'<button type="button" class="filters__btn{active}" data-filter="{slug}">'
            f'<span>{escape(label)}</span><span class="filters__count">{count}</span></button>'
        )
    return f'''
    <aside class="shop__filters" aria-label="Filter products">
      <div class="filters__group">
        <p class="filters__legend">Category</p>
        <ul class="filters__list">{"".join(buttons)}</ul>
      </div>
      <div class="filters__group">
        <p class="filters__legend">Need help?</p>
        <p class="card__text mb-0">Tell us about your fleet and we will recommend the right
          tracker for each vehicle, with installation handled by our own technicians.</p>
        <a class="btn btn--outline btn--sm mt-3" href="quote.html">Ask an engineer</a>
      </div>
    </aside>'''


def catalogue():
    cards = "".join(_product_card(product, index) for index, product in enumerate(PRODUCTS))
    return f'''
<section class="section" data-catalogue>
  <div class="container">
    <div class="shop">
      {_filters()}
      <div>
        <div class="search">
          {icon("search", "search__icon")}
          <label class="sr-only" for="catalogue-search">Search trackers</label>
          <input type="search" id="catalogue-search" data-search placeholder="Search by name, category or feature…">
        </div>
        <div class="shop__toolbar">
          <p class="shop__meta mb-0" data-count><b>{len(PRODUCTS)}</b> products</p>
          <label class="sr-only" for="catalogue-sort">Sort products</label>
          <select class="select" id="catalogue-sort" data-sort>
            <option value="featured">Sort: Featured</option>
            <option value="price-asc">Price: Low to high</option>
            <option value="price-desc">Price: High to low</option>
            <option value="name">Name: A to Z</option>
          </select>
        </div>
        <div class="grid grid--3" data-grid>{cards}</div>
      </div>
    </div>
  </div>
</section>

<div class="basket" data-basket>
  <span class="basket__label">Quote list</span>
  <span class="basket__items" data-basket-items>0 items selected</span>
  <button type="button" class="basket__clear" data-basket-clear>Clear</button>
</div>'''


def finder():
    """A short interactive product finder."""
    return '''
<section class="section section--paper">
  <div class="container">
    <div class="split-head">
      <div>
        <p class="eyebrow">Product finder</p>
        <h2><span class="tt-light">Not Sure Which</span> <span class="tt-strong">Tracker Fits?</span></h2>
      </div>
      <p class="lead">Answer three questions and we will shortlist the models that suit your
        vehicles, your coverage and your budget.</p>
    </div>
    <div class="steps">
      <article class="step reveal">
        <h3 class="step__title">What are you tracking?</h3>
        <p class="step__text">Cars and bakkies, motorcycles, plant and equipment, or trailers
          and assets that move without a driver.</p>
      </article>
      <article class="step reveal" style="--d:1">
        <h3 class="step__title">Where does it travel?</h3>
        <p class="step__text">City and provincial routes with reliable cellular coverage, or
          remote areas that need satellite fallback.</p>
      </article>
      <article class="step reveal" style="--d:2">
        <h3 class="step__title">What must you measure?</h3>
        <p class="step__text">Location alone, fuel consumption, driver behaviour, or a
          combination with external sensor inputs.</p>
      </article>
    </div>
    <p class="mt-3"><a class="btn btn--green" href="quote.html">Get a tailored recommendation</a></p>
  </div>
</section>'''
