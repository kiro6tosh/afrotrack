/* Shared dashboard engine. Each company page calls ACP(config) with its own data.
   Front end only: records are sample data kept in this browser's localStorage. */
function ACP(c) {
  const ICONS = {
    today: "M4 4h7v7H4z M13 4h7v4h-7z M13 11h7v9h-7z M4 14h7v6H4z",
    toggle: "M4 4h16v16H4z M9 4v16", plus: "M12 5v14 M5 12h14",
    swap: "M4 8h15 M15 4l4 4-4 4 M20 16H5 M9 12l-4 4 4 4",
    user: "M12 4a4 4 0 1 0 0 8 4 4 0 0 0 0-8z M4 21c0-4 4-6 8-6s8 2 8 6"
  };
  const icon = (d) => `<svg aria-hidden="true" viewBox="0 0 24 24"><path d="${d}"></path></svg>`;
  const esc = (v) => String(v).replace(/[&<>"']/g, (ch) => `&#${ch.charCodeAt(0)};`);
  const $ = (s) => document.querySelector(s);
  const copy = () => JSON.parse(JSON.stringify(c.records));
  let records = copy();
  try {
    const saved = JSON.parse(localStorage.getItem(c.key));
    if (Array.isArray(saved)) records = saved;
  } catch (e) { /* storage unavailable: stay on sample data */ }
  const keep = () => { try { localStorage.setItem(c.key, JSON.stringify(records)); } catch (e) {} };
  let view = "today", stage = null, query = "", notice = "";

  const nav = ([key, label, d]) =>
    `<button class="nav" data-view="${key}" title="${label}" aria-label="${label}">${icon(d)}<span>${label}</span><b hidden></b></button>`;

  document.body.innerHTML = `<div class="shell">
  <aside class="side" aria-label="Sidebar">
    <div class="brand"><div class="brand-id"><span class="mark">${icon(c.mark)}</span><span>${c.name}<small>${c.sub}</small></span></div>
      <button class="toggle" aria-label="Collapse sidebar">${icon(ICONS.toggle)}</button></div>
    <button class="new" aria-label="${c.add}">${icon(ICONS.plus)}<span class="label">${c.add}</span></button>
    <nav aria-label="Sections">
      <div class="group"><h2>Operations</h2>${[["today", "Today", ICONS.today], ["late", "Follow-ups", "M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16z M12 8v4l3 2"], ...c.operations, ["reports", "Reports", "M5 20V10 M12 20V4 M19 20v-7"]].map(nav).join("")}</div>
      <div class="group"><h2>Business</h2>${[...c.business, ["settings", "Settings", "M4 7h10 M18 7h2 M16 5v4 M4 17h4 M12 17h8 M10 15v4"]].map(nav).join("")}</div>
    </nav>
    <div class="foot">
      <a class="switch" href="${c.other.href}" title="Switch to ${c.other.name}">${icon(ICONS.swap)}<span class="label">${c.other.name}</span></a>
      <div class="me">${icon(ICONS.user)}<a class="out label" href="sign-in.html?company=${document.body.className}#signedout">Sign out</a></div>
    </div>
  </aside>
  <main>
    <div class="title"><div><h1></h1><div class="muted">${new Date().toLocaleDateString("en-ZA", { weekday: "long", day: "numeric", month: "long" })} · ${c.place} · Sample data</div></div>
      <div class="notice" role="status"></div></div>
    <form class="card form" hidden novalidate>
      <h2>${c.add}</h2><div class="fields">${c.fields}</div>${c.extra || ""}
      <div class="form-foot"><div><strong class="estimate"></strong> <span class="muted estimate-note"></span></div>
        <div><button type="button" class="btn cancel">Cancel</button> <button class="btn solid">Save</button></div></div>
    </form>
    <div class="stats"></div>
    <section class="card pipeline"><h2>${c.pipelineTitle}</h2><div class="stages"></div></section>
    <div class="cols">
      <section class="card list">
        <div class="tools"><h2 class="list-title"></h2>
          <div><input type="search" aria-label="Search" placeholder="Search name, area or number"> <button class="btn clear" hidden>Show all</button></div></div>
        <div class="scroll"><table><thead><tr>${c.columns.map((h) => `<th>${h}</th>`).join("")}</tr></thead><tbody></tbody></table></div>
        <p class="muted empty" hidden>Nothing matches. Clear the search or choose another stage.</p>
      </section>
      <div class="aside">
        <section class="card run"><h2>${c.runTitle}</h2><div></div></section>
        <section class="card owing"><h2>${c.owingTitle}</h2><div></div></section>
      </div>
    </div>
    <section class="card customers"><div></div></section>
    <section class="card prices"><p class="muted">${c.priceNote}</p>
      ${c.prices.map(([a, b]) => `<div class="row"><span>${a}</span><span class="end">${b}</span></div>`).join("")}</section>
    <section class="crm"></section>
    <section class="settings"></section>
    <div class="resetbar"><button class="btn reset">Reset sample data</button></div>
  </main></div>`;

  const form = $("form");
  const titles = Object.fromEntries([["today", "Today", ""], ...c.operations, ...c.business].map((v) => [v[0], v[1]]));
  titles.today = "Today's work";
  titles.settings = "Settings";
  ACPSettings($(".settings"), document.body.className);
  Object.assign(titles, { late: "Follow-ups", reports: "Reports", customer: "Customer" });
  let selected = null;
  const crm = ACPCRM({ root: $(".crm"), stages: c.stages, otml: document.body.className === "otml", esc,
    records: () => records, keep, redraw: () => draw(), owed: () => c.owing(records).length });
  try { if (localStorage.getItem("acp-mini") === "1") { $(".shell").classList.add("mini"); $(".toggle").setAttribute("aria-label", "Expand sidebar"); } } catch (e) {}
  const row = (main, small, end) => `<div class="row"><span><b>${esc(main)}</b><small>${esc(small)}</small></span><span class="end">${end}</span></div>`;

  function draw() {
    const show = (s, views) => { $(s).hidden = !views.includes(view); };
    show(".stats", ["today"]); show(".pipeline", ["today"]);
    show(".cols", ["today", "jobs", "run", "owing"]); show(".list", ["today", "jobs"]);
    show(".aside", ["today", "run", "owing"]); show(".run", ["today", "run"]); show(".owing", ["today", "owing"]);
    show(".settings", ["settings"]); $(".resetbar").hidden = view === "settings";
    show(".customers", ["customers"]); show(".prices", ["prices"]);
    $("h1").textContent = titles[view];
    $(".notice").textContent = notice;
    show(".crm", ["late", "reports", "customer"]);
    if (!$(".crm").hidden) crm.render(view, selected);

    const counts = { ...c.badges(records), late: crm.late().length };
    document.querySelectorAll(".nav").forEach((b) => {
      const n = counts[b.dataset.view] || 0, tag = b.querySelector("b");
      b.setAttribute("aria-pressed", b.dataset.view === view);
      tag.textContent = n; tag.hidden = !n; tag.className = b.dataset.view === "owing" ? "warn" : "";
    });
    $(".stats").innerHTML = c.stats(records).map(([label, value, note]) =>
      `<div class="card">${label}<b>${value}</b><span class="muted">${note}</span></div>`).join("");
    $(".stages").innerHTML = c.stages.map((label, i) =>
      `<button class="stage" data-stage="${i}" aria-pressed="${stage === i}"><b>${records.filter((r) => r.stage === i).length}</b>${label}</button>`).join("");

    const only = view === "today" ? stage : null, q = query.trim().toLowerCase();
    const rows = records.filter((r) => (only === null || r.stage === only) && (!q || `${r.name} ${r.area} ${r.id}`.toLowerCase().includes(q)));
    $(".list-title").textContent = only === null ? c.listName : c.stages[only];
    $(".clear").hidden = only === null && !q;
    $(".empty").hidden = rows.length > 0;
    $("tbody").innerHTML = rows.map((r) => {
      const d = c.describe(r);
      return `<tr><td><button class="btn" data-open="${r.id}">${r.id}</button></td><td><b>${esc(r.name)}</b><small>${esc(r.area)} · ${esc(r.time)}</small></td><td>${esc(d.detail)}</td>
      <td><b>${d.amount}</b><small class="${d.due ? "due" : ""}">${d.note}</small></td><td>${c.stages[r.stage]}</td>
      <td>${r.stage < c.stages.length - 1 ? `<button class="btn" data-move="${r.id}">${c.actions[r.stage]}</button>` : ""}</td></tr>`;
    }).join("");

    $(".run div").innerHTML = c.run(records).map(([when, main, small]) =>
      `<div class="row"><b>${esc(when)}</b><span><b>${esc(main)}</b><small>${esc(small)}</small></span></div>`).join("") || '<p class="muted">Nothing booked.</p>';
    $(".owing div").innerHTML = c.owing(records).map((r) =>
      row(r.name, r.area, `${c.describe(r).amount} <button class="btn" data-settle="${r.id}">${c.settleLabel}</button>`)).join("") || '<p class="muted">Nothing outstanding.</p>';
    $(".customers div").innerHTML = c.customers(records).map(([a, b, v]) => row(a, b, v)).join("");
  }

  function estimate() {
    const [value, note] = c.estimate(Object.fromEntries(new FormData(form)));
    $(".estimate").textContent = value;
    $(".estimate-note").textContent = note;
  }
  const open = (yes) => { form.hidden = !yes; if (yes) { estimate(); form.elements.name.focus(); } };

  document.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    const d = b.dataset;
    if (d.view) { view = d.view; stage = null; query = ""; notice = ""; $(".tools input").value = ""; open(false); }
    else if (d.open) { selected = d.open; view = "customer"; notice = ""; window.scrollTo(0, 0); }
    else if (d.stage !== undefined) stage = stage === +d.stage ? null : +d.stage;
    else if (d.move) {
      const r = records.find((x) => x.id === d.move);
      c.advance(r); keep();
      notice = `${r.id} moved to ${c.stages[r.stage]}`;
    } else if (d.settle) {
      const r = records.find((x) => x.id === d.settle);
      notice = c.settle(r); keep();
    } else if (b.classList.contains("new")) { notice = ""; open(true); window.scrollTo(0, 0); }
    else if (b.classList.contains("cancel")) open(false);
    else if (b.classList.contains("clear")) { stage = null; query = ""; $(".tools input").value = ""; }
    else if (b.classList.contains("toggle")) {
      const mini = $(".shell").classList.toggle("mini");
      b.setAttribute("aria-label", mini ? "Expand sidebar" : "Collapse sidebar");
      try { localStorage.setItem("acp-mini", mini ? "1" : "0"); } catch (e) {}
    } else if (b.classList.contains("reset")) { records = copy(); keep(); stage = null; notice = "Sample data restored"; }
    else return;
    draw();
  });
  $(".tools input").addEventListener("input", (e) => { query = e.target.value; draw(); });
  form.addEventListener("input", estimate);
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const v = Object.fromEntries(new FormData(form));
    if (!v.name.trim()) { notice = "Enter a name first"; draw(); return; }
    const id = c.prefix + (1 + Math.max(0, ...records.map((r) => +r.id.split("-")[1])));
    records.unshift({ ...c.create(id, v), created: Date.now() }); keep();
    form.reset(); open(false); view = "today"; stage = null; notice = `${id} saved`;
    draw();
  });
  draw();
}
