/* Sense-to-Silicon Global Quick-Jump Command Palette (Zero-Dependency) */
(function () {
  "use strict";

  if (window.__S2S_JUMP_LOADED__) return;
  window.__S2S_JUMP_LOADED__ = true;

  var HUB_BASE = "https://mehtama1234.github.io/frontier-signal-atlas/";
  var SITE_BASE = "https://mehtama1234.github.io/";

  function isStartupsSite() {
    var path = (window.location.pathname || "").toLowerCase();
    var title = (document.title || "").toLowerCase();
    if (path.indexOf("ai-for-rd-40-startups") !== -1) return true;
    if (title.indexOf("40 startups") !== -1 || title.indexOf("40 ai-for-science") !== -1) return true;
    return !!document.querySelector('a[href="directory.html"]');
  }

  function buildDestinations() {
    var current = [
      {
        group: "This Guide",
        title: "Overview",
        desc: "Main landing page and chapter map for this guide",
        href: "index.html",
        keywords: "home overview start chapters summary"
      },
      {
        group: "This Guide",
        title: "Whitepaper",
        desc: "Complete long-form first-principles guide",
        href: "whitepaper.html",
        keywords: "read essay full report pdf"
      },
      {
        group: "This Guide",
        title: "Keynote Deck",
        desc: "Slide deck with core visuals and takeaways",
        href: "deck.html",
        keywords: "slides presentation visuals"
      },
      {
        group: "This Guide",
        title: "Interactive Lab",
        desc: "Hands-on simulator with live sliders and charts",
        href: "playground.html",
        keywords: "simulator demo playground sliders test"
      },
      {
        group: "This Guide",
        title: "Mastery Check",
        desc: "Interactive self-test with instant explanations",
        href: "quiz.html",
        keywords: "quiz questions test check"
      },
      {
        group: "This Guide",
        title: "Sources & Evidence",
        desc: "Published papers, local checks, and file hashes",
        href: "sources.html",
        keywords: "citations papers references hashes"
      },
      {
        group: "This Guide",
        title: "5-Min Audio Brief",
        desc: "Spoken five-minute summary and listening script",
        href: "briefing.html",
        keywords: "audio listen brief podcast script"
      }
    ];

    if (isStartupsSite()) {
      current.push({
        group: "This Guide",
        title: "40 Startups Directory",
        desc: "Filterable table of 40 science AI companies and funding gaps",
        href: "directory.html",
        keywords: "startups companies funding table directory"
      });
    }

    var hubTools = [
      {
        group: "Hub Tools",
        title: "143-Chapter Explorer",
        desc: "Browse all 143 chapters across all 13 guides",
        href: HUB_BASE + "constellation.html",
        keywords: "constellation chapters explorer index"
      },
      {
        group: "Hub Tools",
        title: "Cross-Domain Wall Map",
        desc: "Compare shared physical and system limits across domains",
        href: HUB_BASE + "wall-map.html",
        keywords: "wall map limits walls bottlenecks cross domain"
      },
      {
        group: "Hub Tools",
        title: "5 Guided Learning Tracks",
        desc: "Curated reading sequences by goal and role",
        href: HUB_BASE + "paths.html",
        keywords: "paths tracks curriculum reading order"
      },
      {
        group: "Hub Tools",
        title: "40 Science AI Startups",
        desc: "Compare 40 science AI companies and $23.14B in funding",
        href: SITE_BASE + "ai-for-rd-40-startups/directory.html",
        keywords: "startups market funding directory science"
      },
      {
        group: "Hub Tools",
        title: "24 Patent Challenger Drafts",
        desc: "Review 24 prior-art and patent challenge drafts",
        href: HUB_BASE + "patents-explorer.html",
        keywords: "patents claims explorer drafts"
      },
      {
        group: "Hub Tools",
        title: "27-PDF Print Kit",
        desc: "Download printable briefs and whitepapers for offline reading",
        href: HUB_BASE + "conference-kit.html",
        keywords: "pdf print kit conference downloads"
      },
      {
        group: "Hub Tools",
        title: "Human Review Gate",
        desc: "Sign-off checklist for claims, numbers, and sources",
        href: HUB_BASE + "review-gate.html",
        keywords: "review gate signoff audit checklist"
      },
      {
        group: "Hub Tools",
        title: "System Health Status",
        desc: "Build checks, link health, and release status",
        href: HUB_BASE + "status.html",
        keywords: "status health checks uptime links"
      },
      {
        group: "Hub Tools",
        title: "Plain-English Glossary (78 Terms)",
        desc: "Everyday definitions for 78 key terms across all 13 guides",
        href: HUB_BASE + "glossary.html",
        keywords: "glossary terms definitions plain english dictionary 78"
      },
      {
        group: "Hub Tools",
        title: "2-Page Executive Handout",
        desc: "Two-page printable summary of key findings and takeaways",
        href: HUB_BASE + "handout.html",
        keywords: "handout executive summary 2-page two page print brief"
      },
      {
        group: "Hub Tools",
        title: "143-Card Flashcards",
        desc: "Self-paced recall deck covering all 143 chapters across all 13 guides",
        href: HUB_BASE + "flashcards.html",
        keywords: "flashcards cards study recall memory review 143"
      },
      {
        group: "Hub Tools",
        title: "Domain Comparator",
        desc: "Compare limits, budgets, and open bets side by side across domains",
        href: HUB_BASE + "compare.html",
        keywords: "compare comparator side by side domains limits budgets"
      }
    ];

    var liveSites = [
      {
        group: "All 13 Live Sites",
        title: "Signal-Desk Research Hub",
        desc: "Central hub connecting all 13 guides and shared tools",
        href: HUB_BASE,
        keywords: "atlas hub home constellation signal desk"
      },
      {
        group: "All 13 Live Sites",
        title: "AI for Systems Unified",
        desc: "Memory, power, and feedback loops in large computer systems",
        href: SITE_BASE + "ai-for-systems-unified-concepts-research/",
        keywords: "systems unified hardware memory power"
      },
      {
        group: "All 13 Live Sites",
        title: "Oxford AI, Cognition & Society",
        desc: "Human thinking compared with machine memory, honesty, and energy",
        href: SITE_BASE + "oxford-aics-ai-cognition-society-concepts-research/",
        keywords: "oxford cognition society human thinking"
      },
      {
        group: "All 13 Live Sites",
        title: "Reinforcement Learning First Principles",
        desc: "Delayed credit, safe update steps, and exact outcome grading",
        href: SITE_BASE + "rl-first-principles/",
        keywords: "rl reinforcement learning reward credit"
      },
      {
        group: "All 13 Live Sites",
        title: "Language Model Architecture & Reasoning",
        desc: "Memory traffic, saved attention history, and bounded tool checks",
        href: SITE_BASE + "llm-architecture-and-reasoning-concepts-research/",
        keywords: "llm language model architecture reasoning attention"
      },
      {
        group: "All 13 Live Sites",
        title: "Efficient AI Computing",
        desc: "Shrinking data and wire traffic so real chips run faster",
        href: SITE_BASE + "mit-65940-efficient-ai-concepts-research/",
        keywords: "mit efficient ai chips hardware pruning"
      },
      {
        group: "All 13 Live Sites",
        title: "Agentic Engineering & Harnesses",
        desc: "Keeping multi-step coding agents reliable with strict software harnesses",
        href: SITE_BASE + "agentic-engineering-and-harness-verification-concepts-research/",
        keywords: "agents coding harness verification tools"
      },
      {
        group: "All 13 Live Sites",
        title: "AI for Biology & Drug Discovery",
        desc: "Single-cell causality, water physics, moving proteins, and lab tests",
        href: SITE_BASE + "ai-for-biology-virtual-cells-and-drug-discovery-concepts-research/",
        keywords: "biology virtual cells drug discovery proteins"
      },
      {
        group: "All 13 Live Sites",
        title: "World Models & Physical AI",
        desc: "Compact movable objects, 3D space, fast control, and physical tests",
        href: SITE_BASE + "upenn-cis6280-world-models-concepts-research/",
        keywords: "upenn world models physical robotics 3d"
      },
      {
        group: "All 13 Live Sites",
        title: "40 AI-for-Science Startups ($23.14B)",
        desc: "Market map of funding concentration and open physical testing labs",
        href: SITE_BASE + "ai-for-rd-40-startups/",
        keywords: "startups science market funding labs"
      },
      {
        group: "All 13 Live Sites",
        title: "Robotics & Sim-to-Real",
        desc: "Joint geometry, contact physics, action chunks, and hardware safety",
        href: SITE_BASE + "robotics-manipulation-and-sim2real-concepts-research/",
        keywords: "robotics manipulation sim2real mujoco diffusion policy openvla safety"
      },
      {
        group: "All 13 Live Sites",
        title: "AI Energy, Cooling & Grid",
        desc: "High-voltage rack power, liquid cold-plate cooling, grid swing buffers, and water accounting",
        href: SITE_BASE + "ai-energy-cooling-and-grid-physics-concepts-research/",
        keywords: "energy power cooling grid liquid cold plate 800v transformer water data center"
      },
      {
        group: "All 13 Live Sites",
        title: "Silicon Photonics & Chiplets",
        desc: "Chiplet bridges, copper reach walls, co-packaged optics, and optical switches",
        href: SITE_BASE + "silicon-photonics-chiplets-and-ai-interconnects-concepts-research/",
        keywords: "photonics chiplets interconnects optics cpo ucie cowos laser fiber"
      }
    ];

    return current.concat(hubTools, liveSites).map(function (item) {
      item._search = (
        item.title + " " + item.group + " " + item.desc + " " + (item.keywords || "")
      ).toLowerCase();
      return item;
    });
  }

  function injectStyles() {
    if (document.getElementById("s2s-jump-styles")) return;
    var style = document.createElement("style");
    style.id = "s2s-jump-styles";
    style.textContent = [
      ".s2s-jump-trigger{",
      "  display:inline-flex;align-items:center;gap:5px;flex:0 0 auto;",
      "  padding:4px 10px;margin:0 0 0 12px;border-radius:999px;",
      "  border:1px solid #dccfba;background:#fbf8f2;color:#3a2e26;",
      '  font-family:"JetBrains Mono",ui-monospace,SFMono-Regular,Menlo,monospace;',
      "  font-size:11px;font-weight:500;line-height:1.35;letter-spacing:0.01em;",
      "  cursor:pointer;white-space:nowrap;vertical-align:middle;max-width:100%;",
      "  transition:border-color 0.14s ease,background-color 0.14s ease,color 0.14s ease;",
      "}",
      ".s2s-nav-links .s2s-jump-trigger,.s2s-topbar-links .s2s-jump-trigger{margin-left:0;}",
      ".s2s-jump-trigger:hover,.s2s-jump-trigger:focus-visible{",
      "  border-color:#9b4019;background:#ece4d5;color:#9b4019;outline:none;",
      "}",
      ".s2s-jump-trigger:focus-visible{box-shadow:0 0 0 2px #e3b98f;}",
      ".s2s-jump-trigger--float{",
      "  position:fixed;right:16px;bottom:16px;z-index:9998;margin:0;",
      "  padding:8px 13px;background:#3a2e26;color:#f4ede1;border:1px solid #e3b98f;",
      "  box-shadow:0 8px 24px rgba(33,26,22,0.24);",
      "}",
      ".s2s-jump-trigger--float:hover,.s2s-jump-trigger--float:focus-visible{",
      "  background:#9b4019;color:#fbf8f2;border-color:#e3b98f;",
      "}",
      ".s2s-jump-overlay{",
      "  position:fixed;inset:0;z-index:10000;display:none;align-items:flex-start;",
      "  justify-content:center;padding:min(10vh,72px) 12px 24px;",
      "  background:rgba(33,26,22,0.56);box-sizing:border-box;",
      "}",
      ".s2s-jump-overlay.is-open{display:flex;}",
      ".s2s-jump-dialog{",
      "  width:100%;max-width:620px;max-height:min(560px,calc(100vh - 48px));",
      "  display:flex;flex-direction:column;overflow:hidden;",
      "  background:#fbf8f2;color:#211a16;border:1.5px solid #dccfba;border-radius:12px;",
      "  box-shadow:0 24px 60px rgba(33,26,22,0.32);",
      '  font-family:"Inter Tight",system-ui,-apple-system,sans-serif;box-sizing:border-box;',
      "}",
      ".s2s-jump-head{",
      "  display:flex;align-items:center;gap:10px;padding:12px 14px;",
      "  background:#f4ede1;border-bottom:1px solid #dccfba;",
      "}",
      ".s2s-jump-input{",
      "  flex:1 1 auto;min-width:0;border:1px solid #dccfba;border-radius:8px;",
      "  background:#fbf8f2;color:#211a16;padding:9px 12px;font-size:15px;",
      '  font-family:"Inter Tight",system-ui,sans-serif;outline:none;',
      "}",
      ".s2s-jump-input:focus{border-color:#9b4019;box-shadow:0 0 0 2px #e3b98f;}",
      ".s2s-jump-input::placeholder{color:#54493f;}",
      ".s2s-jump-close{",
      "  flex:0 0 auto;border:1px solid #dccfba;background:#ece4d5;color:#3a2e26;",
      "  border-radius:6px;padding:6px 10px;cursor:pointer;",
      '  font-family:"JetBrains Mono",monospace;font-size:11px;font-weight:500;',
      "}",
      ".s2s-jump-close:hover,.s2s-jump-close:focus-visible{",
      "  border-color:#9b4019;color:#9b4019;outline:none;",
      "}",
      ".s2s-jump-list{",
      "  overflow-y:auto;padding:6px 0 8px;margin:0;list-style:none;",
      "  flex:1 1 auto;background:#fbf8f2;",
      "}",
      ".s2s-jump-group{",
      "  padding:7px 16px 5px;background:#ece4d5;color:#3a2e26;",
      '  font-family:"JetBrains Mono",monospace;font-size:10.5px;font-weight:500;',
      "  letter-spacing:0.07em;text-transform:uppercase;border-top:1px solid #dccfba;",
      "  border-bottom:1px solid #dccfba;",
      "}",
      ".s2s-jump-group:first-child{border-top:0;}",
      ".s2s-jump-item{",
      "  display:flex;justify-content:space-between;align-items:center;gap:12px;",
      "  padding:10px 16px;text-decoration:none;color:#211a16;cursor:pointer;",
      "  border-bottom:1px solid #ece4d5;",
      "}",
      ".s2s-jump-item:hover{background:#f4ede1;}",
      ".s2s-jump-item.is-active{background:#3a2e26;color:#fbf8f2;}",
      ".s2s-jump-main{min-width:0;flex:1 1 auto;}",
      ".s2s-jump-title{display:block;font-size:14.5px;font-weight:500;line-height:1.25;}",
      ".s2s-jump-desc{display:block;font-size:12.5px;color:#54493f;margin-top:2px;line-height:1.35;}",
      ".s2s-jump-item.is-active .s2s-jump-desc{color:#e3b98f;}",
      ".s2s-jump-badge{",
      "  flex:0 0 auto;font-family:\"JetBrains Mono\",monospace;font-size:10px;",
      "  padding:2px 7px;border-radius:999px;background:#ece4d5;color:#3a2e26;",
      "  border:1px solid #dccfba;white-space:nowrap;",
      "}",
      ".s2s-jump-item.is-active .s2s-jump-badge{",
      "  background:#9b4019;color:#fbf8f2;border-color:#9b4019;",
      "}",
      ".s2s-jump-empty{",
      "  padding:24px 16px;text-align:center;color:#54493f;font-size:14px;",
      "}",
      ".s2s-jump-foot{",
      "  display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;",
      "  padding:9px 14px;background:#f4ede1;border-top:1px solid #dccfba;",
      '  font-family:"JetBrains Mono",monospace;font-size:11px;color:#54493f;',
      "}",
      ".s2s-jump-kbd{",
      "  display:inline-block;padding:1px 5px;border-radius:4px;",
      "  background:#ece4d5;border:1px solid #dccfba;color:#3a2e26;font-size:10.5px;",
      "}",
      "@media (max-width:640px){",
      "  .s2s-jump-trigger{margin-left:0;margin-top:4px;}",
      "  .s2s-jump-overlay{padding:16px 10px;}",
      "  .s2s-jump-item{padding:10px 12px;}",
      "  .s2s-jump-badge{display:none;}",
      "}"
    ].join("\n");
    document.head.appendChild(style);
  }

  function mountTrigger(onOpen) {
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "s2s-jump-trigger";
    btn.setAttribute("aria-label", "Open quick jump menu");
    btn.setAttribute("aria-haspopup", "dialog");
    btn.textContent = "Jump (Ctrl+K)";
    btn.addEventListener("click", onOpen);

    var navTarget =
      document.querySelector(".s2s-nav-links") ||
      document.querySelector(".s2s-topbar-links") ||
      document.querySelector(".s2s-nav > div") ||
      document.querySelector(".s2s-topbar > span:last-child") ||
      document.querySelector("nav.s2s-nav") ||
      document.querySelector("nav.s2s-topbar");

    if (navTarget) {
      if (navTarget.tagName === "SPAN" && navTarget.parentElement && navTarget.parentElement.classList.contains("s2s-topbar")) {
        navTarget.parentElement.appendChild(btn);
      } else {
        navTarget.appendChild(btn);
      }
    } else {
      btn.className = "s2s-jump-trigger s2s-jump-trigger--float";
      document.body.appendChild(btn);
    }

    return btn;
  }

  function init() {
    injectStyles();
    var allItems = buildDestinations();
    var filtered = allItems.slice();
    var activeIndex = 0;
    var isOpen = false;
    var lastFocus = null;

    var overlay = document.createElement("div");
    overlay.className = "s2s-jump-overlay";
    overlay.id = "s2s-jump-modal";
    overlay.setAttribute("role", "dialog");
    overlay.setAttribute("aria-modal", "true");
    overlay.setAttribute("aria-label", "Quick jump across all ten guides");

    overlay.innerHTML = [
      '<div class="s2s-jump-dialog">',
      '  <div class="s2s-jump-head">',
      '    <input type="search" class="s2s-jump-input" placeholder="Jump to any guide, tool, or page..." aria-label="Search destinations" autocomplete="off" spellcheck="false" />',
      '    <button type="button" class="s2s-jump-close" aria-label="Close quick jump">Esc</button>',
      "  </div>",
      '  <div class="s2s-jump-list" role="listbox" aria-label="Destinations"></div>',
      '  <div class="s2s-jump-foot">',
      '    <span><span class="s2s-jump-kbd">Up</span> <span class="s2s-jump-kbd">Down</span> Move &middot; <span class="s2s-jump-kbd">Enter</span> Open &middot; <span class="s2s-jump-kbd">Esc</span> Close</span>',
      '    <span class="s2s-jump-count"></span>',
      "  </div>",
      "</div>"
    ].join("\n");

    document.body.appendChild(overlay);

    var input = overlay.querySelector(".s2s-jump-input");
    var closeBtn = overlay.querySelector(".s2s-jump-close");
    var listEl = overlay.querySelector(".s2s-jump-list");
    var countEl = overlay.querySelector(".s2s-jump-count");

    function updateActive() {
      var rows = listEl.querySelectorAll(".s2s-jump-item");
      for (var i = 0; i < rows.length; i++) {
        var active = i === activeIndex;
        rows[i].classList.toggle("is-active", active);
        rows[i].setAttribute("aria-selected", active ? "true" : "false");
        if (active && typeof rows[i].scrollIntoView === "function") {
          rows[i].scrollIntoView({ block: "nearest" });
        }
      }
    }

    function render() {
      listEl.innerHTML = "";
      countEl.textContent = filtered.length + " of " + allItems.length + " destinations";

      if (!filtered.length) {
        var empty = document.createElement("div");
        empty.className = "s2s-jump-empty";
        empty.textContent = "No matching destinations. Try Wall Map, Whitepaper, or Startups.";
        listEl.appendChild(empty);
        return;
      }

      var lastGroup = "";
      for (var i = 0; i < filtered.length; i++) {
        var item = filtered[i];
        if (item.group !== lastGroup) {
          lastGroup = item.group;
          var gh = document.createElement("div");
          gh.className = "s2s-jump-group";
          gh.textContent = lastGroup;
          listEl.appendChild(gh);
        }

        var row = document.createElement("a");
        row.className = "s2s-jump-item" + (i === activeIndex ? " is-active" : "");
        row.href = item.href;
        row.setAttribute("role", "option");
        row.setAttribute("aria-selected", i === activeIndex ? "true" : "false");
        row.dataset.idx = String(i);

        var main = document.createElement("span");
        main.className = "s2s-jump-main";

        var titleEl = document.createElement("span");
        titleEl.className = "s2s-jump-title";
        titleEl.textContent = item.title;

        var descEl = document.createElement("span");
        descEl.className = "s2s-jump-desc";
        descEl.textContent = item.desc;

        main.appendChild(titleEl);
        main.appendChild(descEl);

        var badge = document.createElement("span");
        badge.className = "s2s-jump-badge";
        badge.textContent = item.group;

        row.appendChild(main);
        row.appendChild(badge);

        row.addEventListener("mouseenter", function (ev) {
          var idx = parseInt(ev.currentTarget.dataset.idx, 10);
          if (!isNaN(idx)) {
            activeIndex = idx;
            updateActive();
          }
        });

        listEl.appendChild(row);
      }
    }

    function filterList(query) {
      var tokens = (query || "").toLowerCase().trim().split(/\s+/).filter(Boolean);
      if (!tokens.length) {
        filtered = allItems.slice();
      } else {
        filtered = allItems.filter(function (item) {
          for (var t = 0; t < tokens.length; t++) {
            if (item._search.indexOf(tokens[t]) === -1) return false;
          }
          return true;
        });
      }
      activeIndex = 0;
      render();
    }

    function openModal() {
      if (isOpen) return;
      isOpen = true;
      lastFocus = document.activeElement;
      overlay.classList.add("is-open");
      input.value = "";
      filterList("");
      setTimeout(function () {
        input.focus();
      }, 0);
    }

    function closeModal() {
      if (!isOpen) return;
      isOpen = false;
      overlay.classList.remove("is-open");
      if (lastFocus && typeof lastFocus.focus === "function") {
        lastFocus.focus();
      }
    }

    mountTrigger(openModal);

    closeBtn.addEventListener("click", closeModal);
    overlay.addEventListener("click", function (ev) {
      if (ev.target === overlay) closeModal();
    });

    input.addEventListener("input", function () {
      filterList(input.value);
    });

    document.addEventListener("keydown", function (ev) {
      var key = (ev.key || "").toLowerCase();
      if ((ev.ctrlKey || ev.metaKey) && key === "k") {
        ev.preventDefault();
        if (isOpen) {
          closeModal();
        } else {
          openModal();
        }
        return;
      }

      if (!isOpen) return;

      if (ev.key === "Escape") {
        ev.preventDefault();
        closeModal();
      } else if (ev.key === "ArrowDown") {
        ev.preventDefault();
        if (filtered.length) {
          activeIndex = (activeIndex + 1) % filtered.length;
          updateActive();
        }
      } else if (ev.key === "ArrowUp") {
        ev.preventDefault();
        if (filtered.length) {
          activeIndex = (activeIndex - 1 + filtered.length) % filtered.length;
          updateActive();
        }
      } else if (ev.key === "Enter") {
        if (filtered.length && filtered[activeIndex]) {
          ev.preventDefault();
          window.location.href = filtered[activeIndex].href;
        }
      }
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
