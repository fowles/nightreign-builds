// Nightreign Build Workshop: browse build files, swap relics, save loadouts.
"use strict";

const RALLY = "Partial HP Restoration upon Post-Damage Attacks";
const COLOR_NAMES = { R: "Red", G: "Green", B: "Blue", Y: "Yellow", W: "White" };
const SIDES = ["normal", "deep"];
const SIDE_KIND = { normal: "standard", deep: "deep" };
const PAGE = 120;
// Filter defaults. The URL carries only the values that differ from these.
const PICKER_DEFAULTS = {
  q: "", tags: "hide-others", maxCurses: "any", hideDormant: false, hideUnverified: false,
  hideUsed: true, anyColor: false, sort: "score",
};
const RELIC_DEFAULTS = { q: "", color: "", kind: "", tags: "all", maxCurses: "any", sort: "id", nightfarer: "" };

const S = {
  relics: [],
  byId: new Map(),
  builds: [],
  loadouts: new Map(), // loadout id -> {build, lo}
  usage: new Map(), // relic id -> [loadout ids]
  vessels: new Map(), // nightfarer -> [vessel]
  nightfarers: [],
  drafts: new Map(), // loadout id -> editor state
  cur: null, // editor state
  slot: null, // {side, i} being picked
  picker: { ...PICKER_DEFAULTS, limit: PAGE },
  relicView: { ...RELIC_DEFAULTS, limit: PAGE },
  view: { kind: "home", arg: null }, // what the URL's path names
  routed: null, // the hash the page last showed or wrote
  scorers: new Map(), // nightfarer -> [{label, scorer}]
  deltas: { key: null, map: null }, // picker: score change per candidate id
  scoreSeq: 0,
  stacking: new Map(), // scorer key -> {families: Set, rallyPair: [tier, tier]}
};

// ------------------------------------------------------------------ utils

const $ = (sel, root = document) => root.querySelector(sel);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

async function api(path, opts = {}) {
  const res = await fetch(path, {
    ...opts,
    headers: opts.body ? { "Content-Type": "application/json" } : undefined,
  });
  const ctype = res.headers.get("Content-Type") || "";
  const body = ctype.includes("json") ? await res.json() : await res.text();
  if (!res.ok) {
    const err = new Error(body && body.error ? body.error : res.statusText);
    err.status = res.status;
    throw err;
  }
  return body;
}

function toast(msg, kind = "") {
  const t = $("#toast");
  t.textContent = msg;
  t.className = kind;
  t.hidden = false;
  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => (t.hidden = true), 3500);
}

const fits = (slotColor, relic) => slotColor === "W" || relic.color === slotColor;
const fmt = (x) => (x == null ? "—" : (Math.round(x * 10) / 10).toFixed(1));

// ------------------------------------------------------------------ loading

async function loadAll() {
  const [relics, builds, nightfarers] = await Promise.all([
    api("/api/relics"), api("/api/builds"), api("/api/nightfarers"),
  ]);
  S.relics = relics;
  S.byId = new Map(relics.map((r) => [r.id, r]));
  S.nightfarers = nightfarers;
  setBuilds(builds);
}

function setBuilds(builds) {
  S.builds = builds;
  S.loadouts = new Map();
  S.usage = new Map();
  for (const b of builds) {
    for (const lo of b.loadouts) {
      S.loadouts.set(lo.id, { build: b, lo });
      for (const rid of [...lo.normal, ...lo.deep]) {
        if (!rid) continue;
        if (!S.usage.has(rid)) S.usage.set(rid, []);
        S.usage.get(rid).push(lo.id);
      }
    }
  }
}

async function scorersFor(nf) {
  if (!S.scorers.has(nf)) S.scorers.set(nf, await api(`/api/scorers?nightfarer=${encodeURIComponent(nf)}`));
  return S.scorers.get(nf);
}

const scorerKey = (sc) => JSON.stringify(sc);
const loadoutBody = (st, which = st) => ({
  normal_colors: st.normal_colors, deep_colors: st.deep_colors, normal: which.normal, deep: which.deep,
});

/** Re-score the editor's loadout (and, once, its original slots); re-render the summary when done. */
async function rescore(st) {
  if (!st.scorer) {
    st.live = null;
    return;
  }
  // Only the newest request may update the editor; an older one can land later.
  const seq = ++S.scoreSeq;
  const scorer = st.scorer;
  const key = scorerKey(scorer);
  st.pending = true;
  if (S.cur === st && $("#summary .total")) $("#summary .total").classList.add("pending");
  try {
    const jobs = [api("/api/score", { method: "POST", body: JSON.stringify({ scorer, loadout: loadoutBody(st) }) })];
    if (!st.liveBase || st.liveBase.key !== key) {
      jobs.push(api("/api/score", { method: "POST", body: JSON.stringify({ scorer, loadout: loadoutBody(st, st.original) }) }));
    }
    const [live, base] = await Promise.all(jobs);
    // The original slots' score belongs to the scorer it was requested with.
    if (base && st.scorer && scorerKey(st.scorer) === key) st.liveBase = { key, ...base };
    if (seq !== S.scoreSeq) return;
    st.live = live;
    if (live.stacking && !S.stacking.has(key)) {
      // First score under this scorer: redraw the slots so stacking effects drop their "also" tags.
      S.stacking.set(key, { families: new Set(live.stacking), rallyPair: live.rally_pair || [] });
      if (S.cur === st && !S.slot) renderEditor(S.vessels.get(st.nightfarer) || []);
    }
  } catch (err) {
    if (seq !== S.scoreSeq) return;
    st.live = { error: err.message };
  }
  st.pending = false;
  if (S.cur === st && $("#summary")) $("#summary").innerHTML = summaryHtml(st);
}

async function vesselsFor(nf) {
  if (!S.vessels.has(nf)) S.vessels.set(nf, await api(`/api/vessels/${encodeURIComponent(nf)}`));
  return S.vessels.get(nf);
}

// ------------------------------------------------------------------ sidebar

function loadoutLabel(lo) {
  const total = lo.score ? fmt(lo.score.total) : "";
  return `${esc(lo.vessel || "No vessel")}${total ? ` <span class="num">${total}</span>` : ""}`;
}

// A script build file holds many loadouts (every vessel of every run); the
// sidebar shows only its best one by sustain, by damage and by total.
// One loadout that wins several picks gets one row tagged with all of them.
const PICKS = [["overall", "total"], ["damage", "damage"], ["sustain", "sustain"]];

function bestBy(loadouts, key) {
  const val = (lo, k) => lo.score?.[k] ?? -Infinity;
  return loadouts.reduce((best, lo) =>
    !best || val(lo, key) > val(best, key) || (val(lo, key) === val(best, key) && val(lo, "total") > val(best, "total"))
      ? lo : best, null);
}

