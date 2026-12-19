/* Polis interactive site runtime — vanilla ES6, zero external dependencies.
 * Powers: install command switcher, live SVG Parliamentary Hemicycle,
 * Five Epistemic Layers explorer, 30-skill search/filter, and live Anti-AI-Slop scanner.
 */

(function () {
  "use strict";

  const dataNode = document.getElementById("polis-site-data");
  const SITE_DATA = dataNode ? JSON.parse(dataNode.textContent) : null;

  /* ---------- 1. Install Tabs & Copy Button ---------- */
  const installTabs = document.querySelectorAll(".install-tab");
  const installCmdEl = document.getElementById("install-cmd");
  const copyBtn = document.getElementById("copy-install-btn");

  if (installTabs.length && installCmdEl) {
    installTabs.forEach((tab) => {
      tab.addEventListener("click", () => {
        installTabs.forEach((t) => {
          t.classList.remove("active");
          t.setAttribute("aria-selected", "false");
        });
        tab.classList.add("active");
        tab.setAttribute("aria-selected", "true");
        installCmdEl.textContent = tab.dataset.cmd || "";
        if (copyBtn) copyBtn.textContent = "Copy command";
      });
    });
  }

  if (copyBtn && installCmdEl) {
    copyBtn.addEventListener("click", async () => {
      const text = installCmdEl.textContent || "";
      try {
        await navigator.clipboard.writeText(text);
        copyBtn.textContent = "Copied";
        window.setTimeout(() => {
          copyBtn.textContent = "Copy command";
        }, 1800);
      } catch (_err) {
        copyBtn.textContent = "Select text to copy";
      }
    });
  }

  if (!SITE_DATA) return;

  /* ---------- 2. Interactive SVG Parliamentary Hemicycle + Epistemic Desk ---------- */
  const scenarioButtons = document.querySelectorAll(".scenario-pill");
  const hemiSvg = document.getElementById("hemicycle-svg");
  const hemiTitle = document.getElementById("hemicycle-title");
  const hemiSub = document.getElementById("hemicycle-sub");
  const hemiReadout = document.getElementById("hemicycle-readout");
  const partyLegend = document.getElementById("party-legend");
  const macroStrip = document.getElementById("macro-strip");

  const layerTabs = document.querySelectorAll(".layer-tab");
  const epTitle = document.getElementById("epistemic-title");
  const epAccess = document.getElementById("epistemic-access");
  const epItems = document.getElementById("epistemic-items");

  let activeScenarioIdx = 0;
  let activeLayerIdx = 0;

  function renderHemicycle(sc) {
    if (!hemiSvg) return;
    const total = sc.total_seats;
    const parties = sc.parties;

    // Build flat seat list sorted left-to-right across the chamber
    const seatColors = [];
    parties.forEach((p) => {
      for (let i = 0; i < p.seats; i++) {
        seatColors.push(p);
      }
    });

    // Choose number of concentric semicircular rows based on chamber size
    const numRows = total > 500 ? 10 : total > 300 ? 9 : 6;
    const cx = 250;
    const cy = 248;
    const innerR = 82;
    const outerR = 222;
    const rowStep = (outerR - innerR) / Math.max(1, numRows - 1);

    const radii = [];
    let radiusSum = 0;
    for (let r = 0; r < numRows; r++) {
      const rad = innerR + r * rowStep;
      radii.push(rad);
      radiusSum += rad;
    }

    // Allocate seat count per row proportionally to arc circumference
    const rowCounts = radii.map((rad) => Math.max(1, Math.round((rad / radiusSum) * total)));
    let diff = total - rowCounts.reduce((a, b) => a + b, 0);
    let adjustRow = numRows - 1;
    while (diff !== 0) {
      rowCounts[adjustRow] += diff > 0 ? 1 : -1;
      diff += diff > 0 ? -1 : 1;
      adjustRow = (adjustRow - 1 + numRows) % numRows;
    }

    // Generate all (angle, radius, x, y) coordinates and sort by angle left-to-right
    const coords = [];
    for (let r = 0; r < numRows; r++) {
      const count = rowCounts[r];
      const rad = radii[r];
      for (let k = 0; k < count; k++) {
        const t = count === 1 ? 0.5 : k / (count - 1);
        const angle = Math.PI * (1 - t); // PI (left) -> 0 (right)
        coords.push({
          angle,
          r,
          x: cx + rad * Math.cos(angle),
          y: cy - rad * Math.sin(angle),
        });
      }
    }
    coords.sort((a, b) => b.angle - a.angle || a.r - b.r);

    const dotR = total > 500 ? 3.5 : total > 300 ? 4.1 : 6.1;
    const svgParts = [
      `<path d="M 38 248 A 212 212 0 0 1 462 248" fill="none" stroke="#d3dce6" stroke-width="1"/>`,
      `<line x1="250" y1="20" x2="250" y2="174" stroke="#c79a3b" stroke-width="1" stroke-dasharray="4 4"/>`,
      `<text x="250" y="242" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="22" font-weight="500" fill="#132238">${total} seats</text>`,
      `<text x="250" y="262" text-anchor="middle" font-family="DM Sans, sans-serif" font-size="11.5" fill="#4b5c6f">Majority line: ${sc.majority} (${sc.electoral_system})</text>`,
    ];

    coords.forEach((pt, idx) => {
      const party = seatColors[idx] || parties[parties.length - 1];
      svgParts.push(
        `<circle cx="${pt.x.toFixed(1)}" cy="${pt.y.toFixed(1)}" r="${dotR}" fill="${party.color}" data-party="${party.name}" data-seats="${party.seats}" tabindex="0" role="img" aria-label="${party.name}: ${party.seats} seats"/>`
      );
    });

    hemiSvg.innerHTML = svgParts.join("");
    if (hemiTitle) hemiTitle.textContent = `${sc.country_name} — ${sc.legislature_name}`;
    if (hemiSub) hemiSub.textContent = `${sc.date} (${sc.scenario_label})`;
    if (hemiReadout) hemiReadout.textContent = sc.coalition_note;

    if (partyLegend) {
      partyLegend.innerHTML = parties
        .map(
          (p) =>
            `<li><span class="swatch" style="background:${p.color}"></span><span>${p.name} <strong>${p.seats}</strong></span></li>`
        )
        .join("");
    }

    if (macroStrip) {
      macroStrip.innerHTML = sc.macro
        .map(
          (m) =>
            `<div class="macro-item"><dt>${m.label}</dt><dd>${m.value}</dd></div>`
        )
        .join("");
    }

    // Hover/focus readout on seats
    hemiSvg.querySelectorAll("circle[data-party]").forEach((dot) => {
      const announce = () => {
        if (!hemiReadout) return;
        const pName = dot.getAttribute("data-party");
        const pSeats = dot.getAttribute("data-seats");
        const pct = ((Number(pSeats) / total) * 100).toFixed(1);
        hemiReadout.textContent = `${pName}: ${pSeats} of ${total} seats (${pct}% of chamber)`;
      };
      dot.addEventListener("mouseenter", announce);
      dot.addEventListener("focus", announce);
    });
  }

  function renderEpistemic(sc, layerIdx) {
    if (!epTitle || !epAccess || !epItems) return;
    const layer = sc.epistemic_layers[layerIdx];
    epTitle.textContent = layer.title;
    epAccess.textContent = layer.access_label;
    epAccess.className = `epistemic-access ${layer.access_class}`;
    epItems.innerHTML = layer.entries
      .map((item) => `<li><strong>${item.heading}</strong>${item.body}</li>`)
      .join("");
  }

  function renderDesk() {
    const sc = SITE_DATA.desk_scenarios[activeScenarioIdx];
    renderHemicycle(sc);
    renderEpistemic(sc, activeLayerIdx);
  }

  scenarioButtons.forEach((btn, idx) => {
    btn.addEventListener("click", () => {
      activeScenarioIdx = idx;
      scenarioButtons.forEach((b) => {
        b.classList.remove("active");
        b.setAttribute("aria-pressed", "false");
      });
      btn.classList.add("active");
      btn.setAttribute("aria-pressed", "true");
      renderDesk();
    });
  });

  layerTabs.forEach((tab, idx) => {
    tab.addEventListener("click", () => {
      activeLayerIdx = idx;
      layerTabs.forEach((t) => {
        t.classList.remove("active");
        t.setAttribute("aria-selected", "false");
      });
      tab.classList.add("active");
      tab.setAttribute("aria-selected", "true");
      renderEpistemic(SITE_DATA.desk_scenarios[activeScenarioIdx], activeLayerIdx);
    });
  });

  if (SITE_DATA.desk_scenarios && SITE_DATA.desk_scenarios.length) {
    renderDesk();
  }

  /* ---------- 3. Interactive 30-Skill Catalog Filter & Search ---------- */
  const filterBtns = document.querySelectorAll(".filter-btn");
  const searchInput = document.getElementById("skill-search");
  const skillRows = document.querySelectorAll(".skill-row");
  const skillCountEl = document.getElementById("skill-count-status");
  const emptyState = document.getElementById("skill-empty");
  let activeCategory = "all";

  function applySkillFilter() {
    const q = (searchInput ? searchInput.value : "").trim().toLowerCase();
    let visible = 0;
    skillRows.forEach((row) => {
      const cat = row.dataset.category || "";
      const hay = row.dataset.search || "";
      const catMatch = activeCategory === "all" || cat === activeCategory;
      const textMatch = !q || hay.includes(q);
      const show = catMatch && textMatch;
      row.hidden = !show;
      if (show) visible += 1;
    });
    if (skillCountEl) {
      skillCountEl.textContent = `Showing ${visible} of ${skillRows.length} skills`;
    }
    if (emptyState) {
      emptyState.hidden = visible > 0;
    }
  }

  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      activeCategory = btn.dataset.filter || "all";
      filterBtns.forEach((b) => {
        b.classList.remove("active");
        b.setAttribute("aria-pressed", "false");
      });
      btn.classList.add("active");
      btn.setAttribute("aria-pressed", "true");
      applySkillFilter();
    });
  });

  if (searchInput) {
    searchInput.addEventListener("input", applySkillFilter);
  }

  /* ---------- 4. Live Client-Side Anti-AI-Slop Scanner ---------- */
  const slopInput = document.getElementById("slop-input");
  const slopAllow = document.getElementById("slop-allow");
  const slopSummary = document.getElementById("slop-summary");
  const slopResults = document.getElementById("slop-results");
  const presetBtns = document.querySelectorAll(".preset-btn");

  const STRUCTURAL_RULES = [
    {
      entry: "negative_parallelism",
      regex: /\b(?:(?:it|this|that)\s+(?:isn't|wasn't|is not|was not)|it's\s+not)\s+(?:just|merely|simply|only)\b[^.!?\n]{3,90}(?:—|--|;|,|\.\s+)\s*(?:it(?:'s| is| was)|but(?: also)?|this (?:is|was))/gi,
      reason: "Negative parallelism ('not just X, it's Y') is a high-frequency LLM rhetorical crutch.",
      source: "Wikipedia:Signs of AI writing; Sam Paech slop-forensics",
      policy: "discouraged",
    },
    {
      entry: "tailing_significance_clause",
      regex: /,\s+(?:marking|underscoring|highlighting|reflecting|signaling|demonstrating|cementing)\s+(?:a|the|an)\s+(?:pivotal|major|historic|broader|wider|significant|new|growing|critical)/gi,
      reason: "Tailing participial significance padding asserts importance instead of stating facts.",
      source: "Wikipedia:Signs of AI writing (WP:AISIGNS)",
      policy: "prohibited",
    },
  ];

  function escapeRegex(s) {
    return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  }

  function runSlopScan() {
    if (!slopInput || !slopSummary || !slopResults || !SITE_DATA.slop) return;
    const text = slopInput.value || "";
    const allowTerms = (slopAllow ? slopAllow.value : "")
      .split(",")
      .map((s) => s.trim().toLowerCase())
      .filter(Boolean);

    const isAllowed = (entry, ctx) => {
      const el = entry.toLowerCase();
      const cl = ctx.toLowerCase();
      return allowTerms.some((a) => a === el || cl.includes(a));
    };

    const hits = [];
    const seen = new Set();

    SITE_DATA.slop.names.forEach((item) => {
      const rx = new RegExp(`(?<!\\w)${escapeRegex(item.entry)}(?!\\w)`, "gi");
      let m;
      while ((m = rx.exec(text)) !== null) {
        const ctx = text.slice(Math.max(0, m.index - 24), Math.min(text.length, m.index + m[0].length + 24));
        if (isAllowed(item.entry, ctx)) continue;
        const key = `n:${item.entry}:${m.index}`;
        if (seen.has(key)) continue;
        seen.add(key);
        hits.push({
          label: item.entry,
          category: item.category.replace(/_/g, " "),
          policy: item.policy,
          reason: item.reason,
          source: item.source,
        });
      }
    });

    SITE_DATA.slop.phrases.forEach((item) => {
      let rx;
      try {
        rx = new RegExp(item.regex, "gi");
      } catch (_err) {
        rx = new RegExp(`\\b${escapeRegex(item.entry)}\\b`, "gi");
      }
      let m;
      while ((m = rx.exec(text)) !== null) {
        const ctx = text.slice(Math.max(0, m.index - 24), Math.min(text.length, m.index + m[0].length + 24));
        if (isAllowed(item.entry, ctx)) continue;
        const key = `p:${item.entry}:${m.index}`;
        if (seen.has(key)) continue;
        seen.add(key);
        hits.push({
          label: m[0],
          category: item.category.replace(/_/g, " "),
          policy: item.policy,
          reason: item.reason,
          source: item.source,
        });
      }
    });

    STRUCTURAL_RULES.forEach((rule) => {
      rule.regex.lastIndex = 0;
      let m;
      while ((m = rule.regex.exec(text)) !== null) {
        hits.push({
          label: m[0].trim(),
          category: rule.entry.replace(/_/g, " "),
          policy: rule.policy,
          reason: rule.reason,
          source: rule.source,
        });
      }
    });

    const prohibited = hits.filter((h) => h.policy === "prohibited").length;
    const discouraged = hits.length - prohibited;

    if (prohibited === 0 && discouraged === 0) {
      slopSummary.className = "slop-summary slop-pass";
      slopSummary.textContent = "Clean pass: 0 prohibited and 0 discouraged patterns detected.";
      slopResults.innerHTML = `<li class="discouraged" style="border-left-color:#1c5d4a"><strong>Ready to commit to simulation state</strong><small>Screened against ${SITE_DATA.slop.names.length} flagged names, ${SITE_DATA.slop.phrases.length} phrase patterns, and structural cadence checks.</small></li>`;
    } else {
      slopSummary.className = "slop-summary slop-fail";
      slopSummary.textContent = `Revision required: ${prohibited} prohibited and ${discouraged} discouraged hit(s).`;
      slopResults.innerHTML = hits
        .map(
          (h) =>
            `<li class="${h.policy === "discouraged" ? "discouraged" : ""}"><strong>${h.policy === "prohibited" ? "Prohibited" : "Discouraged"} (${h.category}): "${h.label}"</strong>${h.reason}<small>Research basis: ${h.source}</small></li>`
        )
        .join("");
    }
  }

  if (slopInput) {
    slopInput.addEventListener("input", runSlopScan);
    if (slopAllow) slopAllow.addEventListener("input", runSlopScan);
    presetBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        slopInput.value = btn.dataset.sample || "";
        if (slopAllow) slopAllow.value = btn.dataset.allow || "";
        runSlopScan();
      });
    });
    runSlopScan();
  }
})();
