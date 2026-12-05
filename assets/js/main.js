(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* mobile menu */
  var btn = $(".menu-btn"), nav = $("#nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) { nav.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); btn.focus(); }
    });
  }

  /* counters */
  function runCount(el) {
    var to = parseInt(el.getAttribute("data-count"), 10), suffix = el.getAttribute("data-suffix") || "";
    if (reduce) { el.textContent = to + suffix; return; }
    var start = null, dur = 1600;
    (function tick(t) {
      if (start === null) start = t;
      var p = Math.min((t - start) / dur, 1), e = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(to * e) + suffix;
      if (p < 1) requestAnimationFrame(tick);
    })(performance.now());
  }
  var counters = $$("[data-count]");
  if (counters.length) {
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { if (en.isIntersecting) { runCount(en.target); io.unobserve(en.target); } });
      }, { threshold: .5 });
      counters.forEach(function (c) { io.observe(c); });
    } else counters.forEach(runCount);
  }

  /* forms */
  var CFG = window.SITE || {};
  $$("form[data-form]").forEach(function (form) {
    var status = $(".form-status", form);
    function say(kind, msg) { status.className = "form-status " + kind; status.textContent = msg; status.focus && status.setAttribute("tabindex", "-1"); status.focus(); }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if ($(".hp input", form).value) return;
      var ok = true, first = null;
      $$(".field", form).forEach(function (f) {
        var inp = $("input,select,textarea", f);
        if (!inp) return;
        var bad = inp.required && !inp.value.trim();
        if (!bad && inp.type === "email" && inp.value) bad = !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(inp.value);
        if (!bad && inp.type === "tel" && inp.value) bad = !/^\+?\d{7,15}$/.test(inp.value);
        f.classList.toggle("invalid", bad);
        if (bad) { ok = false; if (!first) first = inp; }
      });
      if (!ok) { first.focus(); say("bad", "Please fix the highlighted fields and send again."); return; }

      var data = [], title = form.getAttribute("data-title");
      $$(".field", form).forEach(function (f) {
        var inp = $("input,select,textarea", f), lab = $("label", f);
        if (inp && inp.value.trim()) data.push([lab ? lab.firstChild.textContent.trim() : inp.name, inp.value.trim()]);
      });
      var submit = $("button[type=submit]", form);

      var key = form.getAttribute("data-key"), url = (CFG.ENDPOINTS || {})[key];
      if (url) {
        submit.disabled = true; submit.textContent = "Sending…";
        var body = new URLSearchParams();
        body.append("_subject", title); body.append("subject", title);
        var extra = (CFG.FIELDS || {})[key] || {};
        Object.keys(extra).forEach(function (k) { body.append(k, extra[k]); });
        data.forEach(function (d) { body.append(d[0], d[1]); });
        var appsScript = /script\.google(usercontent)?\.com/.test(url);
        fetch(url, appsScript ? { method: "POST", mode: "no-cors", body: body }
                              : { method: "POST", headers: { "Accept": "application/json" }, body: body })
          .then(function (r) { if (!appsScript && !r.ok) throw 0; form.reset(); say("ok", "Thank you. We received your details and will contact you soon."); })
          .catch(function () { say("bad", "We could not send this form. Please message us on WhatsApp at +92 300 0775000."); })
          .then(function () { submit.disabled = false; submit.textContent = submit.getAttribute("data-label"); });
      } else {
        var text = title + "\n" + data.map(function (d) { return d[0] + ": " + d[1]; }).join("\n");
        window.open("https://wa.me/" + CFG.WHATSAPP + "?text=" + encodeURIComponent(text), "_blank", "noopener");
        say("ok", "WhatsApp opened with your details. Press send there to complete your request.");
      }
    });
    $$("input[type=tel]", form).forEach(function (i) {
      i.addEventListener("input", function () {
        var v = i.value.replace(/[^\d+]/g, "");
        v = (v.charAt(0) === "+" ? "+" : "") + v.replace(/\+/g, "");
        if (v !== i.value) i.value = v;
      });
    });
    $$("input,select,textarea", form).forEach(function (i) {
      i.addEventListener("input", function () { i.closest(".field").classList.remove("invalid"); });
    });
  });
})();