/** Flat sidebar rows: {label, tag, build, lo}, sorted by build name. */
function sidebarRows() {
  const rows = [];
  for (const b of S.builds) {
    const stem = b.id.split(":")[1];
    if (b.source === "script" && b.loadouts.some((l) => l.score)) {
      const byLo = new Map();
      for (const [tag, key] of PICKS) {
        const lo = bestBy(b.loadouts, key);
        if (!byLo.has(lo.id)) byLo.set(lo.id, { label: stem, tags: [], build: b, lo });
        byLo.get(lo.id).tags.push(tag);
      }
      for (const row of byLo.values()) rows.push({ ...row, tag: row.tags.join(", ") });
    } else {
      const many = b.loadouts.length > 1;
      b.loadouts.forEach((lo) => rows.push({
        label: stem, tag: b.source === "saved" ? "saved" : lo.variant, build: b, lo, vessel: many,
      }));
    }
  }
  return rows.sort((a, b) => a.label.localeCompare(b.label));
}

function renderSidebar() {
  const f = $("#build-filter").value.trim().toLowerCase();
  const active = S.cur && S.cur.loadoutId;
  let html = "";
  for (const row of sidebarRows()) {
    const { build: b, lo } = row;
    if (f && ![row.label, row.tag, b.name, b.nightfarer, lo.vessel, lo.variant].join(" ").toLowerCase().includes(f)) continue;
    const dirty = S.drafts.has(lo.id) && isDirty(S.drafts.get(lo.id));
    const total = lo.score ? `<span class="num">${fmt(lo.score.total)}</span>` : "";
    const title = `${b.name} · ${lo.variant ? lo.variant + " · " : ""}${lo.vessel || "No vessel"}`;
    html += `<li><a href="#/l/${encodeURIComponent(lo.id)}" class="${lo.id === active ? "active" : ""}" title="${esc(title)}">` +
      `<span class="name">${esc(row.label)}</span>${row.tag ? `<span class="pick">[${esc(row.tag)}]</span>` : ""}` +
      `${row.vessel ? `<span class="name muted">${esc(lo.vessel || "No vessel")}</span>` : ""}` +
      `${dirty ? ' <span class="dirty" title="unsaved changes">●</span>' : ""}${total}</a></li>`;
  }
  $("#build-list").innerHTML = html ? `<ul>${html}</ul>` : '<p class="muted">No builds match.</p>';
}

// ------------------------------------------------------------------ editor state

function editorFromLoadout(id) {
  if (S.drafts.has(id)) return S.drafts.get(id);
  const hit = S.loadouts.get(id);
  if (!hit) return null;
  const { build, lo } = hit;
  const st = {
    loadoutId: id,
    buildId: build.id,
    source: build.source,
    buildName: build.name,
    variant: lo.variant,
    writeup: build.writeup,
    nightfarer: build.nightfarer,
    vessel: lo.vessel,
    normal_colors: lo.normal_colors,
    deep_colors: lo.deep_colors,
    normal: [...lo.normal],
    deep: [...lo.deep],
    score: lo.score,
    scorer: lo.scorer || build.scorer || null,
    live: null, // live score of the current slots
    liveBase: null, // live score of the original slots
    notes: build.notes || "",
    based_on: build.based_on || { build: build.name, loadout: id },
    original: { vessel: lo.vessel, normal: [...lo.normal], deep: [...lo.deep] },
    saveName: build.source === "saved" ? build.name : "",
  };
  S.drafts.set(id, st);
  return st;
}

function blankEditor(nf) {
  const id = `new:${nf}`;
  if (S.drafts.has(id)) return S.drafts.get(id);
  const st = {
    loadoutId: id, buildId: null, source: "new", buildName: `New ${nf} build`, variant: null, writeup: null,
    nightfarer: nf, vessel: null, normal_colors: "WWW", deep_colors: "WWW",
    normal: [null, null, null], deep: [null, null, null], score: null, scorer: null, live: null, liveBase: null,
    notes: "", based_on: null,
    original: { vessel: null, normal: [null, null, null], deep: [null, null, null] }, saveName: "",
  };
  S.drafts.set(id, st);
  return st;
}

function isDirty(st) {
  return st.vessel !== st.original.vessel ||
    SIDES.some((s) => st[s].some((rid, i) => rid !== st.original[s][i]));
}

function changedSlot(st, side, i) {
  return st[side][i] !== st.original[side][i];
}

function loadoutRelics(st, except) {
  const out = [];
  for (const side of SIDES) {
    st[side].forEach((rid, i) => {
      if (rid && !(except && except.side === side && except.i === i)) out.push({ side, i, relic: S.byId.get(rid) || null, rid });
    });
  }
  return out;
}

/** family -> [slot labels] for every relic in the loadout, optionally skipping one slot. */
function familyMap(st, except) {
  const m = new Map();
  for (const { side, i, relic } of loadoutRelics(st, except)) {
    if (!relic) continue;
    for (const e of relic.effects) {
      if (!m.has(e.family)) m.set(e.family, []);
      m.get(e.family).push({ label: slotLabel(st, side, i), tier: e.tier });
    }
  }
  return m;
}

/** The loadout's scorer's stacking rules, once a score under it has come back. */
function stackingFor(st) {
  return st.scorer ? S.stacking.get(scorerKey(st.scorer)) : undefined;
}

/** Whether effect e and a copy of its family elsewhere both count (so "also on" isn't worth flagging). */
function stacksWith(e, other, stacking) {
  if (!stacking) return false;
  if (stacking.families.has(e.family)) return true;
  const [a, b] = stacking.rallyPair;
  return e.family === RALLY && ((e.tier === a && other.tier === b) || (e.tier === b && other.tier === a));
}

function slotLabel(st, side, i) {
  return `${side === "normal" ? "Normal" : "Deep"} ${st[side + "_colors"][i]}`;
}

/** Re-seat relics after a vessel change: keep each relic in a slot that still fits it. */
function reseat(st, normalColors, deepColors) {
  const dropped = [];
  const next = { normal_colors: normalColors, deep_colors: deepColors };
  for (const side of SIDES) {
    const colors = next[side + "_colors"];
    const slots = [null, null, null];
    const relics = st[side].filter(Boolean).map((rid) => S.byId.get(rid) || { id: rid, color: "?" });
    // Exact color first, then white slots.
    for (const pass of ["exact", "white"]) {
      for (const r of [...relics]) {
        const i = [0, 1, 2].find((k) => !slots[k] && (pass === "exact" ? colors[k] === r.color : colors[k] === "W"));
        if (i !== undefined) {
          slots[i] = r.id;
          relics.splice(relics.indexOf(r), 1);
        }
      }
    }
    dropped.push(...relics.map((r) => r.id));
    next[side] = slots;
  }
  Object.assign(st, next);
  return dropped;
}

// ------------------------------------------------------------------ relic rendering

