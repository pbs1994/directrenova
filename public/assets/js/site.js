/* DirectRenova — interactions */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var hasIO = "IntersectionObserver" in window;
  var norm = function (s) {
    return String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, " ").trim();
  };
  var esc = function (s) { var d = document.createElement("div"); d.textContent = s; return d.innerHTML; };
  var CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';
  var CLOSE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>';

  /* Apparition à l'écran (une seule fois) */
  function onVisible(el, cb, threshold) {
    if (!hasIO || reduce) { cb(el); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); cb(e.target); } });
    }, { threshold: threshold || 0.2 });
    io.observe(el);
  }

  /* Titres et images révélés */
  $$(".reveal").forEach(function (el) { onVisible(el, function (t) { t.classList.add("is-in"); }, 0.15); });

  /* Compteurs */
  $$("[data-count]").forEach(function (el) {
    var to = parseFloat(el.getAttribute("data-count"));
    var dec = parseInt(el.getAttribute("data-decimals") || "0", 10);
    var fmt = function (v) { return v.toFixed(dec).replace(".", ","); };
    if (reduce || !hasIO) { el.textContent = fmt(to); return; }
    el.textContent = fmt(0);
    onVisible(el, function () {
      var t0 = null, dur = 1400;
      requestAnimationFrame(function frame(t) {
        if (t0 === null) t0 = t;
        var p = Math.max(0, Math.min((t - t0) / dur, 1));
        el.textContent = fmt(to * (1 - Math.pow(1 - p, 3)));
        if (p < 1) requestAnimationFrame(frame);
      });
    }, 0.3);
  });

  /* En-tête : masqué en descendant, visible en remontant */
  var header = $(".site-header");
  var mobileBar = $(".mobile-bar");
  var lastY = window.scrollY;
  window.addEventListener("scroll", function () {
    var y = window.scrollY;
    header.classList.toggle("is-scrolled", y > 8);
    var navOpen = $(".nav.open") || $(".has-menu.open");
    header.classList.toggle("is-hidden", y > 400 && y > lastY + 4 && !navOpen);
    if (y < lastY - 4) header.classList.remove("is-hidden");
    if (mobileBar) mobileBar.classList.toggle("show", y > 480);
    lastY = y;
  }, { passive: true });

  /* Menu mobile */
  var burger = $(".burger");
  var nav = $(".nav");
  if (burger && nav) {
    var setNav = function (open) {
      burger.setAttribute("aria-expanded", String(open));
      /* Le menu démarre sous l'en-tête, où qu'il soit (bandeau d'engagements visible ou non) */
      if (open) nav.style.top = Math.max(0, Math.round(burger.closest(".site-header").getBoundingClientRect().bottom)) + "px";
      nav.classList.toggle("open", open);
      document.body.style.overflow = open ? "hidden" : "";
    };
    burger.addEventListener("click", function () { setNav(burger.getAttribute("aria-expanded") !== "true"); });
    $$("a", nav).forEach(function (a) { a.addEventListener("click", function () { setNav(false); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("open")) { setNav(false); burger.focus(); } });
  }

  /* Sous-menu Services */
  $$(".has-menu").forEach(function (item) {
    var btn = $(".nav-btn", item);
    var desktop = window.matchMedia("(min-width: 921px) and (hover: hover)");
    function set(open) { item.classList.toggle("open", open); btn.setAttribute("aria-expanded", String(open)); }
    btn.addEventListener("click", function () { set(!item.classList.contains("open")); });
    item.addEventListener("mouseenter", function () { if (desktop.matches) set(true); });
    item.addEventListener("mouseleave", function () { if (desktop.matches) set(false); });
    item.addEventListener("keydown", function (e) { if (e.key === "Escape") { set(false); btn.focus(); } });
    document.addEventListener("click", function (e) { if (!item.contains(e.target)) set(false); });
  });

  /* Diaporama du héros */
  var show = $(".show");
  if (show) {
    var slides = $$(".show-slide", show);
    var dots = $$(".show-dot", show);
    var wipe = $(".show-wipe", show);
    var svc = $(".show-svc", show), lab = $(".show-label", show);
    var pauseBtn = $(".show-pause", show);
    var labels = dots.map(function (d) { return d.getAttribute("aria-label").replace(/^Photo\s*\d+\s*:\s*/, ""); });
    var svcs = slides.map(function (s, i) { return s.getAttribute("data-svc") || ""; });
    var cur = 0, timer = null, DUR = 5500, paused = reduce;
    show.style.setProperty("--dur", DUR + "ms");
    function go(n) {
      if (n === cur) return;
      var prev = slides[cur];
      n = (n + slides.length) % slides.length;
      slides.forEach(function (s) { s.classList.remove("is-prev", "is-entering"); });
      prev.classList.remove("is-active"); prev.classList.add("is-prev"); prev.setAttribute("aria-hidden", "true");
      var next = slides[n];
      var img = $("img", next);
      if (img.loading === "lazy") img.loading = "eager";
      next.classList.add("is-active"); next.setAttribute("aria-hidden", "false");
      if (!reduce) {
        void next.offsetWidth;
        next.classList.add("is-entering");
        if (wipe) { wipe.classList.remove("run"); void wipe.offsetWidth; wipe.classList.add("run"); }
      }
      dots.forEach(function (d, i) {
        d.classList.toggle("is-active", i === n);
        d.classList.toggle("is-done", i < n);
        var sp = $("span", d); sp.style.animation = "none"; void sp.offsetWidth; sp.style.animation = "";
      });
      svc.textContent = svcs[n]; lab.textContent = labels[n];
      cur = n;
      schedule();
    }
    function schedule() {
      clearTimeout(timer);
      if (!paused) timer = setTimeout(function () { go(cur + 1); }, DUR);
    }
    dots.forEach(function (d, i) { d.addEventListener("click", function () { go(i); }); });
    pauseBtn.addEventListener("click", function () {
      paused = !paused;
      show.classList.toggle("is-paused", paused);
      pauseBtn.setAttribute("aria-label", paused ? "Reprendre le défilement" : "Mettre en pause le défilement");
      schedule();
    });
    show.classList.toggle("is-paused", paused);
    if (paused) pauseBtn.setAttribute("aria-label", "Reprendre le défilement");
    document.addEventListener("visibilitychange", function () { if (document.hidden) clearTimeout(timer); else schedule(); });
    /* Glisser sur mobile */
    var sx = null;
    show.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    show.addEventListener("touchend", function (e) {
      if (sx === null) return;
      var dx = e.changedTouches[0].clientX - sx;
      if (Math.abs(dx) > 40) go(cur + (dx < 0 ? 1 : -1));
      sx = null;
    });
    schedule();
  }

  /* Panneaux de services */
  $$(".panels").forEach(function (wrap) {
    var panels = $$(".panel", wrap);
    function open(p) { panels.forEach(function (x) { x.classList.toggle("is-open", x === p); }); }
    panels.forEach(function (p) {
      p.addEventListener("mouseenter", function () { open(p); });
      $("a", p).addEventListener("focus", function () { open(p); });
    });
  });

  /* Déroulé : progression liée au défilement */
  var stepsList = $(".steps");
  if (stepsList) {
    var stepEls = $$(".step", stepsList);
    var counter = $(".pc-now");
    var active = 0;
    var tick = function () {
      var r = stepsList.getBoundingClientRect();
      var mid = window.innerHeight * 0.55;
      var p = Math.max(0, Math.min(1, (mid - r.top) / r.height));
      stepsList.style.setProperty("--p", p.toFixed(3));
      var a = 0;
      stepEls.forEach(function (s, i) { if (s.getBoundingClientRect().top < mid) a = i; });
      stepEls.forEach(function (s, i) { s.classList.toggle("is-active", i === a); s.classList.toggle("is-past", i < a); });
      if (a !== active && counter) {
        active = a;
        counter.textContent = a + 1;
        counter.classList.remove("flip"); void counter.offsetWidth; counter.classList.add("flip");
      }
    };
    if (reduce) { stepsList.style.setProperty("--p", "1"); stepEls.forEach(function (s) { s.classList.add("is-past"); }); }
    else { window.addEventListener("scroll", tick, { passive: true }); window.addEventListener("resize", tick); tick(); }
  }

  /* Rails (photos, vidéos) : glisser, boutons, progression */
  $$(".rail").forEach(function (rail) {
    var scope = rail.closest("section") || document;
    var bar = $(".rail-progress span", scope);
    var btns = $$(".rail-btn", scope);
    var upd = function () {
      var max = rail.scrollWidth - rail.clientWidth;
      var ratio = rail.clientWidth / rail.scrollWidth;
      var p = max > 0 ? rail.scrollLeft / max : 0;
      if (bar) { bar.style.width = (ratio * 100) + "%"; bar.style.left = (p * (100 - ratio * 100)) + "%"; }
      if (btns[0]) btns[0].disabled = rail.scrollLeft < 4;
      if (btns[1]) btns[1].disabled = rail.scrollLeft > max - 4;
    };
    rail.addEventListener("scroll", upd, { passive: true });
    window.addEventListener("resize", upd);
    upd();
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        var item = rail.firstElementChild;
        var step = item ? (item.getBoundingClientRect().width + 20) * Math.max(1, Math.floor(rail.clientWidth / (item.getBoundingClientRect().width + 20)) - 1) : 300;
        rail.scrollBy({ left: step * parseInt(b.getAttribute("data-dir"), 10), behavior: reduce ? "auto" : "smooth" });
      });
    });
    rail.addEventListener("keydown", function (e) {
      if (!btns.length) return;
      if (e.key === "ArrowRight") { e.preventDefault(); btns[1].click(); }
      if (e.key === "ArrowLeft") { e.preventDefault(); btns[0].click(); }
    });
    var down = false, startX = 0, startL = 0, moved = 0;
    rail.addEventListener("pointerdown", function (e) {
      if (e.pointerType !== "mouse") return;
      down = true; moved = 0; startX = e.clientX; startL = rail.scrollLeft;
    });
    window.addEventListener("pointermove", function (e) {
      if (!down) return;
      var dx = e.clientX - startX;
      moved = Math.max(moved, Math.abs(dx));
      if (moved > 5) rail.classList.add("is-drag");
      rail.scrollLeft = startL - dx;
    });
    window.addEventListener("pointerup", function () {
      if (!down) return;
      down = false;
      setTimeout(function () { rail.classList.remove("is-drag"); }, 0);
    });
    rail.addEventListener("click", function (e) { if (moved > 5) { e.preventDefault(); e.stopPropagation(); } }, true);
  });

  /* Galerie : filtres + visionneuse */
  var gallery = $(".gallery");
  if (gallery) {
    var items = $$(".gallery-item", gallery);
    $$(".filters .chip").forEach(function (chip, _, all) {
      chip.addEventListener("click", function () {
        var f = chip.getAttribute("data-filter");
        all.forEach(function (c) { c.setAttribute("aria-pressed", String(c === chip)); });
        items.forEach(function (it, i) {
          var show = f === "all" || it.getAttribute("data-cat").split(" ").indexOf(f) !== -1;
          it.hidden = !show;
          if (show && !reduce) { it.classList.remove("pop"); void it.offsetWidth; it.style.animationDelay = (i % 9) * 40 + "ms"; it.classList.add("pop"); }
        });
      });
    });
    var dlg = $(".lightbox");
    var lbImg = $("img", dlg), lbCap = $("p", dlg), lbCount = $(".lb-count", dlg);
    var cur2 = 0;
    var visible = function () { return items.filter(function (it) { return !it.hidden; }); };
    var showLb = function (idx) {
      var list = visible();
      cur2 = (idx + list.length) % list.length;
      var it = list[cur2];
      lbImg.src = it.getAttribute("data-full");
      lbImg.alt = $("img", it).alt;
      lbCap.textContent = $("figcaption", it).textContent.trim();
      if (lbCount) lbCount.textContent = (cur2 + 1) + " / " + list.length;
    };
    items.forEach(function (it) {
      $("button", it).addEventListener("click", function () {
        showLb(visible().indexOf(it));
        if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
      });
    });
    $(".lb-close", dlg).addEventListener("click", function () { dlg.close(); });
    $(".lb-prev", dlg).addEventListener("click", function () { showLb(cur2 - 1); });
    $(".lb-next", dlg).addEventListener("click", function () { showLb(cur2 + 1); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg || e.target.classList.contains("lightbox-inner")) dlg.close(); });
    dlg.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") showLb(cur2 - 1);
      if (e.key === "ArrowRight") showLb(cur2 + 1);
    });
    var tx = null;
    dlg.addEventListener("touchstart", function (e) { tx = e.touches[0].clientX; }, { passive: true });
    dlg.addEventListener("touchend", function (e) {
      if (tx === null) return;
      var dx = e.changedTouches[0].clientX - tx;
      if (Math.abs(dx) > 50) showLb(cur2 + (dx < 0 ? 1 : -1));
      tx = null;
    });
  }

  /* FAQ : une seule question ouverte à la fois */
  $$(".faq").forEach(function (faq) {
    var ds = $$("details", faq);
    ds.forEach(function (d) {
      d.addEventListener("toggle", function () { if (d.open) ds.forEach(function (o) { if (o !== d) o.open = false; }); });
    });
  });

  var DATA = window.DR_COMMUNES || [];
  var byName = function (v) { var n = norm(v); return DATA.filter(function (c) { return norm(c.n) === n; })[0]; };

  /* Carte des zones + vérification de commune */
  var map = $(".zmap");
  if (map) {
    $$(".pt", map).forEach(function (g, i) { g.style.setProperty("--i", i); });
    onVisible(map, function () { map.classList.add("is-in"); }, 0.25);
  }
  function highlight(name) {
    $$(".zmap .pt").forEach(function (g) {
      var hit = name && g.getAttribute("data-n") === name;
      g.classList.toggle("hit", hit);
      var pulse = $(".pulse", g);
      if (hit && !pulse) {
        var c = $("circle", g);
        pulse = document.createElementNS("http://www.w3.org/2000/svg", "circle");
        pulse.setAttribute("class", "pulse");
        pulse.setAttribute("cx", c.getAttribute("cx")); pulse.setAttribute("cy", c.getAttribute("cy")); pulse.setAttribute("r", "10");
        g.insertBefore(pulse, c);
      } else if (!hit && pulse) pulse.remove();
    });
    $$(".communes li").forEach(function (li) { li.classList.toggle("hit", li.getAttribute("data-n") === name); });
  }
  var checker = $(".checker");
  if (checker && DATA.length) {
    var input = $("input", checker), list = $(".checker-list", checker), result = $(".checker-result", checker);
    var act = -1, matches = [];
    var render = function () {
      var q = norm(input.value);
      list.innerHTML = ""; act = -1;
      if (q.length < 2) { list.hidden = true; input.setAttribute("aria-expanded", "false"); return; }
      matches = DATA.filter(function (c) { return norm(c.n).indexOf(q) !== -1 || c.cp.indexOf(q) === 0; }).slice(0, 8);
      if (!matches.length) { list.hidden = true; input.setAttribute("aria-expanded", "false"); return; }
      matches.forEach(function (c, i) {
        var li = document.createElement("li");
        li.id = "commune-opt-" + i; li.setAttribute("role", "option");
        li.innerHTML = "<strong>" + esc(c.n) + "</strong><span>" + c.cp + "</span>";
        li.addEventListener("mousedown", function (e) { e.preventDefault(); pick(c); });
        list.appendChild(li);
      });
      list.hidden = false; input.setAttribute("aria-expanded", "true");
    };
    var move = function (n) {
      var lis = $$("li", list);
      act = (n + lis.length) % lis.length;
      lis.forEach(function (li, i) { li.setAttribute("aria-selected", String(i === act)); });
      input.setAttribute("aria-activedescendant", lis[act].id);
    };
    var pick = function (c) {
      input.value = c.n;
      list.hidden = true; input.setAttribute("aria-expanded", "false"); input.removeAttribute("aria-activedescendant");
      result.className = "checker-result ok";
      result.innerHTML = "<p><strong>Oui, nous intervenons à " + esc(c.n) + " (" + c.cp + ").</strong><br>Déplacement et devis gratuits. <a class=\"link\" href=\"/contact/?cp=" + c.cp + "#devis\">Décrire mon projet</a></p>";
      highlight(c.n);
    };
    var miss = function () {
      var v = input.value.trim();
      if (!v) return;
      result.className = "checker-result maybe";
      result.innerHTML = "<p><strong>" + esc(v) + " ne figure pas dans notre liste.</strong><br>Nous intervenons aussi autour des communes desservies. Appelez le <a class=\"link\" href=\"tel:+33760179824\">07 60 17 98 24</a> pour vérifier.</p>";
      highlight(null);
    };
    var submitCheck = function () {
      var exact = byName(input.value) || DATA.filter(function (c) { return c.cp === input.value.trim(); })[0];
      if (exact) pick(exact); else if (matches.length === 1 && !list.hidden) pick(matches[0]); else miss();
    };
    input.addEventListener("input", function () { render(); result.className = "checker-result"; });
    input.addEventListener("keydown", function (e) {
      var open = !list.hidden && matches.length;
      if (e.key === "ArrowDown" && open) { e.preventDefault(); move(act + 1); }
      else if (e.key === "ArrowUp" && open) { e.preventDefault(); move(act - 1); }
      else if (e.key === "Enter") { e.preventDefault(); if (open && act >= 0) pick(matches[act]); else submitCheck(); }
      else if (e.key === "Escape") list.hidden = true;
    });
    input.addEventListener("blur", function () { setTimeout(function () { list.hidden = true; }, 120); });
    $("button", checker).addEventListener("click", submitCheck);
    $$(".zmap .pt").forEach(function (g) {
      g.addEventListener("click", function () { var c = byName(g.getAttribute("data-n")); if (c) pick(c); });
    });
  }

  /* ---------------- Formulaire de devis ---------------- */
  var form = $("#quote-form");
  if (form) {
    var panels = $$(".qf-panel", form);
    var stepBtns = $$(".qf-step-btn", form);
    var barFill = $(".qf-bar span", form);
    var status = $(".qf-status", form);
    var errBox = $(".qf-error", form);
    var prevBtn = $("[data-prev]", form), nextBtn = $("[data-next]", form), sendBtn = $("[type=submit]", form);
    var NAMES = ["Travaux", "Logement", "Délai et lieu", "Coordonnées"];
    var step = 0, reached = 0;
    var photos = [];

    var val = function (n) { var el = form.elements[n]; return el ? el.value : ""; };
    var checked = function (n) { return $$("input[name='" + n + "']:checked", form).map(function (i) { return i.getAttribute("data-label") || i.value; }); };

    /* Surface */
    var surf = $("#q-surface", form), out = $(".surface-out", form);
    var surfText = function () { return surf.value >= 150 ? "150 m² et plus" : surf.value + " m²"; };
    var updSurf = function () {
      out.textContent = surfText();
      surf.setAttribute("aria-valuetext", surfText());
      surf.style.setProperty("--fill", ((surf.value - surf.min) / (surf.max - surf.min) * 100) + "%");
    };
    surf.addEventListener("input", function () { updSurf(); recap(); });
    updSurf();

    /* Récapitulatif */
    function setRecap(key, text) {
      var dd = $("[data-recap='" + key + "']", form);
      if (!dd) return;
      if (dd.textContent !== text) { dd.textContent = text; dd.classList.remove("flash"); void dd.offsetWidth; dd.classList.add("flash"); }
      dd.classList.toggle("empty", text === "À choisir" || text === "À préciser");
    }
    function recap() {
      var t = checked("travaux[]");
      setRecap("travaux", t.length ? t.join(", ") : "À choisir");
      var p = checked("pieces[]");
      setRecap("logement", val("bien") + ", " + surfText() + (p.length ? ", " + p.join(", ") : ""));
      var place = [val("code_postal"), val("commune")].filter(Boolean).join(" ");
      setRecap("lieu", val("delai") + (place ? ", " + place : ""));
    }
    form.addEventListener("change", recap);
    form.addEventListener("input", function (e) { if (e.target.name === "code_postal" || e.target.name === "commune") recap(); });

    /* Navigation entre étapes */
    function go(n, dir) {
      panels[step].hidden = true;
      step = n; reached = Math.max(reached, n);
      var p = panels[step];
      p.hidden = false;
      if (!reduce) { p.classList.remove("enter-fwd", "enter-back"); void p.offsetWidth; p.classList.add(dir < 0 ? "enter-back" : "enter-fwd"); }
      form.setAttribute("data-step", step);
      stepBtns.forEach(function (b, i) {
        b.classList.toggle("is-current", i === step);
        b.classList.toggle("is-done", i < step || (i <= reached && i !== step && i < reached));
        b.disabled = i > reached;
        if (i === step) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current");
      });
      $$(".qf-recap [data-goto]", form).forEach(function (b) { b.disabled = +b.getAttribute("data-goto") > reached || +b.getAttribute("data-goto") === step; });
      barFill.style.width = ((step + 1) * 25) + "%";
      prevBtn.hidden = step === 0;
      nextBtn.hidden = step === 3;
      sendBtn.hidden = step !== 3;
      status.textContent = "Étape " + (step + 1) + " sur 4 : " + NAMES[step];
      hideErr();
    }
    function showErr(msg) { errBox.textContent = msg; errBox.classList.remove("show"); void errBox.offsetWidth; errBox.classList.add("show"); }
    function hideErr() { errBox.classList.remove("show"); errBox.textContent = ""; }
    function fieldErr(el, msg) {
      var f = el.closest(".field");
      var p = $(".field-error", f);
      if (!p) { p = document.createElement("p"); p.className = "field-error"; p.id = el.id + "-err"; f.appendChild(p); }
      p.textContent = msg;
      el.setAttribute("aria-invalid", "true"); el.setAttribute("aria-describedby", p.id);
    }
    function clearErr(el) {
      el.removeAttribute("aria-invalid"); el.removeAttribute("aria-describedby");
      var f = el.closest(".field"), p = f && $(".field-error", f);
      if (p) p.remove();
    }
    function validate(s) {
      if (s === 0 && !checked("travaux[]").length) { showErr("Choisissez au moins un type de travaux pour continuer."); return false; }
      var ok = true, first = null;
      $$("input[required]", panels[s]).forEach(function (el) {
        clearErr(el);
        var v = el.value.trim(), msg = "";
        if (!v) msg = el.name === "code_postal" ? "Indiquez le code postal du chantier." : "Ce champ est nécessaire pour vous rappeler.";
        else if (el.name === "code_postal" && !/^\d{5}$/.test(v)) msg = "Le code postal compte 5 chiffres.";
        else if (el.type === "tel" && v.replace(/\D/g, "").length < 9) msg = "Vérifiez le numéro : il manque des chiffres.";
        if (msg) { ok = false; fieldErr(el, msg); if (!first) first = el; }
      });
      var em = panels[s].querySelector("input[type=email]");
      if (em && em.value.trim() && !/^\S+@\S+\.\S+$/.test(em.value.trim())) { ok = false; fieldErr(em, "Vérifiez l'adresse e-mail."); if (!first) first = em; }
      if (first) first.focus();
      return ok;
    }
    nextBtn.addEventListener("click", function () {
      if (!validate(step)) return;
      go(step + 1, 1);
      var lg = $("legend", panels[step]); lg.setAttribute("tabindex", "-1"); lg.focus({ preventScroll: true });
      var top = form.getBoundingClientRect().top;
      if (top < 0) form.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
    });
    prevBtn.addEventListener("click", function () { go(step - 1, -1); });
    $$("[data-goto]", form).forEach(function (b) {
      b.addEventListener("click", function () {
        var n = +b.getAttribute("data-goto");
        if (n > reached || n === step) return;
        if (n > step && !validate(step)) return;
        go(n, n < step ? -1 : 1);
      });
    });
    form.addEventListener("keydown", function (e) {
      if (e.key === "Enter" && e.target.tagName === "INPUT" && e.target.type !== "checkbox" && e.target.type !== "radio" && step < 3) {
        e.preventDefault(); nextBtn.click();
      }
    });
    $$("input, textarea", form).forEach(function (el) { el.addEventListener("input", function () { clearErr(el); }); });
    $$("input[name='travaux[]']", form).forEach(function (el) { el.addEventListener("change", hideErr); });

    /* Code postal : commune et zone */
    var cpIn = $("#q-cp", form), villeIn = $("#q-ville", form), cpRes = $(".cp-result", form), dl = $("#q-ville-list", form);
    dl.innerHTML = DATA.map(function (c) { return "<option value=\"" + esc(c.n) + "\"></option>"; }).join("");
    function cpCheck() {
      var cp = cpIn.value.replace(/\D/g, "").slice(0, 5);
      if (cpIn.value !== cp) cpIn.value = cp;
      if (cp.length < 5) { cpRes.innerHTML = ""; return; }
      var found = DATA.filter(function (c) { return c.cp === cp; });
      if (found.length) {
        if (found.length === 1 || !byName(villeIn.value) || byName(villeIn.value).cp !== cp) villeIn.value = found[0].n;
        var html = "<div class=\"ok\"><p><strong>Secteur desservi.</strong> Visite et devis gratuits.</p>";
        if (found.length > 1) {
          html += "<div class=\"cp-pick\" role=\"group\" aria-label=\"Choisir la commune\">" + found.map(function (c) {
            return "<button type=\"button\" aria-pressed=\"" + (c.n === villeIn.value) + "\">" + esc(c.n) + "</button>";
          }).join("") + "</div>";
        }
        cpRes.innerHTML = html + "</div>";
        $$(".cp-pick button", cpRes).forEach(function (b) {
          b.addEventListener("click", function () {
            villeIn.value = b.textContent;
            $$(".cp-pick button", cpRes).forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
            recap();
          });
        });
      } else if (/^(77|91|94)/.test(cp)) {
        cpRes.innerHTML = "<div class=\"ok\"><p><strong>Secteur desservi.</strong> Visite et devis gratuits.</p></div>";
      } else {
        cpRes.innerHTML = "<div class=\"maybe\"><p><strong>En dehors de nos départements habituels (77, 91, 94).</strong> Vous pouvez tout de même envoyer votre demande : nous vous répondrons.</p></div>";
      }
      recap();
    }
    cpIn.addEventListener("input", cpCheck);
    villeIn.addEventListener("change", function () {
      var c = byName(villeIn.value);
      if (c && cpIn.value !== c.cp) { cpIn.value = c.cp; clearErr(cpIn); cpCheck(); }
    });

    /* Photos : aperçu, suppression, compression avant envoi */
    var fileIn = $("#q-photos", form), dropList = $(".drop-list", form), drop = $(".drop", form);
    var MAXP = 6;
    function renderPhotos() {
      dropList.innerHTML = "";
      photos.forEach(function (f, i) {
        var li = document.createElement("li");
        var img = document.createElement("img");
        img.alt = f.name; img.src = URL.createObjectURL(f);
        img.onload = function () { URL.revokeObjectURL(img.src); };
        var b = document.createElement("button");
        b.type = "button"; b.innerHTML = CLOSE; b.setAttribute("aria-label", "Retirer " + f.name);
        b.addEventListener("click", function () { photos.splice(i, 1); renderPhotos(); });
        li.appendChild(img); li.appendChild(b); dropList.appendChild(li);
      });
    }
    function addFiles(list) {
      Array.prototype.forEach.call(list, function (f) {
        if (photos.length >= MAXP) return;
        if (!/^image\//.test(f.type) && !/\.(heic|heif)$/i.test(f.name)) return;
        photos.push(f);
      });
      if (list.length && photos.length >= MAXP) showErr("6 photos au plus : les suivantes n'ont pas été ajoutées.");
      renderPhotos();
    }
    fileIn.addEventListener("change", function () { addFiles(fileIn.files); fileIn.value = ""; });
    ["dragenter", "dragover"].forEach(function (t) { drop.addEventListener(t, function (e) { e.preventDefault(); drop.classList.add("is-over"); }); });
    ["dragleave", "drop"].forEach(function (t) { drop.addEventListener(t, function (e) { e.preventDefault(); drop.classList.remove("is-over"); }); });
    drop.addEventListener("drop", function (e) { if (e.dataTransfer) addFiles(e.dataTransfer.files); });

    function compress(file) {
      return new Promise(function (resolve) {
        if (!/^image\/(jpeg|png|webp)$/.test(file.type)) { resolve(file); return; }
        var img = new Image(), url = URL.createObjectURL(file);
        img.onload = function () {
          var max = 1600, w = img.naturalWidth, h = img.naturalHeight, k = Math.min(1, max / Math.max(w, h));
          var c = document.createElement("canvas");
          c.width = Math.round(w * k); c.height = Math.round(h * k);
          c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
          URL.revokeObjectURL(url);
          c.toBlob(function (b) {
            resolve(b && b.size < file.size ? new File([b], file.name.replace(/\.\w+$/, "") + ".jpg", { type: "image/jpeg" }) : file);
          }, "image/jpeg", 0.82);
        };
        img.onerror = function () { URL.revokeObjectURL(url); resolve(file); };
        img.src = url;
      });
    }

    /* Préremplissage : /contact/?travaux=Peinture ou ?cp=77000 */
    var qs = new URLSearchParams(location.search);
    if (qs.get("travaux")) $$("input[name='travaux[]']", form).forEach(function (el) { if (el.value === qs.get("travaux")) el.checked = true; });
    if (qs.get("cp")) { cpIn.value = qs.get("cp"); cpCheck(); }
    var pr = qs.get("profil") && $("input[name='profil'][value='" + qs.get("profil").replace(/[^a-z]/g, "") + "']", form);
    if (pr) pr.checked = true;

    /* Envoi */
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!validate(3)) return;
      sendBtn.disabled = true;
      sendBtn.textContent = photos.length ? "Préparation des photos…" : "Envoi en cours…";
      Promise.all(photos.map(compress)).then(function (files) {
        var fd = new FormData(form);
        fd.delete("photos[]");
        files.forEach(function (f) { fd.append("photos[]", f, f.name); });
        sendBtn.textContent = "Envoi en cours…";
        return fetch(form.action, { method: "POST", body: fd, headers: { Accept: "application/json" } });
      }).then(function (r) {
        return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; });
      }).then(function (res) {
        if (!res.ok || !res.j.ok) throw new Error(res.j && res.j.error);
        var chips = checked("travaux[]").concat([surfText(), val("delai"), [val("code_postal"), val("commune")].filter(Boolean).join(" ")]).filter(Boolean);
        var done = document.createElement("div");
        done.className = "qf qf-done"; done.setAttribute("tabindex", "-1");
        done.innerHTML = "<div class=\"qf-done-mark\">" + CHECK + "</div><h3>Demande envoyée.</h3><p>Merci " + esc(val("prenom")) + ". Nous vous rappelons au " + esc(val("telephone")) + " pour convenir d'une visite. En cas d'urgence : <a class=\"link\" href=\"tel:+33760179824\">07 60 17 98 24</a>.</p><ul class=\"recap-chips\">" +
          chips.map(function (c) { return "<li>" + esc(c) + "</li>"; }).join("") + "</ul>";
        form.replaceWith(done);
        done.focus();
      }).catch(function (err) {
        sendBtn.disabled = false;
        sendBtn.textContent = "Envoyer ma demande";
        showErr((err && err.message) ? err.message : "L'envoi n'a pas abouti. Réessayez ou appelez le 07 60 17 98 24.");
      });
    });

    go(0, 1);
    recap();
  }

  /* Vidéos TikTok : le lecteur n'est chargé qu'au clic (rien de TikTok avant), une vidéo à la fois */
  var ttBoxes = $$(".tt");
  function ttStop(box) {
    var f = $("iframe", box);
    if (f && box._btn) { box.replaceChild(box._btn, f); box.classList.remove("is-playing"); }
  }
  ttBoxes.forEach(function (box) {
    var btn = $(".tt-play", box);
    if (!btn) return;
    box._btn = btn;
    btn.addEventListener("click", function () {
      ttBoxes.forEach(function (o) { if (o !== box) ttStop(o); });
      var f = document.createElement("iframe");
      f.src = "https://www.tiktok.com/player/v1/" + box.getAttribute("data-tt") + "?autoplay=1&music_info=0&description=0&rel=0";
      f.title = "Vidéo TikTok de DirectRenova";
      f.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture";
      f.allowFullscreen = true;
      box.classList.add("is-playing");
      box.replaceChild(f, btn);
    });
  });

  /* Devis express (accueil) : envoi direct, une demande n'est jamais bloquée côté client hors nom/téléphone */
  var quick = $(".quick");
  if (quick) {
    var qErr = $(".quick-error", quick), qBtn = $("button[type=submit]", quick);
    quick.addEventListener("submit", function (e) {
      e.preventDefault();
      var nom = $("[name=nom]", quick), tel = $("[name=telephone]", quick);
      [nom, tel].forEach(function (el) { el.removeAttribute("aria-invalid"); });
      var miss = [nom, tel].filter(function (el) { return !el.value.trim(); });
      if (miss.length) {
        miss.forEach(function (el) { el.setAttribute("aria-invalid", "true"); });
        qErr.textContent = "Indiquez votre nom et votre téléphone pour être rappelé.";
        miss[0].focus();
        return;
      }
      qErr.textContent = "";
      qBtn.disabled = true; qBtn.textContent = "Envoi en cours…";
      fetch(quick.action, { method: "POST", body: new FormData(quick), headers: { Accept: "application/json" } })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (!res.ok || !res.j.ok) throw new Error(res.j && res.j.error);
          $(".quick-form", quick).hidden = true;
          var done = $(".quick-done", quick); done.hidden = false; done.focus();
        })
        .catch(function (err) {
          qErr.textContent = (err && err.message) ? err.message : "L'envoi n'a pas abouti. Réessayez ou appelez le 07 60 17 98 24.";
          qBtn.disabled = false; qBtn.textContent = "Recevoir mon devis gratuit";
        });
    });
  }

  /* Avant / après : glisser (souris ou doigt) ; le champ range reste pour le clavier */
  $$(".ba-slider").forEach(function (sl) {
    var r = $(".ba-range", sl), down = false;
    var set = function (v) { v = Math.max(0, Math.min(100, v)); r.value = v; sl.style.setProperty("--p", v + "%"); };
    var fromX = function (x) { var b = sl.getBoundingClientRect(); set((x - b.left) / b.width * 100); };
    r.addEventListener("input", function () { set(+r.value); });
    sl.addEventListener("pointerdown", function (e) { down = true; fromX(e.clientX); if (e.pointerType === "mouse") sl.setPointerCapture(e.pointerId); });
    sl.addEventListener("pointermove", function (e) { if (down) fromX(e.clientX); });
    ["pointerup", "pointercancel", "pointerleave"].forEach(function (t) { sl.addEventListener(t, function () { down = false; }); });
  });
})();
