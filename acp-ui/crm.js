/* CRM screens: customer page, follow-ups and reports. Extra details are stored on each record. */
function ACPCRM(api) {
  const { root, stages, otml, esc } = api;
  const today = () => new Date().toLocaleDateString("en-CA");
  const soon = (days) => new Date(Date.now() + days * 864e5).toLocaleDateString("en-CA");
  const won = (r) => r.stage === stages.length - 1;
  const quiet = (r) => !otml && won(r) && Date.now() - Math.max(0, ...(r.log || []).map((x) => x.at)) > 60 * 864e5;
  const late = () => api.records().filter((r) => !r.lost && r.due && r.due <= today());
  const add = (r, text) => { (r.log = r.log || []).unshift({ at: Date.now(), text }); r.first = r.first || Date.now(); };
  const link = (r, label = r.name) => `<button class="btn" data-open="${r.id}">${esc(label)}</button>`;
  const list = (title, items, info) => `<div class="card"><h2>${title}</h2>${items.map((r) =>
    `<div class="row"><span>${link(r)}<small>${esc(info(r))}</small></span></div>`).join("") || '<p class="muted">Nothing here.</p>'}</div>`;
  const input = (label, name, value, type = "text") => `<label>${label}<input name="${name}" type="${type}" value="${esc(value || "")}"></label>`;
  let current;

  function customer(r) {
    const hello = `Hello ${r.name}, this is ${otml ? "On the Move Laundry" : "Afrotrack"} about ${r.id} (${stages[r.stage]}).`;
    const phone = (r.phone || "").replace(/\D/g, "").replace(/^0/, "27");
    return `<div class="card"><h2>${esc(r.name)} · ${r.id}</h2><p>${esc(r.area)} · ${r.lost ? `Lost: ${esc(r.lost)}` : stages[r.stage]}</p>
      <p>${phone ? `<a class="btn" data-sent="WhatsApp" target="_blank" rel="noopener" href="https://wa.me/${phone}?text=${encodeURIComponent(hello)}">WhatsApp</a>` : ""}
      ${r.email ? `<a class="btn" data-sent="Email" href="mailto:${encodeURIComponent(r.email)}?subject=${r.id}&body=${encodeURIComponent(hello)}">Email</a>` : ""}</p>
      <form data-form="details"><div class="fields">${input("Phone", "phone", r.phone, "tel")}${input("Email", "email", r.email, "email")}${input("Lead source", "source", r.source)}
      ${input("Next action", "next", r.next)}${input("Due", "due", r.due, "date")}
      ${otml ? input("Received by (proof of delivery)", "received", r.received) + input("Repeat weekly on (day)", "repeat", r.repeat)
        : input("Installation date", "install", r.install, "date") + input("Renewal date", "renewal", r.renewal, "date")}
      ${input("Lost reason (leave empty if open)", "lost", r.lost)}</div><p><button class="btn solid">Save</button></p></form></div>
      <div class="card"><h2>Timeline</h2><form data-form="note">${input("Add a call, visit or note", "text", "")}<p><button class="btn">Add note</button></p></form>
      ${(r.log || []).map((x) => `<div class="row"><span>${esc(x.text)}<small>${new Date(x.at).toLocaleString("en-ZA")}</small></span></div>`).join("") || '<p class="muted">No history yet.</p>'}</div>`;
  }

  function reports() {
    const all = api.records(), lost = all.filter((r) => r.lost).length, wins = all.filter(won).length;
    const replied = all.filter((r) => r.created && r.first);
    const minutes = replied.length ? Math.round(replied.reduce((t, r) => t + r.first - r.created, 0) / replied.length / 60000) + " min" : "No data yet";
    const names = all.map((r) => r.name), repeat = new Set(names.filter((n, i) => names.indexOf(n) !== i)).size;
    const sources = {};
    all.forEach((r) => { const s = r.source || "Not recorded"; sources[s] = (sources[s] || 0) + 1; });
    const figures = [["Win rate", wins + lost ? Math.round(100 * wins / (wins + lost)) + "%" : "No data yet"], ["Average first response", minutes],
      ["Repeat customers", repeat], [otml ? "Unpaid jobs" : "Quotes awaiting reply", api.owed()]];
    return `<div class="stats">${figures.map(([a, b]) => `<div class="card">${a}<b>${b}</b></div>`).join("")}</div>
      <div class="card"><h2>Lead sources</h2>${Object.entries(sources).map(([s, n]) => `<div class="row"><span>${esc(s)}</span><span class="end">${n}</span></div>`).join("")}</div>`;
  }

  root.addEventListener("click", (e) => {
    const a = e.target.closest("[data-sent]");
    if (!a) return;
    add(current, `${a.dataset.sent} message opened`); api.keep(); setTimeout(api.redraw, 100);
  });
  root.addEventListener("submit", (e) => {
    e.preventDefault();
    const v = Object.fromEntries(new FormData(e.target));
    if (e.target.dataset.form === "note") { if (!v.text.trim()) return; add(current, v.text.trim()); }
    else Object.assign(current, v);
    api.keep(); api.redraw();
  });

  return {
    late,
    render(view, id) {
      const open = api.records().filter((r) => !r.lost);
      current = api.records().find((r) => r.id === id);
      if (view === "customer" && current) root.innerHTML = customer(current);
      else if (view === "reports") root.innerHTML = reports();
      else root.innerHTML = list("Due today or late", late(), (r) => `${r.due} · ${r.next || "Follow up"}`)
        + list("No next action", open.filter((r) => !won(r) && !r.due), (r) => stages[r.stage])
        + (otml ? list("Weekly pick-ups", open.filter((r) => r.repeat), (r) => `${r.repeat} · ${r.area}`)
          : list("Installation calendar", open.filter((r) => r.install >= today()).sort((a, b) => a.install.localeCompare(b.install)), (r) => `${r.install} · ${r.area}`)
            + list("Renewals in 30 days or overdue", open.filter((r) => r.renewal && r.renewal <= soon(30)), (r) => r.renewal)
            + list("At risk: no contact for 60 days", open.filter(quiet), (r) => r.area));
    }
  };
}