function effectHtml(e, ctx, slotLabelSelf) {
  const cls = ["effect"];
  const badges = [];
  if (e.tag && ctx.nightfarer && e.tag !== ctx.nightfarer) {
    cls.push("wasted");
    badges.push(`<span class="badge wasted" title="tagged for ${esc(e.tag)}; wasted on ${esc(ctx.nightfarer)}">${esc(e.tag)} only</span>`);
  }
  if (e.dormant) badges.push(`<span class="badge dormant" title="changes weapon drops">Dormant</span>`);
  if (ctx.unverified && ctx.unverified.includes(e.text)) badges.push(`<span class="badge unverified" title="scanner wasn't sure of this text">unverified</span>`);
  if (e.family === RALLY) badges.push(`<span class="badge rally">rally</span>`);
  const dupes = (ctx.families && ctx.families.get(e.family) || []).filter((d) => !stacksWith(e, d, ctx.stacking)).map((d) => d.label);
  if (dupes.length) {
    badges.push(`<span class="badge dup" title="also on ${esc(dupes.join(", "))}">also ${esc(dupes.join(", "))}</span>`);
  }
  const curse = e.curse ? `<div class="curse" title="curse attached to this effect">⚠ ${esc(e.curse)}</div>` : "";
  return `<li class="${cls.join(" ")}"><span class="etext" data-family="${esc(e.family)}" title="find relics with this effect">${esc(e.text)}</span>${badges.join("")}${curse}</li>`;
}

function relicHtml(r, ctx = {}) {
  if (!r) return `<div class="relic missing">Relic not in the DB</div>`;
  const curses = r.effects.filter((e) => e.curse).length;
  const used = S.usage.get(r.id) || [];
  return `
    <div class="relic">
      <div class="relic-head">
        <span class="chip c-${r.color}" title="${COLOR_NAMES[r.color]}"></span>
        <span class="rid" data-rid="${r.id}">${r.id}</span>
        <span class="rname">${esc(r.name)}</span>
        ${r.kind === "deep" ? '<span class="badge kind">deep</span>' : ""}
        ${curses ? `<span class="badge cursecount">${curses} curse${curses > 1 ? "s" : ""}</span>` : ""}
        ${ctx.showUsage && used.length ? `<span class="badge usage" title="${esc(used.join(", "))}">in ${used.length} loadout${used.length > 1 ? "s" : ""}</span>` : ""}
      </div>
      <ul class="effects">${r.effects.map((e) => effectHtml(e, { ...ctx, unverified: r.unverified })).join("")}</ul>
    </div>`;
}

// ------------------------------------------------------------------ editor view

async function showEditor(st) {
  S.cur = st;
  const [vessels, scorers] = st.nightfarer ? await Promise.all([vesselsFor(st.nightfarer), scorersFor(st.nightfarer)]) : [[], []];
  if (!st.scorer && scorers.length) st.scorer = scorers[0].scorer;
  renderEditor(vessels);
  renderSidebar();
  rescore(st);
}

function summaryHtml(st) {
  const items = loadoutRelics(st);
  const relics = items.map((x) => x.relic).filter(Boolean);
  const curses = [];
  const dormant = [];
  const unverified = [];
  const wasted = [];
  let rally = false;
  for (const { side, i, relic } of items) {
    if (!relic) continue;
    for (const e of relic.effects) {
      if (e.curse) curses.push(e.curse);
      if (e.dormant) dormant.push(e.dormant);
      if (e.family === RALLY) rally = true;
      if (e.tag && e.tag !== st.nightfarer) wasted.push(e.text);
    }
    for (const u of relic.unverified) unverified.push(`${relic.id}: ${u}`);
  }
  const counts = {};
  curses.forEach((c) => (counts[c] = (counts[c] || 0) + 1));
  const repeated = Object.entries(counts).filter(([, n]) => n > 1);
  const empty = SIDES.reduce((n, s) => n + st[s].filter((x) => !x).length, 0);
  const live = st.live;
  const base = st.liveBase;
  const signed = (x) => (x > 0 ? "+" : x < 0 ? "−" : "±") + fmt(Math.abs(x));
  const part = (k) => {
    const d = base && live ? live[k] - base[k] : 0;
    return `<span>${k} ${fmt(live[k])}${Math.abs(d) >= 0.05 ? ` <span class="delta ${d > 0 ? "up" : "down"}">${signed(d)}</span>` : ""}</span>`;
  };
  let scoreHtml;
  if (!st.scorer) {
    scoreHtml = `<div class="score muted">No scorer for this build: pick one above to score it.</div>`;
  } else if (!live) {
    scoreHtml = `<div class="score muted">Scoring…</div>`;
  } else if (live.error) {
    scoreHtml = `<div class="score error">Couldn't score: ${esc(live.error)}</div>`;
  } else {
    const d = base ? live.total - base.total : 0;
    const stored = st.score && Math.abs(st.score.total - (base ? base.total : live.total)) >= 0.05
      ? ` · script file says ${fmt(st.score.total)}` : "";
    scoreHtml = `
      <div class="score">
        <span class="total${st.pending ? " pending" : ""}" title="${st.pending ? "re-scoring…" : ""}">${fmt(live.total)}</span>
        ${Math.abs(d) >= 0.05 ? `<span class="delta big ${d > 0 ? "up" : "down"}" title="vs. the loadout as opened">${signed(d)}</span>` : ""}
        ${part("damage")}${part("sustain")}${part("utility")}${part("penalties")}
        <span class="muted" title="${esc(JSON.stringify(st.scorer.params))}">scored as ${esc(st.scorer.config)}${base && Math.abs(d) >= 0.05 ? ` · was ${fmt(base.total)}` : ""}${stored}</span>
      </div>`;
  }
  const checks = live && !live.error ? [
    ...live.broken.map((b) => `<span class="fact bad" title="a requirement of this build">Breaks: ${esc(b)}</span>`),
    live.misfit.length ? `<span class="fact bad" title="wrong color or kind for its slot">Won't fit: ${esc(live.misfit.join(", "))}</span>` : "",
    live.duplicates.length ? `<span class="fact bad">Same relic twice: ${esc(live.duplicates.join(", "))}</span>` : "",
    live.unknown.length ? `<span class="fact bad" title="not active in the relic DB (sold?)">Not in DB: ${esc(live.unknown.join(", "))}</span>` : "",
  ].join("") : "";
  const report = live && !live.error && Object.keys(live.report || {}).length
    ? `<div class="report muted">${Object.entries(live.report).map(([k, v]) => `${esc(k)}: ${esc(typeof v === "object" ? JSON.stringify(v) : v)}`).join(" · ")}</div>`
    : "";
  return `
    ${scoreHtml}
    ${report}
    <div class="facts">
      ${checks}
      <span class="fact ${rally ? "ok" : "warn"}">${rally ? "Rally ✓" : "No rally"}</span>
      <span class="fact ${curses.length ? "" : "ok"}" title="${esc(curses.join("\n"))}">Curses: ${curses.length}</span>
      ${repeated.length ? `<span class="fact warn" title="same curse more than once">Repeated: ${esc(repeated.map(([c, n]) => `${c} ×${n}`).join(", "))}</span>` : ""}
      <span class="fact ${dormant.length ? "warn" : "ok"}">Dormant: ${dormant.length ? esc(dormant.join(", ")) : "none"}</span>
      ${dormant.length > 1 ? '<span class="fact warn">Several Dormant Powers dilute each other</span>' : ""}
      <span class="fact ${unverified.length ? "warn" : "ok"}" title="${esc(unverified.join("\n"))}">Unverified: ${unverified.length}</span>
      ${wasted.length ? `<span class="fact" title="${esc(wasted.join("\n"))}">Wasted tags: ${wasted.length}</span>` : ""}
      ${empty ? `<span class="fact warn">Empty slots: ${empty}</span>` : ""}
      <span class="fact">${relics.length} relics</span>
    </div>`;
}

