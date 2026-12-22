/* Afrotrack — shared behaviour
   Header state, mega menus, mobile drawer, hero slider, scroll reveal,
   tabs, accordions and the catalogue quote basket. */
(function () {
  'use strict';

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Header: solid on scroll, hide on scroll down ---------- */
  function initHeader() {
    var header = $('[data-header]');
    if (!header) return;
    var last = window.scrollY;

    function onScroll() {
      var y = window.scrollY;
      header.classList.toggle('header--solid', y > 40);
      if (y > 520 && y > last + 4 && !header.classList.contains('header--open')) {
        header.classList.add('header--hidden');
      } else if (y < last - 4 || y <= 40) {
        header.classList.remove('header--hidden');
      }
      last = y;
    }
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Mega dropdown: click / keyboard on small pointers ---------- */
  function initMega() {
    $$('.mega').forEach(function (wrap) {
      var trigger = $('.mega__trigger', wrap);
      var panel = $('.mega__panel', wrap);
      if (!trigger || !panel) return;

      function close() {
        wrap.classList.remove('is-open');
        trigger.setAttribute('aria-expanded', 'false');
      }
      function open() {
        $$('.mega.is-open').forEach(function (other) {
          other.classList.remove('is-open');
          var t = $('.mega__trigger', other);
          if (t) t.setAttribute('aria-expanded', 'false');
        });
        wrap.classList.add('is-open');
        trigger.setAttribute('aria-expanded', 'true');
      }

      trigger.addEventListener('click', function (event) {
        event.preventDefault();
        event.stopPropagation();
        if (wrap.classList.contains('is-open')) { close(); } else { open(); }
      });

      wrap.addEventListener('keydown', function (event) {
        if (event.key === 'Escape') { close(); trigger.focus(); }
      });

      document.addEventListener('click', function (event) {
        if (!wrap.contains(event.target)) close();
      });
    });
  }

  /* ---------- Mobile drawer ---------- */
  function initDrawer() {
    var burger = $('[data-burger]');
    var drawer = $('[data-drawer]');
    if (!burger || !drawer) return;

    function setOpen(open) {
      burger.classList.toggle('is-open', open);
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      drawer.classList.toggle('is-open', open);
      document.body.style.overflow = open ? 'hidden' : '';
      var header = $('[data-header]');
      if (header) header.classList.toggle('header--open', open);
    }

    burger.addEventListener('click', function () {
      setOpen(!drawer.classList.contains('is-open'));
    });

    $$('[data-drawer-link]').forEach(function (link) {
      link.addEventListener('click', function () {
        var sub = document.getElementById(link.getAttribute('aria-controls'));
        if (!sub) return;
        var open = link.getAttribute('aria-expanded') === 'true';
        link.setAttribute('aria-expanded', open ? 'false' : 'true');
        sub.classList.toggle('is-open', !open);
      });
    });

    $$('[data-drawer-close]').forEach(function (btn) {
      btn.addEventListener('click', function () { setOpen(false); });
    });

    window.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && drawer.classList.contains('is-open')) setOpen(false);
    });
  }

  /* ---------- Hero slider ---------- */
  function initHero() {
    var hero = $('[data-hero]');
    if (!hero) return;
    var slides = $$('.hero__slide', hero);
    var tabs = $$('.hero__tab', hero);
    var count = $('[data-hero-count]', hero);
    var current = 0;
    var timer = null;
    var DELAY = 7000;

    function show(index) {
      current = (index + slides.length) % slides.length;
      slides.forEach(function (slide, i) {
        slide.classList.toggle('is-active', i === current);
      });
      tabs.forEach(function (tab, i) {
        tab.classList.toggle('is-active', i === current);
        tab.setAttribute('aria-selected', i === current ? 'true' : 'false');
      });
      if (count) count.textContent = String(current + 1).padStart(2, '0');
    }

    function start() {
      if (reduce) return;
      stop();
      timer = window.setInterval(function () { show(current + 1); }, DELAY);
    }
    function stop() { if (timer) { window.clearInterval(timer); timer = null; } }

    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { show(i); start(); });
    });

    var prev = $('[data-hero-prev]', hero);
    var next = $('[data-hero-next]', hero);
    if (prev) prev.addEventListener('click', function () { show(current - 1); start(); });
    if (next) next.addEventListener('click', function () { show(current + 1); start(); });

    var pause = $('[data-hero-pause]', hero);
    if (pause) {
      pause.addEventListener('click', function () {
        var running = pause.dataset.state !== 'paused';
        if (running) { stop(); pause.dataset.state = 'paused'; pause.setAttribute('aria-label', 'Resume slideshow'); }
        else { start(); pause.dataset.state = 'running'; pause.setAttribute('aria-label', 'Pause slideshow'); }
      });
    }

    hero.addEventListener('mouseenter', stop);
    hero.addEventListener('mouseleave', function () { if (pause && pause.dataset.state !== 'paused') start(); });

    show(0);
    start();
  }

  /* ---------- Scroll reveal ---------- */
  function initReveal() {
    var items = $$('.reveal');
    if (!items.length) return;
    if (!('IntersectionObserver' in window) || reduce) {
      items.forEach(function (item) { item.classList.add('is-in'); });
      return;
    }
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-in');
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (item) { observer.observe(item); });
  }

  /* ---------- Tabs ---------- */
  function initTabs() {
    $$('[data-tabs]').forEach(function (root) {
      var buttons = $$('[role="tab"]', root);
      var panels = $$('[role="tabpanel"]', root);
      if (!buttons.length) return;

      function select(index) {
        buttons.forEach(function (btn, i) {
          btn.setAttribute('aria-selected', i === index ? 'true' : 'false');
          btn.tabIndex = i === index ? 0 : -1;
        });
        panels.forEach(function (panel, i) {
          panel.classList.toggle('is-active', i === index);
        });
      }

      buttons.forEach(function (btn, i) {
        btn.addEventListener('click', function () { select(i); });
        btn.addEventListener('keydown', function (event) {
          var next = null;
          if (event.key === 'ArrowDown' || event.key === 'ArrowRight') next = (i + 1) % buttons.length;
          if (event.key === 'ArrowUp' || event.key === 'ArrowLeft') next = (i - 1 + buttons.length) % buttons.length;
          if (next !== null) {
            event.preventDefault();
            select(next);
            buttons[next].focus();
          }
        });
      });
      select(0);
    });
  }

  /* ---------- Accordion ---------- */
  function initAccordions() {
    $$('[data-accordion]').forEach(function (root) {
      var buttons = $$('.acc__btn', root);
      buttons.forEach(function (btn) {
        var panel = document.getElementById(btn.getAttribute('aria-controls'));
        if (!panel) return;
        btn.addEventListener('click', function () {
          var open = btn.getAttribute('aria-expanded') === 'true';
          btn.setAttribute('aria-expanded', open ? 'false' : 'true');
          panel.classList.toggle('is-open', !open);
        });
      });
    });
  }

  /* ---------- Catalogue: filters, search, sort, quote basket ---------- */
  function initCatalogue() {
    var root = $('[data-catalogue]');
    if (!root) return;

    var products = $$('[data-product]', root);
    var filters = $$('[data-filter]', root);
    var search = $('[data-search]', root);
    var sort = $('[data-sort]', root);
    var countEl = $('[data-count]', root);
    var grid = $('[data-grid]', root);
    var basket = $('[data-basket]');
    var basketItems = $('[data-basket-items]');
    var basketClear = $('[data-basket-clear]');
    var active = 'all';
    var chosen = [];

    function money(value) {
      return 'R' + value.toLocaleString('en-ZA', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    }

    function matches(product) {
      var cats = (product.dataset.cat || '').split(' ');
      if (active !== 'all' && cats.indexOf(active) === -1) return false;
      if (search && search.value.trim()) {
        var haystack = (product.dataset.search || product.textContent).toLowerCase();
        if (haystack.indexOf(search.value.trim().toLowerCase()) === -1) return false;
      }
      return true;
    }

    function render() {
      var visible = 0;
      products.forEach(function (product) {
        var ok = matches(product);
        product.classList.toggle('is-hidden', !ok);
        if (ok) visible += 1;
      });
      if (countEl) {
        countEl.innerHTML = '<b>' + visible + '</b> ' + (visible === 1 ? 'product' : 'products');
      }
      if (sort && grid) {
        var order = products.slice();
        var mode = sort.value;
        order.sort(function (a, b) {
          if (mode === 'price-asc') return Number(a.dataset.price) - Number(b.dataset.price);
          if (mode === 'price-desc') return Number(b.dataset.price) - Number(a.dataset.price);
          if (mode === 'name') return (a.dataset.name || '').localeCompare(b.dataset.name || '');
          return Number(a.dataset.order || 0) - Number(b.dataset.order || 0);
        });
        order.forEach(function (product) { grid.appendChild(product); });
      }
    }

    filters.forEach(function (btn) {
      btn.addEventListener('click', function () {
        filters.forEach(function (other) { other.classList.remove('is-active'); });
        btn.classList.add('is-active');
        active = btn.dataset.filter;
        render();
      });
    });

    if (search) search.addEventListener('input', render);
    if (sort) sort.addEventListener('change', render);

    function updateBasket() {
      if (!basket) return;
      basket.classList.toggle('is-visible', chosen.length > 0);
      if (basketItems) {
        basketItems.textContent = chosen.length === 1
          ? '1 item selected'
          : chosen.length + ' items selected';
      }
      $$('[data-selected-items]').forEach(function (el) {
        if (!chosen.length) {
          el.innerHTML = '<p class="summary__note">No products selected yet. Choose trackers from the catalogue to build a quote request.</p>';
        } else {
          el.innerHTML = chosen.map(function (item) {
            return '<li><span>' + item.name + '</span><span>' + money(item.price) + '</span></li>';
          }).join('') + '<li><span>Installation &amp; subscription</span><span>Quoted separately</span></li>';
        }
      });
    }

    $$('[data-add]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var card = btn.closest('[data-product]');
        if (!card) return;
        var name = card.dataset.name || 'Product';
        var price = Number(card.dataset.price || 0);
        var existing = chosen.find(function (item) { return item.name === name; });
        if (existing) {
          existing.price = price;
        } else {
          chosen.push({ name: name, price: price });
        }
        var label = $('[data-add-label]', btn);
        var original = label ? label.textContent : '';
        if (label) label.textContent = 'Added';
        btn.classList.add('is-added');
        window.setTimeout(function () {
          if (label) label.textContent = original;
          btn.classList.remove('is-added');
        }, 1600);
        updateBasket();
      });
    });

    if (basketClear) {
      basketClear.addEventListener('click', function () {
        chosen = [];
        updateBasket();
      });
    }

    render();
    updateBasket();
  }

  /* ---------- Year stamp ---------- */
  function initYear() {
    $$('[data-year]').forEach(function (el) {
      el.textContent = String(new Date().getFullYear());
    });
  }

  function boot() {
    initHeader();
    initMega();
    initDrawer();
    initHero();
    initReveal();
    initTabs();
    initAccordions();
    initCatalogue();
    initYear();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
