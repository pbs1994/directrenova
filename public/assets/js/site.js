/* DirectRenova — interactions */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* En-tête : ombre au défilement + barre mobile */
  var header = $(".site-header");
  var mobileBar = $(".mobile-bar");
  function onScroll() {
    var y = window.scrollY;
    if (header) header.classList.toggle("is-scrolled", y > 8);
    if (mobileBar) mobileBar.classList.toggle("show", y > 480);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* Menu mobile */
  var burger = $(".burger");
  var nav = $(".nav");
  if (burger && nav) {
    burger.addEventListener("click", function () {
      var open = burger.getAttribute("aria-expanded") === "true";
      burger.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("open", !open);
      document.body.style.overflow = open ? "" : "hidden";
    });
    $$("a", nav).forEach(function (a) {
      a.addEventListener("click", function () {
        burger.setAttribute("aria-expanded", "false");
        nav.classList.remove("open");
        document.body.style.overflow = "";
      });
    });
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

  /* Comparateur avant / après */
  $$(".compare").forEach(function (box) {
    var range = $("input[type=range]", box);
    var tags = $$(".compare-tag", box);
    function set(v) {
      box.style.setProperty("--pos", v + "%");
      if (tags[0]) tags[0].style.opacity = v < 14 ? 0 : 1;
      if (tags[1]) tags[1].style.opacity = v > 86 ? 0 : 1;
    }
    range.addEventListener("input", function () { set(range.value); });
    set(range.value);

    /* Moment d'introduction : la ligne balaie l'image une seule fois */
    if (box.hasAttribute("data-intro") && !reduce && "IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        if (!entries[0].isIntersecting) return;
        io.disconnect();
        var start = null, from = 92, to = 50, dur = 1500;
        set(from);
        function frame(t) {
          if (start === null) start = t;
          var p = Math.min((t - start) / dur, 1);
          var e = 1 - Math.pow(1 - p, 3);
          var v = from + (to - from) * e;
          set(v); range.value = v;
          if (p < 1) requestAnimationFrame(frame);
        }
        setTimeout(function () { requestAnimationFrame(frame); }, 350);
      }, { threshold: 0.5 });
      io.observe(box);
    }
  });

  /* Services : la photo suit la ligne survolée */
  var visual = $(".service-visual");
  if (visual) {
    var imgs = $$("img", visual);
    var cap = $("figcaption", visual);
    $$(".service-link").forEach(function (link, i) {
      function activate() {
        $$(".service-link").forEach(function (l) { l.classList.remove("is-active"); });
        link.classList.add("is-active");
        imgs.forEach(function (im, j) { im.classList.toggle("is-active", i === j); });
        if (cap) cap.textContent = imgs[i].getAttribute("data-caption") || "";
      }
      link.addEventListener("mouseenter", activate);
      link.addEventListener("focus", activate);
    });
  }

  /* Déroulé : la ligne se remplit quand la section est visible */
  var steps = $(".steps");
  if (steps) {
    if (reduce || !("IntersectionObserver" in window)) {
      steps.style.setProperty("--progress", "100%"); steps.classList.add("is-on");
    } else {
      var so = new IntersectionObserver(function (entries) {
        if (!entries[0].isIntersecting) return;
        so.disconnect();
        steps.style.setProperty("--progress", "100%");
        steps.classList.add("is-on");
      }, { threshold: 0.45 });
      so.observe(steps);
    }
  }

  /* Galerie : filtres + visionneuse */
  var gallery = $(".gallery");
  if (gallery) {
    var items = $$(".gallery-item", gallery);
    $$(".filters .chip").forEach(function (chip, _, all) {
      chip.addEventListener("click", function () {
        var f = chip.getAttribute("data-filter");
        all.forEach(function (c) { c.setAttribute("aria-pressed", String(c === chip)); });
        items.forEach(function (it) {
          it.hidden = !(f === "all" || it.getAttribute("data-cat") === f);
        });
      });
    });

    var dlg = $(".lightbox");
    var lbImg = $("img", dlg);
    var lbCap = $("p", dlg);
    var cur = 0;
    function visible() { return items.filter(function (it) { return !it.hidden; }); }
    function show(idx) {
      var list = visible();
      cur = (idx + list.length) % list.length;
      var it = list[cur];
      var im = $("img", it);
      lbImg.src = it.getAttribute("data-full");
      lbImg.alt = im.alt;
      lbCap.textContent = $("figcaption", it).textContent.trim();
    }
    items.forEach(function (it) {
      $("button", it).addEventListener("click", function () {
        show(visible().indexOf(it));
        if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
      });
    });
    $(".lb-close", dlg).addEventListener("click", function () { dlg.close(); });
    $(".lb-prev", dlg).addEventListener("click", function () { show(cur - 1); });
    $(".lb-next", dlg).addEventListener("click", function () { show(cur + 1); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg || e.target.classList.contains("lightbox-inner")) dlg.close(); });
    dlg.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") show(cur - 1);
      if (e.key === "ArrowRight") show(cur + 1);
    });
    var tx = null;
    dlg.addEventListener("touchstart", function (e) { tx = e.touches[0].clientX; }, { passive: true });
    dlg.addEventListener("touchend", function (e) {
      if (tx === null) return;
      var dx = e.changedTouches[0].clientX - tx;
      if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1));
      tx = null;
    });
  }

  /* Vérification de commune */
  var checker = $(".checker");
  if (checker && window.DR_COMMUNES) {
    var input = $("input", checker);
    var list = $(".checker-list", checker);
    var result = $(".checker-result", checker);
    var data = window.DR_COMMUNES;
    var norm = function (s) {
      return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]+/g, " ").trim();
    };
    var active = -1, matches = [];
    function render() {
      var q = norm(input.value);
      list.innerHTML = "";
      active = -1;
      if (q.length < 2) { list.hidden = true; input.setAttribute("aria-expanded", "false"); return; }
      matches = data.filter(function (c) { return norm(c.n).indexOf(q) !== -1 || c.d.indexOf(q) === 0; }).slice(0, 8);
      if (!matches.length) { list.hidden = true; input.setAttribute("aria-expanded", "false"); return; }
      matches.forEach(function (c, i) {
        var li = document.createElement("li");
        li.id = "commune-opt-" + i;
        li.setAttribute("role", "option");
        li.innerHTML = "<strong></strong><span></span>";
        li.firstChild.textContent = c.n;
        li.lastChild.textContent = c.d;
        li.addEventListener("mousedown", function (e) { e.preventDefault(); pick(c); });
        list.appendChild(li);
      });
      list.hidden = false;
      input.setAttribute("aria-expanded", "true");
    }
    function highlight(n) {
      var lis = $$("li", list);
      active = (n + lis.length) % lis.length;
      lis.forEach(function (li, i) { li.setAttribute("aria-selected", String(i === active)); });
      input.setAttribute("aria-activedescendant", lis[active].id);
    }
    function pick(c) {
      input.value = c.n;
      list.hidden = true;
      input.setAttribute("aria-expanded", "false");
      input.removeAttribute("aria-activedescendant");
      result.className = "checker-result ok";
      result.innerHTML = '<p><strong></strong><br>Déplacement et devis gratuits. <a class="link" href="/contact/#devis">Décrire mon projet</a></p>';
      $("strong", result).textContent = "Oui, nous intervenons à " + c.n + " (" + c.d + ").";
      $$(".communes li").forEach(function (li) { li.classList.toggle("hit", li.textContent === c.n); });
    }
    function miss() {
      var v = input.value.trim();
      if (!v) return;
      result.className = "checker-result maybe";
      result.innerHTML = '<p><strong></strong><br>Nous intervenons aussi autour des communes listées. Appelez le <a class="link" href="tel:+33760179824">07 60 17 98 24</a> pour vérifier.</p>';
      $("strong", result).textContent = v + " ne figure pas dans notre liste.";
      $$(".communes li").forEach(function (li) { li.classList.remove("hit"); });
    }
    input.addEventListener("input", function () { render(); result.className = "checker-result"; });
    input.addEventListener("keydown", function (e) {
      var open = !list.hidden && matches.length;
      if (e.key === "ArrowDown" && open) { e.preventDefault(); highlight(active + 1); }
      else if (e.key === "ArrowUp" && open) { e.preventDefault(); highlight(active - 1); }
      else if (e.key === "Enter") {
        e.preventDefault();
        if (open && active >= 0) pick(matches[active]);
        else {
          var exact = data.filter(function (c) { return norm(c.n) === norm(input.value); })[0];
          if (exact) pick(exact); else if (open && matches.length === 1) pick(matches[0]); else miss();
        }
      } else if (e.key === "Escape") { list.hidden = true; }
    });
    input.addEventListener("blur", function () { setTimeout(function () { list.hidden = true; }, 120); });
    $("button", checker).addEventListener("click", function () {
      var exact = data.filter(function (c) { return norm(c.n) === norm(input.value); })[0];
      if (exact) pick(exact); else if (matches.length === 1 && !list.hidden) pick(matches[0]); else miss();
    });
  }

  /* Formulaire de devis en 4 étapes */
  var form = $("#quote-form");
  if (form) {
    var stepsEls = $$(".fstep", form);
    var bars = $$(".progress span", form);
    var label = $(".progress-label", form);
    var prev = $("[data-prev]", form);
    var next = $("[data-next]", form);
    var submit = $("[type=submit]", form);
    var status = $(".form-status", form);
    var idx = 0;
    var names = ["Travaux", "Pièces et surface", "Délai et lieu", "Coordonnées"];

    var surf = $("input.surface", form);
    var out = $("output", form);
    if (surf && out) {
      var upd = function () { out.textContent = surf.value >= 150 ? "150 m² et plus" : surf.value + " m²"; };
      surf.addEventListener("input", upd); upd();
    }

    function go(n) {
      idx = n;
      stepsEls.forEach(function (s, i) { s.hidden = i !== idx; });
      bars.forEach(function (b, i) { b.classList.toggle("done", i <= idx); });
      label.textContent = "Étape " + (idx + 1) + " sur 4 : " + names[idx];
      prev.hidden = idx === 0;
      next.hidden = idx === stepsEls.length - 1;
      submit.hidden = idx !== stepsEls.length - 1;
      status.className = "form-status";
    }
    function fieldError(el, msg) {
      var f = el.closest(".field");
      var p = $(".field-error", f);
      if (!p) { p = document.createElement("p"); p.className = "field-error"; p.id = el.id + "-err"; f.appendChild(p); }
      p.textContent = msg;
      el.setAttribute("aria-invalid", "true");
      el.setAttribute("aria-describedby", p.id);
    }
    function clearErr(el) {
      el.removeAttribute("aria-invalid");
      var f = el.closest(".field"); var p = f && $(".field-error", f);
      if (p) p.remove();
    }
    function validate() {
      var s = stepsEls[idx];
      if (idx === 0 && !$$("input[name='travaux[]']:checked", s).length) {
        status.className = "form-status err";
        status.textContent = "Choisissez au moins un type de travaux.";
        return false;
      }
      var ok = true, first = null;
      $$("input[required], textarea[required]", s).forEach(function (el) {
        clearErr(el);
        var v = el.value.trim();
        var msg = "";
        if (!v) msg = "Ce champ est nécessaire pour vous recontacter.";
        else if (el.type === "tel" && v.replace(/\D/g, "").length < 9) msg = "Vérifiez le numéro : il manque des chiffres.";
        else if (el.type === "email" && !/^\S+@\S+\.\S+$/.test(v)) msg = "Vérifiez l'adresse e-mail.";
        if (msg) { ok = false; fieldError(el, msg); if (!first) first = el; }
      });
      if (first) first.focus();
      return ok;
    }
    next.addEventListener("click", function () {
      if (!validate()) return;
      go(idx + 1);
      var leg = $("legend", stepsEls[idx]);
      if (leg) { leg.setAttribute("tabindex", "-1"); leg.focus(); }
    });
    prev.addEventListener("click", function () { go(idx - 1); });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!validate()) return;
      submit.disabled = true;
      submit.textContent = "Envoi en cours…";
      var fd = new FormData(form);
      fetch(form.action, { method: "POST", body: fd, headers: { Accept: "application/json" } })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (!res.ok || !res.j.ok) throw new Error(res.j && res.j.error);
          var recap = fd.getAll("travaux[]").concat(fd.getAll("pieces[]"));
          var done = document.createElement("div");
          done.className = "form-done";
          done.setAttribute("tabindex", "-1");
          done.innerHTML = '<h3>Demande envoyée.</h3><p>Merci. Nous vous rappelons rapidement pour convenir d\'une visite. En cas d\'urgence : <a class="link" href="tel:+33760179824">07 60 17 98 24</a>.</p><ul class="recap"></ul>';
          recap.forEach(function (t) { var li = document.createElement("li"); li.textContent = t; $(".recap", done).appendChild(li); });
          form.replaceWith(done);
          done.focus();
        })
        .catch(function (err) {
          submit.disabled = false;
          submit.textContent = "Envoyer ma demande";
          status.className = "form-status err";
          status.textContent = (err && err.message) ? err.message : "L'envoi n'a pas abouti. Réessayez ou appelez le 07 60 17 98 24.";
        });
    });
    $$("input, textarea", form).forEach(function (el) { el.addEventListener("input", function () { clearErr(el); }); });
    $$("input[name='travaux[]']", form).forEach(function (el) { el.addEventListener("change", function () { status.className = "form-status"; }); });

    /* Pré-sélection depuis une page service : /contact/?travaux=Peinture… */
    var pre = new URLSearchParams(location.search).get("travaux");
    if (pre) $$("input[name='travaux[]']", form).forEach(function (el) { if (el.value === pre) el.checked = true; });
    go(0);
  }
})();