function renderEditor(vessels) {
  const st = S.cur;
  const dirty = isDirty(st);
  const vesselOpts = vessels
    .map((v) => `<option value="${esc(v.name)}"${v.name === st.vessel ? " selected" : ""}>${esc(v.name)} — ${v.normal.split("").join(" ")} / ${v.deep.split("").join(" ")}</option>`)
    .join("");
  const knownVessel = vessels.some((v) => v.name === st.vessel);
  const scorers = S.scorers.get(st.nightfarer) || [];
  const curKey = st.scorer ? scorerKey(st.scorer) : "";
  const scorerOpts = (scorers.some((s) => scorerKey(s.scorer) === curKey) || !st.scorer ? "" :
    `<option value="${esc(curKey)}" selected>${esc(st.scorer.config)}</option>`) +
    (st.scorer ? "" : '<option value="">none</option>') +
    scorers.map((s) => `<option value="${esc(scorerKey(s.scorer))}"${scorerKey(s.scorer) === curKey ? " selected" : ""}>${esc(s.label)}</option>`).join("");
  const slotCards = (side) =>
    st[side].map((rid, i) => {
      const color = st[side + "_colors"][i];
      const picking = S.slot && S.slot.side === side && S.slot.i === i;
      const relic = rid ? S.byId.get(rid) : null;
      const families = familyMap(st, { side, i });
      const orig = st.original[side][i];
      return `
        <div class="slot${picking ? " picking" : ""}${changedSlot(st, side, i) ? " changed" : ""}" data-side="${side}" data-i="${i}">
          <div class="slot-head">
            <span class="chip c-${color}"></span><span>${slotLabel(st, side, i)}</span>
            <span class="spacer"></span>
            ${changedSlot(st, side, i) ? `<button class="link revert-slot" title="put back ${esc(orig || "empty")}">undo</button>` : ""}
            ${rid ? '<button class="link clear-slot" title="empty this slot">clear</button>' : ""}
            <button class="pick">${rid ? "Swap" : "Choose"}</button>
          </div>
          ${rid ? relicHtml(relic, { nightfarer: st.nightfarer, families, stacking: stackingFor(st) }) : '<div class="empty">Empty slot</div>'}
          ${changedSlot(st, side, i) && orig ? `<div class="was">was ${esc(orig)} ${esc(S.byId.get(orig)?.name || "")}</div>` : ""}
        </div>`;
    }).join("");

  $("#main").innerHTML = `
    <div class="editor">
      <header class="ed-head">
        <div>
          <h2>${esc(st.buildName)}${st.variant ? ` <span class="variant-tag">${esc(st.variant)}</span>` : ""}</h2>
          <div class="muted">
            ${esc(st.nightfarer || "")}
            ${st.writeup ? ` · <a href="#/writeup/${esc(st.writeup.replace(/\.md$/, ""))}">writeup</a>` : ""}
            ${st.source === "saved" && st.based_on ? ` · based on ${esc(st.based_on.build || "")}` : ""}
          </div>
        </div>
        <div class="ed-actions">
          <label>Score as <select id="scorer">${scorerOpts}</select></label>
          <label>Vessel <select id="vessel">${knownVessel ? "" : `<option value="">${esc(st.vessel || "choose a vessel")}</option>`}${vesselOpts}</select></label>
          <input id="save-name" placeholder="Save as…" value="${esc(st.saveName)}">
          <button id="save" class="primary">Save</button>
          ${dirty ? '<button id="revert">Revert all</button>' : ""}
          ${st.source === "saved" ? '<button id="delete" class="danger">Delete</button>' : ""}
        </div>
      </header>
      <div id="summary">${summaryHtml(st)}</div>
      <h3>Normal slots</h3>
      <div class="slots">${slotCards("normal")}</div>
      <h3>Deep slots</h3>
      <div class="slots">${slotCards("deep")}</div>
      <h3>Notes</h3>
      <textarea id="notes" rows="3" placeholder="Notes saved with the build">${esc(st.notes)}</textarea>
    </div>`;

  $("#vessel").onchange = async (ev) => {
    const v = vessels.find((x) => x.name === ev.target.value);
    if (!v) return;
    const dropped = reseat(st, v.normal, v.deep);
    st.vessel = v.name;
    if (dropped.length) toast(`Didn't fit the new vessel: ${dropped.join(", ")}`, "warn");
    if (S.slot) closePicker();
    showEditor(st);
  };
  $("#scorer").onchange = (ev) => {
    st.scorer = ev.target.value ? JSON.parse(ev.target.value) : null;
    st.live = null;
    st.liveBase = null;
    S.deltas = { key: null, map: null };
    $("#summary").innerHTML = summaryHtml(st);
    rescore(st);
    if (S.slot) renderPicker();
  };
  $("#save-name").oninput = (ev) => (st.saveName = ev.target.value);
  $("#notes").oninput = (ev) => (st.notes = ev.target.value);
  $("#save").onclick = () => saveCurrent();
  if ($("#revert")) $("#revert").onclick = () => {
    st.vessel = st.original.vessel;
    const v = vessels.find((x) => x.name === st.vessel);
    if (v) { st.normal_colors = v.normal; st.deep_colors = v.deep; }
    SIDES.forEach((s) => (st[s] = [...st.original[s]]));
    showEditor(st);
    if (S.slot) renderPicker();
  };
  if ($("#delete")) $("#delete").onclick = () => deleteCurrent();

  for (const el of document.querySelectorAll(".slot")) {
    const side = el.dataset.side;
    const i = +el.dataset.i;
    el.querySelector(".pick").onclick = () => openPicker(side, i);
    const clear = el.querySelector(".clear-slot");
    if (clear) clear.onclick = () => { st[side][i] = null; showEditor(st); if (S.slot) renderPicker(); };
    const rev = el.querySelector(".revert-slot");
    if (rev) rev.onclick = () => { st[side][i] = st.original[side][i]; showEditor(st); if (S.slot) renderPicker(); };
    for (const t of el.querySelectorAll(".etext")) {
      t.onclick = () => {
        openPicker(side, i, `e:"${t.dataset.family}"`);
      };
    }
  }
}

async function saveCurrent() {
  const st = S.cur;
  const name = (st.saveName || "").trim();
  if (!name) {
    toast("Give the build a name first.", "warn");
    $("#save-name").focus();
    return;
  }
  const body = {
    name,
    nightfarer: st.nightfarer,
    notes: st.notes,
    based_on: st.based_on,
    scorer: st.scorer,
    loadout: {
      vessel: st.vessel, normal_colors: st.normal_colors, deep_colors: st.deep_colors,
      normal: st.normal, deep: st.deep,
    },
  };
  const post = (overwrite) => api(`/api/saved${overwrite ? "?overwrite=1" : ""}`, { method: "POST", body: JSON.stringify(body) });
  let res;
  try {
    res = await post(false);
  } catch (err) {
    if (err.status !== 409) return toast(err.message, "error");
    if (!confirm(`${err.message}. Overwrite it?`)) return;
    try { res = await post(true); } catch (err2) { return toast(err2.message, "error"); }
  }
  S.drafts.delete(st.loadoutId);
  const newId = `${res.id}#0`;
  S.drafts.delete(newId);
  setBuilds(await api("/api/builds"));
  toast(`Saved as ${res.id.replace(/^saved:/, "")}`, "ok");
  if (location.hash === `#/l/${encodeURIComponent(newId)}`) route();
  else location.hash = `#/l/${encodeURIComponent(newId)}`;
}

