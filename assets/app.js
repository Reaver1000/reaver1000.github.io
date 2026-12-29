(function () {
  "use strict";

  var doc = document.documentElement;
  var body = document.body;
  var lang = doc.lang === "de" ? "de" : "en";
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var MAX_AGE_DAYS = parseInt(body.getAttribute("data-max-age-days") || "3", 10);
  var STR = {
    viewRole: body.getAttribute("data-view-role") || "View role",
    roleClosed: body.getAttribute("data-role-closed") || "Role closed? See today's live list",
    checked: body.getAttribute("data-checked") || "checked",
    listed: body.getAttribute("data-listed") || "listed",
    staleCta: body.getAttribute("data-stale-cta") || "Today's verified shortlist",
    staleHint: body.getAttribute("data-stale-hint") || "",
    staleLink: body.getAttribute("data-stale-link") || "Open the live shortlist"
  };
  var DEFAULT_SHORTLIST = body.getAttribute("data-shortlist-url") || "https://github.com/Reaver1000/remote-jobs-outside-the-us";
  var FEED_URL = doc.getAttribute("data-feed-url") || "";
  var MONTHS = {
    en: ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    de: ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
  };
  var REGION_DE = {
    "Germany": "Deutschland", "Europe": "Europa", "Remote, worldwide": "Remote, weltweit",
    "United Kingdom": "Vereinigtes Königreich", "Canada": "Kanada", "France": "Frankreich"
  };

  /* ---------- data ---------- */
  function validUrl(url) { return typeof url === "string" && /^https:\/\//i.test(url); }
  function normalize(obj) {
    if (!obj || typeof obj !== "object") return null;
    if (!/^\d{4}-\d{2}-\d{2}$/.test(obj.snapshot_date || "")) return null;
    var stats = {};
    if (obj.stats && typeof obj.stats === "object") {
      Object.keys(obj.stats).forEach(function (k) {
        if (typeof obj.stats[k] === "number" && isFinite(obj.stats[k])) stats[k] = obj.stats[k];
      });
    }
    var roles = [];
    if (Array.isArray(obj.roles)) {
      obj.roles.forEach(function (r) {
        if (!r || typeof r !== "object") return;
        if (typeof r.title !== "string" || typeof r.company !== "string") return;
        if (!validUrl(r.url)) return;
        roles.push({
          title: r.title.slice(0, 160),
          company: r.company.slice(0, 80),
          region: typeof r.region === "string" ? r.region.slice(0, 40) : "",
          url: r.url,
          posted: typeof r.posted === "string" ? r.posted : "",
          verified_at: typeof r.verified_at === "string" ? r.verified_at : null
        });
      });
    }
    var links = {};
    if (obj.links && typeof obj.links === "object") {
      if (validUrl(obj.links.shortlist)) links.shortlist = obj.links.shortlist;
      if (validUrl(obj.links.newsletter)) links.newsletter = obj.links.newsletter;
    }
    return {
      snapshot_date: obj.snapshot_date,
      generated_at: typeof obj.generated_at === "string" ? obj.generated_at : "",
      stats: stats,
      roles: roles.slice(0, 5),
      links: links
    };
  }
  var DATA = null;
  try {
    var raw = document.getElementById("live-data");
    if (raw) DATA = normalize(JSON.parse(raw.textContent));
  } catch (e) {}
  if (!DATA) DATA = { snapshot_date: "", generated_at: "", stats: {}, roles: [], links: {} };

  function shortlistUrl() { return (DATA.links && DATA.links.shortlist) || DEFAULT_SHORTLIST; }
  function newer(a, b) {
    if (!a) return false;
    if (!b) return true;
    if (a.snapshot_date !== b.snapshot_date) return a.snapshot_date > b.snapshot_date;
    return (a.generated_at || "") > (b.generated_at || "");
  }
  function isoDate(iso) {
    var p = String(iso || "").split("-");
    return new Date(+p[0], (+p[1] || 1) - 1, +p[2] || 1);
  }
  function fmtLong(iso) {
    var d = isoDate(iso);
    if (isNaN(d.getTime())) return iso;
    return lang === "de" ? (d.getDate() + ". " + MONTHS.de[d.getMonth()] + " " + d.getFullYear())
      : (d.getDate() + " " + MONTHS.en[d.getMonth()] + " " + d.getFullYear());
  }
  function fmtShort(iso) {
    var d = isoDate(iso);
    if (isNaN(d.getTime())) return "";
    return new Intl.DateTimeFormat(lang === "de" ? "de-DE" : "en-GB", { day: "numeric", month: "short" }).format(d);
  }
  function isFresh(iso) {
    if (!iso) return false;
    var now = new Date();
    var today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    var diff = Math.round((today - isoDate(iso)) / 86400000);
    return diff <= MAX_AGE_DAYS;
  }
  function regionLabel(region) {
    return lang === "de" ? (REGION_DE[region] || region) : region;
  }
  function formatStat(value, kind) {
    var opts = kind === "pct"
      ? { minimumFractionDigits: 1, maximumFractionDigits: 1 }
      : { maximumFractionDigits: 0 };
    var text = new Intl.NumberFormat(lang === "de" ? "de-DE" : "en-GB", opts).format(value);
    return kind === "pct" ? text + (lang === "de" ? " %" : "%") : text;
  }

  /* ---------- nav ---------- */
  var nav = document.getElementById("nav");
  function onScrollNav() { if (nav) nav.classList.toggle("scrolled", window.scrollY > 24); }
  window.addEventListener("scroll", onScrollNav, { passive: true });
  onScrollNav();

  /* ---------- reveal on scroll ---------- */
  var revealEls = Array.prototype.slice.call(document.querySelectorAll("[data-reveal]"));
  if (reduced || !("IntersectionObserver" in window)) {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  } else {
    var revealIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          revealIO.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -7% 0px" });
    revealEls.forEach(function (el) { revealIO.observe(el); });
  }

  /* ---------- spotlight cards ---------- */
  document.querySelectorAll("[data-spot]").forEach(function (card) {
    card.addEventListener("pointermove", function (event) {
      var rect = card.getBoundingClientRect();
      card.style.setProperty("--mx", (event.clientX - rect.left) + "px");
      card.style.setProperty("--my", (event.clientY - rect.top) + "px");
    });
  });

  /* ---------- hero stat count-up (first paint only) ---------- */
  function animateCount(el, delay) {
    var rawCount = parseFloat(el.getAttribute("data-count"));
    var kind = el.getAttribute("data-kind") || "int";
    if (!isFinite(rawCount)) return;
    if (reduced) { el.textContent = formatStat(rawCount, kind); return; }
    setTimeout(function () {
      var start = performance.now(), dur = 1350;
      var expected = String(rawCount);
      function tick(now) {
        // A fetched feed may have replaced data-count while the animation runs.
        if (el.getAttribute("data-count") !== expected) return;
        var p = Math.min(1, (now - start) / dur);
        var eased = 1 - Math.pow(1 - p, 3);
        el.textContent = formatStat(kind === "pct" ? rawCount * eased : Math.round(rawCount * eased), kind);
        if (p < 1) requestAnimationFrame(tick);
      }
      requestAnimationFrame(tick);
    }, delay || 220);
  }
  document.querySelectorAll(".stat-num").forEach(function (el, i) { animateCount(el, 180 + i * 70); });

  /* ---------- pipeline sticky panel ---------- */
  (function () {
    var steps = Array.prototype.slice.call(document.querySelectorAll(".pipe-step"));
    var panel = document.querySelector(".pipe-visual");
    if (!steps.length || !panel) return;
    var info = steps.map(function (step) {
      return {
        num: step.querySelector(".step-num").textContent,
        kicker: step.querySelector(".step-kicker").textContent,
        title: step.querySelector("h3").textContent,
        chips: step.querySelector(".chips").innerHTML
      };
    });
    var numEl = document.getElementById("pipe-num");
    var kickerEl = document.getElementById("pipe-kicker");
    var titleEl = document.getElementById("pipe-title");
    var chipsEl = document.getElementById("pipe-chips");
    var barEl = document.getElementById("pipe-bar");
    var active = -1, ticking = false;
    function update() {
      ticking = false;
      if (window.innerWidth <= 900) return;
      var center = window.innerHeight * 0.5;
      var best = 0, bestDist = Infinity;
      steps.forEach(function (step, i) {
        var rect = step.getBoundingClientRect();
        var dist = Math.abs(rect.top + rect.height / 2 - center);
        if (center >= rect.top && center <= rect.bottom) dist = 0;
        if (dist < bestDist) { bestDist = dist; best = i; }
      });
      if (best === active) return;
      active = best;
      steps.forEach(function (step, i) { step.classList.toggle("active", i === best); });
      var item = info[best];
      numEl.textContent = item.num;
      kickerEl.textContent = item.kicker;
      titleEl.textContent = item.title;
      chipsEl.innerHTML = item.chips;
      barEl.style.width = Math.round(((best + 1) / steps.length) * 100) + "%";
    }
    function requestUpdate() {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(update);
    }
    window.addEventListener("scroll", requestUpdate, { passive: true });
    window.addEventListener("resize", requestUpdate);
    update();
  })();

  /* ---------- hero data field ---------- */
  var fieldCtl = (function () {
    var canvas = document.getElementById("field");
    var hero = canvas && canvas.closest(".hero");
    if (!canvas || !hero) return null;
    var ctx = canvas.getContext("2d");
    if (!ctx) return null;

    var W = 0, H = 0, DPR = 1;
    var particles = [];
    var beacons = [];
    var cards = [];
    var lens = { x: -9999, y: -9999, on: false };
    var active = -1;
    var visible = true;
    var t0 = performance.now();
    var sweep = -0.1;
    var rafId = 0;
    var region = window.matchMedia("(pointer: coarse)");
    var host = document.getElementById("signal-cards");

    var STYLES = {
      blue: ["rgba(127,180,255,0.10)", "rgba(127,180,255,0.18)", "rgba(127,180,255,0.30)", "rgba(127,180,255,0.52)", "rgba(160,200,255,0.85)"],
      pale: ["rgba(238,233,220,0.07)", "rgba(238,233,220,0.13)", "rgba(238,233,220,0.22)", "rgba(238,233,220,0.40)", "rgba(255,250,238,0.72)"],
      orange: ["rgba(255,106,26,0.28)", "rgba(255,106,26,0.45)", "rgba(255,106,26,0.65)", "rgba(255,138,74,0.85)", "rgba(255,170,110,0.98)"]
    };

    function makeParticles(count) {
      var out = [];
      for (var i = 0; i < count; i++) {
        var r = Math.random();
        var kind = r < 0.74 ? "blue" : (r < 0.94 ? "pale" : "orange");
        out.push({
          x: Math.random(), y: Math.random(),
          depth: 0.25 + Math.random() * 0.75,
          speed: 0.006 + Math.random() * 0.016,
          phase: Math.random() * Math.PI * 2,
          wob: 0.0015 + Math.random() * 0.004,
          kind: kind, size: 0.8 + Math.random() * 1.5
        });
      }
      return out;
    }
    function targetCount() {
      var ideal = Math.round((W * H) / 112);
      if (W < 760) ideal = Math.round(ideal * 0.62);
      return Math.max(2600, Math.min(13500, ideal));
    }
    var anchors = [[0.70, 0.26], [0.86, 0.44], [0.645, 0.40], [0.90, 0.63], [0.70, 0.60]];

    function cardMarkup(role, i, total) {
      var card = document.createElement("div");
      card.className = "signal-card";
      var main = document.createElement("a");
      main.className = "sc-main";
      main.href = role.url;
      main.target = "_blank";
      main.rel = "noopener noreferrer";
      var top = document.createElement("span");
      top.className = "sc-top";
      var left = document.createElement("span");
      left.textContent = "Signal " + (i + 1) + " / " + total;
      var right = document.createElement("span");
      right.textContent = regionLabel(role.region);
      top.appendChild(left); top.appendChild(right);
      var strong = document.createElement("strong");
      strong.textContent = role.title;
      var meta = document.createElement("span");
      meta.className = "sc-meta";
      var stamp = role.verified_at ? role.verified_at.slice(0, 10) : (role.posted || DATA.snapshot_date);
      meta.textContent = role.company + " \u00b7 " + (role.verified_at ? STR.checked : STR.listed) + " " + fmtShort(stamp);
      var cta = document.createElement("span");
      cta.className = "sc-cta";
      cta.textContent = STR.viewRole + " \u2197";
      main.appendChild(top); main.appendChild(strong); main.appendChild(meta); main.appendChild(cta);
      var fb = document.createElement("a");
      fb.className = "sc-fallback";
      fb.href = shortlistUrl();
      fb.target = "_blank";
      fb.rel = "noopener noreferrer";
      fb.textContent = STR.roleClosed + " \u2197";
      card.appendChild(main); card.appendChild(fb);
      return card;
    }

    function buildBeacons(roles) {
      if (host) host.innerHTML = "";
      cards = []; beacons = []; active = -1;
      var list = roles || [];
      list.forEach(function (role, i) {
        var a = anchors[i % anchors.length];
        beacons.push({
          role: role, ax: a[0], ay: a[1], x: a[0] * W, y: a[1] * H,
          r: i === 0 ? 0.55 : 0.35 + (i % 3) * 0.16, ph: i * 1.7
        });
        var card = cardMarkup(role, i, list.length);
        if (host) host.appendChild(card);
        cards[i] = card;
      });
    }

    function showCard(index) {
      if (index === active) return;
      active = index;
      cards.forEach(function (card, i) { card.classList.toggle("on", i === index); });
      if (index < 0 || !cards[index]) return;
      var card = cards[index], beacon = beacons[index];
      var cw = card.offsetWidth || 290, ch = card.offsetHeight || 150;
      var left = beacon.x + 34;
      if (left + cw > W - 16) left = beacon.x - cw - 34;
      left = Math.max(16, Math.min(W - cw - 16, left));
      var top = Math.max(92, Math.min(H - ch - 150, beacon.y - ch / 2));
      card.style.left = Math.round(left) + "px";
      card.style.top = Math.round(top) + "px";
    }

    function resize() {
      var rect = hero.getBoundingClientRect();
      var newW = Math.max(320, Math.round(rect.width));
      var newH = Math.max(480, Math.round(rect.height));
      DPR = Math.min(window.devicePixelRatio || 1, 2);
      if (newW === W && newH === H && particles.length) { buildBeacons(currentRoles); return; }
      W = newW; H = newH;
      canvas.width = Math.round(W * DPR);
      canvas.height = Math.round(H * DPR);
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
      particles = makeParticles(targetCount());
      buildBeacons(currentRoles);
      if (reduced) draw(performance.now(), true);
    }

    function pointerPos(event) {
      var rect = canvas.getBoundingClientRect();
      return { x: event.clientX - rect.left, y: event.clientY - rect.top };
    }
    function onMove(event) {
      if (region.matches && event.pointerType === "touch") return;
      var p = pointerPos(event);
      lens.x = p.x; lens.y = p.y; lens.on = true;
      var nearest = -1, nd = 150;
      beacons.forEach(function (b, i) {
        var d = Math.hypot(b.x - p.x, b.y - p.y);
        if (d < nd) { nd = d; nearest = i; }
      });
      showCard(nearest);
      if (reduced) scheduleDraw();
    }
    function onLeave() {
      lens.on = false; lens.x = -9999; lens.y = -9999; showCard(-1);
      if (reduced) scheduleDraw();
    }
    function onTap(event) {
      var p = pointerPos(event);
      var nearest = -1, nd = 96;
      beacons.forEach(function (b, i) {
        var d = Math.hypot(b.x - p.x, b.y - p.y);
        if (d < nd) { nd = d; nearest = i; }
      });
      lens.x = p.x; lens.y = p.y; lens.on = true;
      showCard(nearest);
      if (reduced) scheduleDraw();
    }
    hero.addEventListener("pointermove", onMove, { passive: true });
    hero.addEventListener("pointerleave", onLeave, { passive: true });
    hero.addEventListener("pointerdown", onTap, { passive: true });

    var pendingDraw = false;
    function scheduleDraw() {
      if (pendingDraw) return;
      pendingDraw = true;
      requestAnimationFrame(function () { pendingDraw = false; draw(performance.now(), false); });
    }

    function draw(now, staticFrame) {
      if (!W || !H) return;
      var t = (now - t0) / 1000;
      ctx.clearRect(0, 0, W, H);
      ctx.globalCompositeOperation = "lighter";
      var R = W < 760 ? 110 : 165, R2 = R * R;
      var sweepPos = reduced ? -9 : ((t * 0.072) % 1.35) - 0.18;
      var sweepWidth = 0.04;
      var i, p, px, py, dx, dy, d2, boost, styleSet, bIndex, sz, alphaBucket;
      var count = particles.length;
      var mx = lens.x, my = lens.y, mOn = lens.on;

      for (i = 0; i < count; i++) {
        p = particles[i];
        if (!staticFrame) {
          p.x += p.speed * p.depth * 0.0032;
          if (p.x > 1.04) p.x = -0.04;
        }
        px = p.x * W;
        py = (p.y + Math.sin(t * 0.22 + p.phase) * p.wob * (staticFrame ? 0 : 1)) * H;
        boost = 0;
        var sd = Math.abs(p.x - sweepPos);
        if (sd < sweepWidth) boost += (1 - sd / sweepWidth) * 0.55;
        if (mOn) {
          dx = px - mx; dy = py - my; d2 = dx * dx + dy * dy;
          if (d2 < R2) {
            var f = 1 - Math.sqrt(d2) / R;
            boost += f * 0.95;
            px -= dx * f * 0.075;
            py -= dy * f * 0.075;
          }
        }
        for (bIndex = 0; bIndex < beacons.length; bIndex++) {
          var b = beacons[bIndex];
          var bd = Math.hypot(px - b.x, py - b.y);
          if (bd < 46) boost += (1 - bd / 46) * 0.5;
        }
        alphaBucket = Math.round((p.depth * (0.55 + boost * 1.5)) * 4);
        if (alphaBucket > 4) alphaBucket = 4;
        if (alphaBucket < 0) alphaBucket = 0;
        styleSet = STYLES[p.kind];
        ctx.fillStyle = styleSet[alphaBucket];
        sz = p.size * (0.55 + p.depth * 0.6 + boost * 0.9);
        ctx.fillRect(px - sz / 2, py - sz / 2, sz, sz);
      }

      if (!staticFrame && sweepPos > -0.05 && sweepPos < 1.1) {
        var gx = sweepPos * W;
        var grad = ctx.createLinearGradient(gx - 90, 0, gx + 90, 0);
        grad.addColorStop(0, "rgba(127,180,255,0)");
        grad.addColorStop(0.5, "rgba(127,180,255,0.055)");
        grad.addColorStop(1, "rgba(127,180,255,0)");
        ctx.fillStyle = grad;
        ctx.fillRect(gx - 90, 0, 180, H);
      }

      ctx.globalCompositeOperation = "source-over";
      beacons.forEach(function (b, idx) {
        var wob = staticFrame ? 0 : 1;
        b.x = (b.ax + Math.sin(t * 0.18 * b.r + b.ph) * 0.018 * wob) * W;
        b.y = (b.ay + Math.cos(t * 0.15 * b.r + b.ph) * 0.022 * wob) * H;
        var isActive = idx === active;
        var pulse = staticFrame ? 0.5 : (0.5 + 0.5 * Math.sin(t * 2.1 + idx));
        var rad = isActive ? 6.5 : 4.2 + pulse * 1.2;
        var halo = ctx.createRadialGradient(b.x, b.y, 0, b.x, b.y, isActive ? 40 : 26);
        halo.addColorStop(0, isActive ? "rgba(255,106,26,0.65)" : "rgba(255,106,26,0.38)");
        halo.addColorStop(0.45, "rgba(255,106,26,0.14)");
        halo.addColorStop(1, "rgba(255,106,26,0)");
        ctx.fillStyle = halo;
        ctx.beginPath(); ctx.arc(b.x, b.y, isActive ? 40 : 26, 0, Math.PI * 2); ctx.fill();
        ctx.strokeStyle = isActive ? "rgba(255,160,95,0.9)" : "rgba(255,106,26,0.55)";
        ctx.lineWidth = 1;
        ctx.beginPath(); ctx.arc(b.x, b.y, isActive ? 15 : 9 + pulse * 2, 0, Math.PI * 2); ctx.stroke();
        ctx.fillStyle = isActive ? "#ffd0ad" : "#ff8b4a";
        ctx.beginPath(); ctx.arc(b.x, b.y, rad * 0.55, 0, Math.PI * 2); ctx.fill();
      });

      if (mOn) {
        ctx.strokeStyle = "rgba(255,106,26,0.45)";
        ctx.lineWidth = 1;
        ctx.beginPath(); ctx.arc(mx, my, R, 0, Math.PI * 2); ctx.stroke();
        ctx.strokeStyle = "rgba(238,233,220,0.22)";
        ctx.beginPath(); ctx.arc(mx, my, 3, 0, Math.PI * 2); ctx.stroke();
      }
      ctx.globalCompositeOperation = "source-over";
    }

    function loop(now) {
      if (visible && !document.hidden) draw(now, false);
      rafId = requestAnimationFrame(loop);
    }

    var currentRoles = [];
    W = 0; H = 0; resize();
    var resizeTimer = 0;
    window.addEventListener("resize", function () {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () {
        var oldW = W, oldH = H;
        W = 0; H = 0;
        resize();
        if (oldW && oldH && reduced) draw(performance.now(), true);
      }, 140);
    });
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) {
        visible = entries[0].isIntersecting;
      }, { threshold: 0.02 }).observe(hero);
    }
    if (reduced) draw(performance.now(), true);
    else rafId = requestAnimationFrame(loop);
    window.addEventListener("pagehide", function () { cancelAnimationFrame(rafId); });

    return {
      setRoles: function (roles) {
        currentRoles = roles || [];
        buildBeacons(currentRoles);
        if (reduced) draw(performance.now(), true);
      }
    };
  })();

  /* ---------- live feed: roles, hero stats and dates ---------- */
  function updateHeroStats(stats) {
    document.querySelectorAll(".stat[data-stat-key]").forEach(function (stat) {
      var key = stat.getAttribute("data-stat-key");
      var value = stats[key];
      if (typeof value !== "number" || !isFinite(value)) return;
      var num = stat.querySelector(".stat-num");
      var kind = Number.isInteger(value) ? "int" : "pct";
      num.setAttribute("data-count", String(value));
      num.setAttribute("data-kind", kind);
      num.textContent = formatStat(value, kind);
    });
  }
  function updateDateLabels(oldIso, newIso) {
    if (!oldIso || !newIso || oldIso === newIso) return;
    var from = fmtLong(oldIso), to = fmtLong(newIso);
    document.querySelectorAll("[data-snapshot-label]").forEach(function (el) {
      if (el.textContent.indexOf(from) >= 0) el.textContent = el.textContent.split(from).join(to);
    });
  }
  function buildRoleList(ul, roles, fresh) {
    if (!ul) return;
    ul.innerHTML = "";
    if (!fresh || !roles.length) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = shortlistUrl();
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.textContent = STR.staleCta + " \u2197";
      li.appendChild(a);
      ul.appendChild(li);
      return;
    }
    roles.forEach(function (role) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = role.url;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      var strong = document.createElement("strong");
      strong.textContent = role.title;
      var span = document.createElement("span");
      span.textContent = role.company + " \u00b7 " + regionLabel(role.region);
      a.appendChild(strong); a.appendChild(span); li.appendChild(a);
      ul.appendChild(li);
    });
  }
  function refreshFreshUI() {
    var fresh = isFresh(DATA.snapshot_date) && DATA.roles.length > 0;
    body.classList.toggle("roles-stale", !fresh);
    var hint = document.getElementById("hero-hint");
    var hintText = document.getElementById("hero-hint-text");
    var staleLink = document.getElementById("hero-stale-link");
    if (hint && hintText) {
      hintText.textContent = fresh ? (hint.getAttribute("data-fresh-hint") || hintText.textContent) : STR.staleHint;
      hint.classList.toggle("stale", !fresh);
    }
    if (staleLink) {
      staleLink.href = shortlistUrl();
      staleLink.innerHTML = "";
      staleLink.appendChild(document.createTextNode(STR.staleLink + " "));
      var arrow = document.createElement("span");
      arrow.setAttribute("aria-hidden", "true");
      arrow.textContent = "\u2197";
      staleLink.appendChild(arrow);
    }
    buildRoleList(document.querySelector(".mobile-roles"), DATA.roles, fresh);
    buildRoleList(document.querySelector(".sr-roles"), DATA.roles, fresh);
    if (fieldCtl) fieldCtl.setRoles(fresh ? DATA.roles : []);
  }
  function applyData(next) {
    var oldIso = DATA.snapshot_date;
    DATA = next;
    updateHeroStats(next.stats);
    updateDateLabels(oldIso, next.snapshot_date);
    refreshFreshUI();
  }

  function fetchJson(url, timeoutMs) {
    return new Promise(function (resolve) {
      var done = false;
      var timer = setTimeout(function () { if (!done) { done = true; resolve(null); } }, timeoutMs);
      fetch(url, { cache: "no-store" })
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (j) { if (!done) { done = true; clearTimeout(timer); resolve(j); } })
        .catch(function () { if (!done) { done = true; clearTimeout(timer); resolve(null); } });
    });
  }

  refreshFreshUI();

  var jobs = [fetchJson("/data/live.json?t=" + Date.now(), 3000)];
  if (FEED_URL) {
    jobs.push(fetchJson(FEED_URL + (FEED_URL.indexOf("?") >= 0 ? "&" : "?") + "t=" + Date.now(), 5000));
  }
  Promise.all(jobs).then(function (results) {
    var best = DATA;
    results.forEach(function (raw) {
      var cand = normalize(raw);
      if (cand && newer(cand, best)) best = cand;
    });
    if (best !== DATA) {
      if (typeof best.generated_at !== "string") best.generated_at = "";
      applyData(best);
    }
  });
})();
