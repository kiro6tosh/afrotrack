/* Settings screens for both dashboards. Preview only: values stay in this browser.
   Passwords and API tokens are deliberately not collected here; they belong on the server. */
function ACPSettings(root, company) {
  const otml = company === "otml", key = `acp-${company}-settings`;
  const esc = (v) => String(v).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
  const roles = ["Owner", "Manager", "Sales", otml ? "Driver" : "Installer", "Finance"];
  // [label, default]: true/false = tick box, list = choice, text with new lines = large box.
  const TABS = {
    company: ["Company profile", [["Trading name", otml ? "On the Move Laundry" : "Afrotrack"], ["Registration number", ""], ["VAT number", ""], ["VAT rate %", "15"], ["Address", ""], ["Phone", ""], ["Website", ""], ["Currency", ["ZAR"]], ["Time zone", ["Africa/Johannesburg"]], ["Business hours", "Mon–Fri 08:00–17:00"]]],
    users: ["Users"],
    roles: ["Roles and permissions"],
    security: ["Sign-in and security", [["Require two-step sign-in", true], ["Minimum password length", "12"], ["Sign out after idle minutes", "30"], ["Keep audit history (months)", "24"]]],
    comms: ["Communication"],
    mail: ["Mail", [["Outgoing server (SMTP)", ""], ["SMTP port", "587"], ["Encryption", ["STARTTLS", "TLS"]], ["Incoming server (IMAP)", ""], ["IMAP port", "993"], ["Mailbox username", ""], ["From name", otml ? "On the Move Laundry" : "Afrotrack"], ["From address", ""], ["Reply-to address", ""], ["Email signature", "Kind regards\nThe team"]], "The mailbox password is set on the server, not here."],
    whatsapp: ["WhatsApp", [["Display name", ""], ["Business number", ""], ["Meta business portfolio ID", ""], ["WhatsApp account ID", ""], ["Messaging account ID", ""], ["Phone number ID", ""], ["Template language", ["English"]], ["Require opt-in before we message first", true], ["Out-of-hours auto reply", "Thanks for your message. We will reply when we open."]], "After 24 hours without a customer message, only Meta-approved templates can be sent. The access token is set on the server."],
    log: ["Message log"],
    crm: ["CRM", [["Pipeline stages", otml ? "Booked\nCollected\nCleaning\nOut for delivery\nDelivered" : "New lead\nContacted\nQuoted\nInstall booked\nActive client"], ["Lead sources", "Website\nWhatsApp\nPhone\nReferral"], ["Assign new records", ["Manually", "In turn", "By area"]], ["Follow up after (days)", "2"], ["Warn about duplicate phone or email", true], ["Reasons for lost work", "Price\nNo reply\nOutside service area"]]],
    documents: ["Document setup", [[otml ? "Booking number prefix" : "Lead number prefix", otml ? "OTM-" : "AFT-"], ["Quote prefix", "QUO-"], ["Invoice prefix", "INV-"], ["Next invoice number", "1001"], ["Quote valid for (days)", "14"], ["Payment due (days)", "7"], ["Banking details", "Bank\nAccount number\nBranch code"], ["Document footer", ""], ["Terms and conditions", ""]]],
    payments: ["Payments", [["Payment provider", ["Not chosen", "PayFast", "Yoco", "Peach Payments", "Ozow"]], ["Accept EFT", true], ["Deposit required %", "0"], ["Payment reminder after (days)", "3"]]],
    operations: otml
      ? ["Bookings and delivery", [["Minimum job fee (R)", "450"], ["Same-day surcharge (R)", "1000"], ["Same-day cut-off", "11:00"], ["Pick-up slot length (minutes)", "60"], ["Jobs per slot", "4"], ["Service areas", "Sandton\nRosebank\nFourways\nRandburg\nMidrand"]]]
      : ["Installations and trackers", [["Installs per day", "4"], ["Notice needed (days)", "2"], ["Installer regions", "Gauteng\nWestern Cape"], ["Customer portal address", ""]]],
    privacy: ["Privacy (POPIA)", [["Information officer", ""], ["Information officer email", ""], ["Marketing only with consent", true], ["Opt-out wording", "Reply STOP to unsubscribe."], ["Delete inactive records after (months)", "36"]], "Ask your legal adviser to confirm the consent wording and retention periods."]
  };
  const EVENTS = otml ? ["Booking confirmed", "Driver on the way", "Laundry ready", "Delivered", "Payment reminder", "Marketing"]
    : ["Enquiry received", "Quote sent", "Install booked", "Install reminder", "Payment reminder", "Marketing"];
  const PERMS = ["View records", "Edit records", "Send messages", "Payments", "Manage settings"];
  const LOG = [["Out", "Email", "customer@example.com", otml ? "Booking confirmed" : "Your quote", "Delivered"], ["In", "WhatsApp", "Sample customer", "Can you come tomorrow?", "Unread"], ["Out", "WhatsApp", "Sample customer", "Reminder", "Failed"], ["In", "Email", "info@example.com", "Question about pricing", "Read"]];

  let data = {}, tab = "company", filter = "All", saved = "";
  try { data = JSON.parse(localStorage.getItem(key)) || {}; } catch (e) {}
  const keep = () => { try { localStorage.setItem(key, JSON.stringify(data)); return true; } catch (e) { return false; } };
  const users = () => data.users || [["Sample Owner", "owner@example.com", "Owner"]];

  function field([label, def, ], values) {
    const v = values[label] ?? (Array.isArray(def) ? def[0] : def), n = esc(label);
    if (typeof def === "boolean") return `<label class="check"><input type="checkbox" name="${n}" ${v ? "checked" : ""}>${n}</label>`;
    const control = Array.isArray(def) ? `<select name="${n}">${def.map((o) => `<option ${o === v ? "selected" : ""}>${o}</option>`).join("")}</select>`
      : String(def).includes("\n") || /footer|Terms/.test(label) ? `<textarea name="${n}" rows="4">${esc(v)}</textarea>`
      : `<input name="${n}" value="${esc(v)}">`;
    return `<label>${n}${control}</label>`;
  }
  function matrix(rows, cols, values, on) {
    return `<div class="scroll"><table class="matrix"><thead><tr><th></th>${cols.map((c) => `<th>${c}</th>`).join("")}</tr></thead><tbody>${rows.map((r) =>
      `<tr><td>${r}</td>${cols.map((c) => { const n = `${r}|${c}`; return `<td><input type="checkbox" aria-label="${r}: ${c}" name="${n}" ${(values[n] ?? on(r, c)) ? "checked" : ""}></td>`; }).join("")}</tr>`).join("")}</tbody></table></div>`;
  }
  const save = '<button class="btn solid">Save settings</button>';

  function body() {
    const [title, fields, note] = TABS[tab], v = data[tab] || {};
    const head = `<h2>${title}</h2>`;
    if (fields) return `${head}${note ? `<p class="muted">${note}</p>` : ""}<form><div class="fields">${fields.map((f) => field(f, v)).join("")}</div><p>${save}</p></form>`;
    if (tab === "users") return `${head}<p class="muted">No invitations are sent in this preview.</p>${users().map(([n, m, r], i) =>
      `<div class="row"><span><b>${esc(n)}</b><small>${esc(m)} · ${esc(r)}</small></span>${i ? `<button type="button" class="btn" data-remove="${i}">Remove</button>` : ""}</div>`).join("")}
      <form><div class="fields">${field(["Name", ""], {})}${field(["Email", ""], {})}${field(["Role", roles.slice(1)], {})}</div><p><button class="btn solid">Add user</button></p></form>`;
    if (tab === "roles") return `${head}<form>${roles.map((role) => `<fieldset><legend>${role}</legend>${PERMS.map((p) => {
      const n = `${role}|${p}`, on = v[n] ?? (role === "Owner" || p === "View records" || (role === "Manager" && p !== "Manage settings") || (role === "Finance" && p === "Payments") || (role === "Sales" && p !== "Payments" && p !== "Manage settings"));
      return `<label class="check"><input type="checkbox" name="${n}" ${on ? "checked" : ""} ${role === "Owner" ? "disabled" : ""}>${p}</label>`;
    }).join("")}</fieldset>`).join("")}<p>${save}</p></form>`;
    if (tab === "comms") return `${head}<p class="muted">Choose how customers hear from us for each event.</p><form>${matrix(EVENTS, ["Email", "WhatsApp", "SMS"], v, (r, c) => r !== "Marketing" && c !== "SMS")}
      <div class="fields">${field(["Quiet hours", "18:00–08:00"], v)}${field(["Alert staff about new enquiries at", ""], v)}</div><p>${save}</p></form>`;
    const rows = LOG.filter((r) => filter === "All" || r[0] === filter || r[1] === filter);
    return `${head}<p class="muted">Sample messages. Real incoming and outgoing mail will appear once mail and WhatsApp are connected.</p>
      <div class="chips">${["All", "In", "Out", "Email", "WhatsApp"].map((f) => `<button type="button" class="btn" data-filter="${f}" aria-pressed="${f === filter}">${f}</button>`).join("")}</div>
      ${rows.map(([d, ch, who, subject, state]) => `<div class="row"><span><b>${subject}</b><small>${d === "In" ? "From" : "To"} ${who} · ${ch}</small></span><span class="end">${state}</span></div>`).join("")}`;
  }

  function draw() {
    root.innerHTML = `<nav class="tabs" aria-label="Settings sections">${Object.entries(TABS).map(([k, t]) =>
      `<button type="button" class="btn" data-tab="${k}" aria-pressed="${k === tab}">${t[0]}</button>`).join("")}</nav>
      <div class="card panel">${body()}<p class="notice" role="status">${saved}</p><p class="muted">Preview: saved in this browser only. Nothing is sent or enforced yet.</p></div>`;
    saved = "";
  }
  root.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    if (b.dataset.tab) tab = b.dataset.tab;
    else if (b.dataset.filter) filter = b.dataset.filter;
    else if (b.dataset.remove) { data.users = users().filter((_, i) => i !== +b.dataset.remove); keep(); }
    else return;
    draw();
  });
  root.addEventListener("submit", (e) => {
    e.preventDefault();
    const values = Object.fromEntries([...e.target.elements].filter((x) => x.name).map((x) => [x.name, x.type === "checkbox" ? x.checked : x.value.trim()]));
    if (tab === "users") {
      if (!values.Name || !/^\S+@\S+\.\S+$/.test(values.Email)) { e.target.querySelector("input").focus(); root.querySelector(".notice").textContent = "Enter a name and a valid email"; return; }
      data.users = [...users(), [values.Name, values.Email, values.Role]];
    } else data[tab] = values;
    saved = keep() ? "Saved" : "This browser would not save the change";
    draw();
  });
  draw();
}