async function deleteCurrent() {
  const st = S.cur;
  const slug = st.buildId.replace(/^saved:/, "");
  if (!confirm(`Delete the saved build "${st.buildName}" (builds/saved/${slug}.json)? This can't be undone.`)) return;
  try {
    await api(`/api/saved/${encodeURIComponent(slug)}`, { method: "DELETE" });
  } catch (err) {
    return toast(err.message, "error");
  }
  S.drafts.delete(st.loadoutId);
  setBuilds(await api("/api/builds"));
  toast("Deleted.", "ok");
  location.hash = "#/";
}

// ------------------------------------------------------------------ query language
//
// Words must all match (case-insensitive) somewhere on the relic. "quoted phrases"
// match as a unit, and a leading - excludes. Field prefixes narrow the match:
//   e: effect text   c: curse   n: name   tag: character tag   dormant: Dormant weapon
//   id: relic id     color: R/G/B/Y     has: curse | dormant | unverified | tag | rally

function parseQuery(q) {
  const out = [];
  const re = /(-?)(?:(\w+):)?("([^"]*)"?|\S+)/g;
  let m;
  while ((m = re.exec(q))) {
    const term = (m[4] !== undefined ? m[4] : m[3]).toLowerCase();
    if (!term && !m[2]) continue;
    out.push({ neg: m[1] === "-", field: (m[2] || "").toLowerCase(), term });
  }
  return out;
}

const FIELD = { e: "effect", effect: "effect", c: "curse", curse: "curse", n: "name", name: "name" };

function termMatches(r, { field, term }) {
  const f = FIELD[field] || field;
  switch (f) {
    case "effect": return r.effects.some((e) => e.text.toLowerCase().includes(term));
    case "curse": return r.effects.some((e) => e.curse && e.curse.toLowerCase().includes(term));
    case "name": return r.name.toLowerCase().includes(term);
    case "tag": return r.effects.some((e) => e.tag && e.tag.toLowerCase().includes(term));
    case "dormant": return r.effects.some((e) => e.dormant && (term === "any" || e.dormant.toLowerCase().includes(term)));
    case "id": return r.id.toLowerCase().includes(term);
    case "color": return r.color.toLowerCase() === term[0];
    case "has":
      if (term.startsWith("curse")) return r.effects.some((e) => e.curse);
      if (term.startsWith("dormant")) return r.effects.some((e) => e.dormant);
      if (term.startsWith("unverified")) return r.unverified.length > 0;
      if (term.startsWith("tag")) return r.effects.some((e) => e.tag);
      if (term.startsWith("rally")) return r.effects.some((e) => e.family === RALLY);
      return false;
    default: {
      if (!field && term === "rally") return r.effects.some((e) => e.family === RALLY);
      const hay = haystack(r);
      return hay.includes(field ? `${field}:${term}` : term);
    }
  }
}

const HAY = new WeakMap();
function haystack(r) {
  if (!HAY.has(r)) {
    HAY.set(r, [r.id, r.name, ...r.effects.flatMap((e) => [e.text, e.curse || ""])].join(" | ").toLowerCase());
  }
  return HAY.get(r);
}

function matchesQuery(r, terms) {
  return terms.every((t) => termMatches(r, t) !== t.neg);
}

function passesCommon(r, opts, nightfarer) {
  const tags = r.effects.filter((e) => e.tag).map((e) => e.tag);
  if (opts.tags === "hide-others" && nightfarer && tags.some((t) => t !== nightfarer)) return false;
  if (opts.tags === "only-mine" && !(nightfarer && tags.includes(nightfarer))) return false;
  if (opts.tags === "untagged" && tags.length) return false;
  if (opts.maxCurses !== "any" && r.effects.filter((e) => e.curse).length > +opts.maxCurses) return false;
  if (opts.hideDormant && r.effects.some((e) => e.dormant)) return false;
  if (opts.hideUnverified && r.unverified.length) return false;
  return true;
}

// ------------------------------------------------------------------ picker

function openPicker(side, i, query) {
  S.slot = { side, i };
  S.picker.limit = PAGE;
  if (query !== undefined) S.picker.q = query;
  showPickerPane();
  $("#picker-q").focus();
  syncUrl();
}

/** Show the picker for S.slot (already set) beside the editor. */
function showPickerPane() {
  $("#picker").hidden = false;
  document.body.classList.add("picking");
  renderEditor(S.vessels.get(S.cur.nightfarer) || []);
  renderPicker();
}

function closePicker() {
  closePickerQuiet();
  if (S.cur) renderEditor(S.vessels.get(S.cur.nightfarer) || []);
  syncUrl();
}

function candidates() {
  const st = S.cur;
  const { side, i } = S.slot;
  const p = S.picker;
  const color = st[side + "_colors"][i];
  // Every relic in the loadout, this slot's own included: the toggle hides them all or none.
  const used = new Map(loadoutRelics(st).map((x) => [x.rid, x.side === side && x.i === i ? "this slot" : slotLabel(st, x.side, x.i)]));
  const families = familyMap(st, S.slot);
  const terms = parseQuery(p.q);
  const deltas = S.deltas.key === deltaKey() ? S.deltas.map : null;
  const out = [];
  for (const r of S.relics) {
    if (r.kind !== SIDE_KIND[side]) continue;
    if (!p.anyColor && !fits(color, r)) continue;
    if (p.hideUsed && used.has(r.id)) continue;
    if (!passesCommon(r, p, st.nightfarer)) continue;
    if (!matchesQuery(r, terms)) continue;
    const fresh = r.effects.filter((e) => !families.has(e.family) && !(e.tag && e.tag !== st.nightfarer) && !e.dormant).length;
    const curses = r.effects.filter((e) => e.curse).length;
    const delta = deltas ? deltas[r.id] : undefined;
    out.push({ r, fresh, curses, families, delta, inSlot: used.get(r.id) });
  }
  const by = (k) => (x) => (x.delta === undefined ? -Infinity : x.delta[k]);
  const byDelta = (k) => (a, b) => by(k)(b) - by(k)(a) || by("total")(b) - by("total")(a) || b.fresh - a.fresh || a.r.id.localeCompare(b.r.id);
  const sorts = {
    score: byDelta("total"),
    damage: byDelta("damage"),
    sustain: byDelta("sustain"),
    new: (a, b) => b.fresh - a.fresh || a.curses - b.curses || a.r.id.localeCompare(b.r.id),
    curses: (a, b) => a.curses - b.curses || b.fresh - a.fresh || a.r.id.localeCompare(b.r.id),
    effects: (a, b) => b.r.effects.length - a.r.effects.length || a.curses - b.curses,
    id: (a, b) => a.r.id.localeCompare(b.r.id),
  };
  out.sort(sorts[DELTA_SORTS[p.sort] && !deltas ? "new" : p.sort] || sorts.new);
  return out;
}

/** Picker sorts by score change: sort key -> [delta part, column label]. */
const DELTA_SORTS = { score: ["total", "score"], damage: ["damage", "dmg"], sustain: ["sustain", "sust"] };

/** Identifies the loadout state and slot that picker deltas were computed for. */
function deltaKey() {
  const st = S.cur;
  if (!st || !st.scorer || !S.slot) return null;
  return JSON.stringify([st.scorer, st.normal, st.deep, st.normal_colors, st.deep_colors, S.slot, S.picker.anyColor]);
}

/** Fetch the score change of every relic that fits the open slot, then re-render the picker. */
async function fetchDeltas() {
  const key = deltaKey();
  if (!key || S.deltas.key === key || S.deltas.pending === key) return;
  const st = S.cur;
  const { side, i } = S.slot;
  const color = st[side + "_colors"][i];
  const ids = S.relics.filter((r) => r.kind === SIDE_KIND[side] && (S.picker.anyColor || fits(color, r))).map((r) => r.id);
  S.deltas.pending = key;
  try {
    const res = await api("/api/score/candidates", {
      method: "POST",
      body: JSON.stringify({ scorer: st.scorer, loadout: loadoutBody(st), slot: { side, i }, ids }),
    });
    if (deltaKey() !== key) return;
    S.deltas = { key, map: res.deltas };
    renderPicker(document.activeElement && document.activeElement.id === "picker-q");
  } catch (err) {
    toast(`Couldn't score candidates: ${err.message}`, "error");
  } finally {
    if (S.deltas.pending === key) S.deltas.pending = null;
  }
}

function filterControls(p, nightfarer, extra = "") {
  const opt = (v, label, cur) => `<option value="${v}"${String(cur) === String(v) ? " selected" : ""}>${label}</option>`;
  return `
    <input id="picker-q" type="search" value="${esc(p.q)}" placeholder='Search: words, "phrases", -exclude, e: c: tag: has:curse' autocomplete="off">
    <div class="controls">
      ${extra}
      <label>Tags <select data-k="tags">
        ${opt("all", "show all", p.tags)}
        ${nightfarer ? opt("hide-others", "hide other characters'", p.tags) : ""}
        ${nightfarer ? opt("only-mine", `only ${esc(nightfarer)}`, p.tags) : ""}
        ${opt("untagged", "untagged only", p.tags)}
      </select></label>
      <label>Max curses <select data-k="maxCurses">
        ${["any", 0, 1, 2, 3].map((v) => opt(v, v, p.maxCurses)).join("")}
      </select></label>
      <label><input type="checkbox" data-k="hideDormant"${p.hideDormant ? " checked" : ""}> hide Dormant</label>
      <label><input type="checkbox" data-k="hideUnverified"${p.hideUnverified ? " checked" : ""}> hide unverified</label>
    </div>`;
}

let redrawing = false; // redraw() is replacing the search box

/**
 * Replace root's contents. With keepFocus, the new search box gets the focus
 * and caret back; losing the old box that way doesn't end a search.
 */
function redraw(root, html, keepFocus) {
  const caret = keepFocus ? $("#picker-q")?.selectionStart : null;
  redrawing = true;
  try {
    root.innerHTML = html;
    if (keepFocus) {
      const q = $("#picker-q");
      q.focus();
      if (caret != null) q.setSelectionRange(caret, caret);
    }
  } finally {
    redrawing = false;
  }
}

function bindControls(root, state, rerender) {
  const q = $("#picker-q", root);
  q.oninput = () => { state.q = q.value; state.limit = PAGE; rerender(true); syncUrl({ typing: true }); };
  q.onblur = () => { if (!redrawing) commitTyping(); };
  for (const el of root.querySelectorAll("[data-k]")) {
    el.onchange = () => {
      state[el.dataset.k] = el.type === "checkbox" ? el.checked : el.value;
      state.limit = PAGE;
      rerender(false);
      syncUrl();
    };
  }
}

function renderPicker(keepFocus = false) {
  const st = S.cur;
  if (!S.slot || !st) return;
  const { side, i } = S.slot;
  const p = S.picker;
  const list = candidates();
  const color = st[side + "_colors"][i];
  const extra = `
    <label><input type="checkbox" data-k="hideUsed"${p.hideUsed ? " checked" : ""}> hide relics in loadout</label>
    <label><input type="checkbox" data-k="anyColor"${p.anyColor ? " checked" : ""}> ignore slot color</label>
    <label>Sort <select data-k="sort">
      ${st.scorer ? Object.keys(DELTA_SORTS).map((k) => `<option value="${k}"${p.sort === k ? " selected" : ""}>${k} change</option>`).join("") : ""}
      <option value="new"${p.sort === "new" ? " selected" : ""}>most new effects</option>
      <option value="curses"${p.sort === "curses" ? " selected" : ""}>fewest curses</option>
      <option value="effects"${p.sort === "effects" ? " selected" : ""}>most effects</option>
      <option value="id"${p.sort === "id" ? " selected" : ""}>relic id</option>
    </select></label>`;
  const head = `
    <header>
      <h2><span class="chip c-${color}"></span> ${slotLabel(st, side, i)}</h2>
      <span class="muted">${SIDE_KIND[side]} relics${color === "W" || p.anyColor ? ", any color" : `, ${COLOR_NAMES[color]}`}</span>
      <span class="spacer"></span>
      <button id="picker-close" title="close (Esc)">✕</button>
    </header>
    ${filterControls(p, st.nightfarer, extra)}
    <div class="count">${list.length} match${list.length === 1 ? "" : "es"}.${st.scorer ? ` Score, damage and sustain changes are the loadout's if the relic goes here, scored as ${esc(st.scorer.config)}. Click one to sort by it.` : ""} "New" counts effects not already in the other five slots.</div>`;
  const deltaHtml = (d) => {
    if (!st.scorer) return "";
    if (d === undefined) return '<span class="delta muted" title="scoring…">…</span>';
    const cells = Object.entries(DELTA_SORTS).map(([k, [part, label]]) => {
      const x = d[part];
      const cls = `${x > 0.05 ? "up" : x < -0.05 ? "down" : ""}${p.sort === k ? " sorted" : ""}`;
      return `<button class="delta ${cls}" data-sort="${k}" title="${part} change if used here (click to sort)"><span class="dlabel">${label}</span>${x > 0 ? "+" : x < 0 ? "−" : "±"}${fmt(Math.abs(x))}</button>`;
    });
    return `<div class="deltas">${cells.join("")}</div>`;
  };
  const useBtn = (inSlot) =>
    inSlot === "this slot" ? '<button class="use" disabled title="already in this slot">In slot</button>'
      : inSlot ? `<button class="use" title="swap with ${esc(inSlot)}">Swap</button>`
      : '<button class="use">Use</button>';
  const rows = list.slice(0, p.limit).map(({ r, fresh, families, delta, inSlot }) => `
    <div class="cand${!fits(color, r) ? " offcolor" : ""}" data-rid="${r.id}">
      <div class="cand-side">${useBtn(inSlot)}${deltaHtml(delta)}<span class="fresh" title="effects not already in the other five slots">+${fresh} new</span></div>
      ${relicHtml(r, { nightfarer: st.nightfarer, families, stacking: stackingFor(st), showUsage: true })}
    </div>`).join("");
  const more = list.length > p.limit ? `<button id="more">Show ${Math.min(PAGE, list.length - p.limit)} more</button>` : "";
  const root = $("#picker");
  redraw(root, `${head}<div class="cands">${rows}${more}</div>`, keepFocus);
  bindControls(root, p, (focus) => renderPicker(focus));
  $("#picker-close").onclick = closePicker;
  fetchDeltas();
  if ($("#more")) $("#more").onclick = () => { p.limit += PAGE; renderPicker(); };
  for (const el of root.querySelectorAll(".cand")) {
    el.querySelector(".use").onclick = () => useRelic(el.dataset.rid);
    for (const b of el.querySelectorAll(".delta[data-sort]")) {
      b.onclick = () => { p.sort = b.dataset.sort; p.limit = PAGE; renderPicker(); syncUrl(); };
    }
    for (const t of el.querySelectorAll(".etext")) {
      t.onclick = () => { p.q = `e:"${t.dataset.family}"`; p.limit = PAGE; renderPicker(true); syncUrl(); };
    }
  }
}

function useRelic(rid) {
  const st = S.cur;
  const { side, i } = S.slot;
  const r = S.byId.get(rid);
  const color = st[side + "_colors"][i];
  if (!fits(color, r) && !confirm(`${rid} is ${COLOR_NAMES[r.color]}, but this slot is ${COLOR_NAMES[color]}. It won't fit in the game. Use it anyway?`)) return;
  // If the relic sits in another slot, swap the two.
  const j = st[side].indexOf(rid);
  if (j >= 0 && j !== i) st[side][j] = st[side][i];
  st[side][i] = rid;
  showEditor(st);
  renderPicker();
}

// ------------------------------------------------------------------ relics browser

function renderRelics(keepFocus = false) {
  S.cur = null;
  S.slot = null;
  $("#picker").hidden = true;
  document.body.classList.remove("picking");
  const v = S.relicView;
  const terms = parseQuery(v.q);
  const list = S.relics.filter((r) =>
    (!v.color || r.color === v.color) && (!v.kind || r.kind === v.kind) &&
    passesCommon(r, v, v.nightfarer) && matchesQuery(r, terms));
  const sorts = {
    id: (a, b) => a.id.localeCompare(b.id),
    curses: (a, b) => a.effects.filter((e) => e.curse).length - b.effects.filter((e) => e.curse).length || a.id.localeCompare(b.id),
    used: (a, b) => (S.usage.get(b.id)?.length || 0) - (S.usage.get(a.id)?.length || 0) || a.id.localeCompare(b.id),
  };
  list.sort(sorts[v.sort]);
  const opt = (val, label, cur) => `<option value="${val}"${cur === val ? " selected" : ""}>${label}</option>`;
  const extra = `
    <label>Color <select data-k="color">${opt("", "any", v.color)}${"RGBY".split("").map((c) => opt(c, COLOR_NAMES[c], v.color)).join("")}</select></label>
    <label>Kind <select data-k="kind">${opt("", "any", v.kind)}${opt("standard", "standard (normal)", v.kind)}${opt("deep", "deep", v.kind)}</select></label>
    <label>For <select data-k="nightfarer">${opt("", "anyone", v.nightfarer)}${S.nightfarers.map((n) => opt(n, n, v.nightfarer)).join("")}</select></label>
    <label>Sort <select data-k="sort">${opt("id", "relic id", v.sort)}${opt("curses", "fewest curses", v.sort)}${opt("used", "most used in builds", v.sort)}</select></label>`;
  const rows = list.slice(0, v.limit).map((r) => {
    const used = S.usage.get(r.id) || [];
    const links = used.map((id) => {
      const hit = S.loadouts.get(id);
      return `<a href="#/l/${encodeURIComponent(id)}">${esc(hit.build.name)} · ${esc(hit.lo.vessel || "")}</a>`;
    }).join("");
    return `<div class="relic-row">${relicHtml(r, { nightfarer: v.nightfarer || null })}${used.length ? `<div class="used-in">Used in: ${links}</div>` : ""}</div>`;
  }).join("");
  redraw($("#main"), `
    <div class="relics-view">
      <h2>Relics <span class="muted">${S.relics.length} active</span></h2>
      <div class="filters">${filterControls(v, v.nightfarer || null, extra)}</div>
      <div class="count">${list.length} match${list.length === 1 ? "" : "es"}</div>
      <div class="relic-list">${rows}</div>
      ${list.length > v.limit ? '<button id="more">Show more</button>' : ""}
    </div>`, keepFocus);
  bindControls($("#main"), v, (focus) => renderRelics(focus));
  if ($("#more")) $("#more").onclick = () => { v.limit += PAGE; renderRelics(); };
  for (const t of document.querySelectorAll(".relics-view .etext")) {
    t.onclick = () => { v.q = `e:"${t.dataset.family}"`; v.limit = PAGE; renderRelics(true); syncUrl(); };
  }
  renderSidebar();
}

// ------------------------------------------------------------------ writeup

async function renderWriteup(stem) {
  S.cur = null;
  closePickerQuiet();
  let text;
  try {
    text = await api(`/api/md/${encodeURIComponent(stem)}`);
  } catch (err) {
    $("#main").innerHTML = `<p class="error">${esc(err.message)}</p>`;
    return;
  }
  const build = S.builds.find((b) => b.source === "script" && b.writeup === `${stem}.md`);
  const links = build
    ? build.loadouts.map((lo) => `<a href="#/l/${encodeURIComponent(lo.id)}">${lo.variant ? esc(lo.variant) + " · " : ""}${loadoutLabel(lo)}</a>`).join("")
    : "";
  $("#main").innerHTML = `
    ${links ? `<nav class="writeup-loadouts"><span class="muted">Open a loadout:</span>${links}</nav>` : ""}
    <article class="writeup">${Markdown.render(text)}</article>`;
  renderSidebar();
}

function closePickerQuiet() {
  S.slot = null;
  $("#picker").hidden = true;
  document.body.classList.remove("picking");
}

// ------------------------------------------------------------------ relic popover

function showPopover(rid, anchor) {
  const r = S.byId.get(rid);
  let pop = $("#popover");
  if (!pop) {
    pop = document.createElement("div");
    pop.id = "popover";
    document.body.appendChild(pop);
  }
  pop.innerHTML = r ? relicHtml(r, { nightfarer: S.cur?.nightfarer || null, showUsage: true }) : `<div class="relic missing">${esc(rid)} is not in the relic DB (sold?)</div>`;
  const rect = anchor.getBoundingClientRect();
  pop.style.left = `${Math.min(rect.left, window.innerWidth - 440)}px`;
  pop.style.top = `${rect.bottom + 6}px`;
  pop.hidden = false;
  const below = window.innerHeight - rect.bottom;
  if (pop.offsetHeight > below - 12) pop.style.top = `${Math.max(8, rect.top - pop.offsetHeight - 6)}px`;
}

function hidePopover() {
  const pop = $("#popover");
  if (pop) pop.hidden = true;
}

document.addEventListener("mouseover", (ev) => {
  const t = ev.target.closest(".writeup .rid, .used-in .rid, .was");
  if (t && t.dataset.rid) showPopover(t.dataset.rid, t);
});
document.addEventListener("mouseout", (ev) => {
  if (ev.target.closest && ev.target.closest(".writeup .rid")) hidePopover();
});

// ------------------------------------------------------------------ routing

// The hash is "#/<path>?<params>". Paths: relics, writeup/<stem>, l/<loadout id>,
// new/<nightfarer>. Params hold the relics view's filters, or the editor's open
// slot (slot=deep-2) and the picker's filters, so back/forward steps through
// searches and focus changes. Slot edits aren't in the URL.

function parseHash() {
  const raw = location.hash.replace(/^#\/?/, "");
  const qi = raw.indexOf("?");
  return {
    path: decodeURIComponent(qi < 0 ? raw : raw.slice(0, qi)),
    params: new URLSearchParams(qi < 0 ? "" : raw.slice(qi + 1)),
  };
}

/** Params for the filters in state that differ from defaults. */
function encodeOpts(params, state, defaults) {
  for (const [k, d] of Object.entries(defaults)) {
    const v = state[k];
    if (String(v) === String(d)) continue;
    params.set(k, typeof d === "boolean" ? (v ? "1" : "0") : v);
  }
  return params;
}

/** Set state's filters from params; a filter the URL leaves out goes back to its default. */
function applyOpts(state, params, defaults) {
  for (const [k, d] of Object.entries(defaults)) {
    const v = params.get(k);
    state[k] = v === null ? d : typeof d === "boolean" ? v === "1" : v;
  }
  state.limit = PAGE;
}

const isEditorView = (v) => v.kind === "l" || v.kind === "new";

function relicsHash() {
  const q = encodeOpts(new URLSearchParams(), S.relicView, RELIC_DEFAULTS).toString();
  return `#/relics${q ? "?" + q : ""}`;
}

/** The hash for what the page shows now. */
function currentHash() {
  const v = S.view;
  if (v.kind === "home") return "#/";
  if (v.kind === "relics") return relicsHash();
  const path = `#/${v.kind}/${encodeURIComponent(v.arg)}`;
  if (!isEditorView(v) || !S.slot) return path;
  const params = new URLSearchParams({ slot: `${S.slot.side}-${S.slot.i + 1}` });
  return `${path}?${encodeOpts(params, S.picker, PICKER_DEFAULTS)}`;
}

// True while the search box's edits share one history entry: from the first
// keystroke until the box loses focus or anything else changes the URL.
let typing = false;

/** End the current search's history entry, so the next keystroke starts a new one. */
function commitTyping() {
  typing = false;
}

/**
 * Write the page's state to the URL as a new history entry. Keystrokes in the
 * search box replace their own entry instead, so one search is one step back.
 */
function syncUrl({ typing: keystroke = false } = {}) {
  const h = currentHash();
  $("#nav-relics").href = relicsHash();
  const replace = keystroke && typing;
  typing = keystroke;
  if (h === location.hash) return;
  history[replace ? "replaceState" : "pushState"](null, "", h);
  S.routed = h;
}

/** Show what the URL names. */
async function route() {
  hidePopover();
  commitTyping();
  const { path, params } = parseHash();
  const [kind, ...rest] = path.split("/");
  const arg = rest.join("/");
  const canonical = () => {
    const h = currentHash();
    if (h !== location.hash) history.replaceState(null, "", h);
    S.routed = h;
    $("#nav-relics").href = relicsHash();
  };
  if (kind === "relics") {
    S.view = { kind, arg: null };
    applyOpts(S.relicView, params, RELIC_DEFAULTS);
    canonical();
    return renderRelics();
  }
  if (kind === "writeup" && arg) {
    S.view = { kind, arg };
    canonical();
    return renderWriteup(arg);
  }
  if ((kind === "l" || kind === "new") && arg) {
    const st = kind === "l" ? editorFromLoadout(arg) : blankEditor(arg);
    if (!st) {
      S.view = { kind, arg };
      S.cur = null;
      closePickerQuiet();
      $("#main").innerHTML = `<p class="error">No loadout ${esc(arg)}.</p>`;
      return;
    }
    S.view = { kind, arg };
    const m = /^(normal|deep)-([123])$/.exec(params.get("slot") || "");
    if (m) {
      S.slot = { side: m[1], i: +m[2] - 1 };
      applyOpts(S.picker, params, PICKER_DEFAULTS);
    } else {
      closePickerQuiet();
    }
    canonical();
    await showEditor(st);
    if (S.slot && S.cur === st) showPickerPane();
    return;
  }
  S.view = { kind: "home", arg: null };
  canonical();
  S.cur = null;
  closePickerQuiet();
  $("#main").innerHTML = `
    <div class="home">
      <h2>Nightreign Build Workshop</h2>
      <p>Pick a loadout on the left to see its six relics. <strong>Swap</strong> a slot to search your inventory for a replacement, then <strong>Save</strong> under a new name. Saved builds go to <code>builds/saved/</code>.</p>
      <p>Build files come from the scoring scripts (<code>uv run scripts/regen_builds.py</code>). Every relic is looked up live in <code>mfk-relicdb.json</code>.</p>
      <p><a href="#/relics">Browse all relics</a></p>
    </div>`;
  renderSidebar();
}

/** Route on a history step or link click; browsers fire both events for some, so route once per hash. */
function onUrlChange() {
  if (location.hash !== S.routed) route();
}

function newBuildDialog() {
  const nf = prompt(`New build for which Nightfarer?\n${S.nightfarers.join(", ")}`, S.cur?.nightfarer || "");
  if (!nf) return;
  const match = S.nightfarers.find((n) => n.toLowerCase() === nf.trim().toLowerCase());
  if (!match) return toast(`Unknown Nightfarer: ${nf}`, "error");
  location.hash = `#/new/${match}`;
}

document.addEventListener("keydown", (ev) => {
  if (ev.key === "Escape" && S.slot) closePicker();
});

window.addEventListener("beforeunload", (ev) => {
  if ([...S.drafts.values()].some(isDirty)) {
    ev.preventDefault();
    ev.returnValue = "";
  }
});

(async function init() {
  $("#build-filter").oninput = renderSidebar;
  $("#new-build").onclick = newBuildDialog;
  window.addEventListener("popstate", onUrlChange);
  window.addEventListener("hashchange", onUrlChange);
  try {
    await loadAll();
  } catch (err) {
    $("#main").innerHTML = `<p class="error">Couldn't load data: ${esc(err.message)}</p>`;
    return;
  }
  route();
})();
