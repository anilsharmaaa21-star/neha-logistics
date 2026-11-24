/* Neha Logistics – interactions & motion (v4) */
(function () {
  'use strict';

  var WHATSAPP_NUMBER = '919203209423';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasIO = 'IntersectionObserver' in window;

  /* ---------- Split headings into words ---------- */
  function splitWords(el) {
    var idx = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (child) {
        if (child.nodeType === 3) {
          var parts = child.textContent.split(/(\s+)/);
          var frag = document.createDocumentFragment();
          parts.forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
            var w = document.createElement('span');
            w.className = 'w';
            var inner = document.createElement('span');
            inner.textContent = part;
            inner.style.setProperty('--i', idx++);
            w.appendChild(inner);
            frag.appendChild(w);
          });
          node.replaceChild(frag, child);
        } else if (child.nodeType === 1 && child.tagName !== 'BR') {
          walk(child);
        }
      });
    })(el);
  }
  var footerWord = document.querySelector('.ftr-logo span');
  if (footerWord) footerWord.classList.add('split');
  var splits = document.querySelectorAll('.split');
  splits.forEach(splitWords);

  // Hero headline rises word by word as the photo settles
  var heroTitle = document.querySelector('.hero-title');
  if (heroTitle) {
    heroTitle.style.setProperty('--sd', reduce ? '0ms' : '200ms');
    setTimeout(function () { heroTitle.classList.add('is-in'); }, 40);
  }

  /* ---------- Stagger groups ---------- */
  ['.stats', '.svc-grid', '.band-links', '.checks', '.faq-list', '.price-table tbody', '.about-points', '.why-list',
   '.quote-contacts', '.info-grid', '.value-grid', '.svc-mini-grid', '.step-grid', '.where-grid', '.hours', '.sitemap-grid'].forEach(function (sel) {
    document.querySelectorAll(sel).forEach(function (group) {
      Array.prototype.slice.call(group.children).forEach(function (child, i) {
        child.style.setProperty('--d', Math.min(i * 70, 560) + 'ms');
      });
    });
  });
  // Route rows reveal in pairs (two columns), table rows one by one
  document.querySelectorAll('.route-grid > li').forEach(function (el, i) {
    el.classList.add('rv');
    el.style.setProperty('--d', (i % 2) * 90 + 'ms');
  });
  document.querySelectorAll('.price-table tbody tr').forEach(function (el) { el.classList.add('rv'); });

  /* ---------- Reveal on scroll ---------- */
  var revealTargets = document.querySelectorAll('.rv, .split:not(.hero-title), .side-label');
  if (hasIO && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.15, rootMargin: '0px 0px -50px 0px' });
    revealTargets.forEach(function (el) { io.observe(el); });
  } else {
    revealTargets.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* ---------- Section-level triggers (globe, crane, counters) ---------- */
  function onceVisible(el, cb, threshold) {
    if (!el) return;
    if (!hasIO || reduce) { cb(el); return; }
    var o = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { cb(en.target); o.unobserve(en.target); } });
    }, { threshold: threshold || 0.25 });
    o.observe(el);
  }
  document.querySelectorAll('[data-count]').forEach(function (el) {
    onceVisible(el, function () {
      var target = parseInt(el.getAttribute('data-count'), 10);
      if (reduce) { el.textContent = target; return; }
      var start = null;
      (function step(ts) {
        if (!start) start = ts;
        var p = Math.min((ts - start) / 1400, 1);
        el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));
        if (p < 1) requestAnimationFrame(step);
      })(performance.now());
    }, 0.6);
  });

  /* ---------- Ticker: duplicate rows for a seamless loop ---------- */
  document.querySelectorAll('.ticker-track').forEach(function (track) {
    Array.prototype.slice.call(track.children).forEach(function (item) {
      var clone = item.cloneNode(true);
      clone.setAttribute('aria-hidden', 'true');
      track.appendChild(clone);
    });
  });

  /* ---------- Statement: light words as you scroll ---------- */
  var statement = document.getElementById('statement');
  var litUnits = [];
  if (statement) {
    Array.prototype.slice.call(statement.childNodes).forEach(function (node) {
      if (node.nodeType === 3) {
        var frag = document.createDocumentFragment();
        node.textContent.split(/(\s+)/).forEach(function (part) {
          if (!part) return;
          if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
          var s = document.createElement('span');
          s.className = 'wd';
          s.textContent = part;
          frag.appendChild(s);
        });
        statement.replaceChild(frag, node);
      }
    });
    litUnits = Array.prototype.slice.call(statement.querySelectorAll('.wd, .pill'));
    if (reduce) litUnits.forEach(function (u) { u.classList.add('lit'); });
  }

  /* ---------- Scroll-driven bits (header, progress, statement, parallax) ---------- */
  var header = document.getElementById('siteHeader');
  var hero = document.querySelector('.hero');
  var heroImg = document.querySelector('.hero-bg img');
  var heroInner = document.querySelector('.hero-copy');
  var parallaxEls = Array.prototype.slice.call(document.querySelectorAll('[data-parallax]'));
  var wideMq = window.matchMedia('(min-width: 1081px)');
  var ticking = false;
  function onScroll() {
    ticking = false;
    var y = window.scrollY;
    var vh = window.innerHeight;
    var docH = document.documentElement.scrollHeight - vh;
    document.documentElement.style.setProperty('--p', docH > 0 ? (y / docH).toFixed(4) : 0);
    header.classList.toggle('is-scrolled', y > 10);

    // Hero: the photo drifts slower than the page, the copy lifts away and fades
    if (!reduce && hero && y < hero.offsetHeight) {
      var p = y / hero.offsetHeight;
      if (heroImg) heroImg.style.translate = '0 ' + (y * 0.22).toFixed(1) + 'px';
      if (heroInner && wideMq.matches) {
        heroInner.style.translate = '0 ' + (p * -50).toFixed(1) + 'px';
        heroInner.style.opacity = String(Math.max(0, 1 - p * 1.5));
      } else if (heroInner) {
        heroInner.style.translate = ''; heroInner.style.opacity = '';
      }
    }

    // Background photos that drift inside their section
    if (!reduce) {
      parallaxEls.forEach(function (el) {
        var pr = el.parentElement.getBoundingClientRect();
        if (pr.bottom < 0 || pr.top > vh) return;
        var t = (pr.top + pr.height / 2 - vh / 2) / vh; // -1 … 1 around the viewport centre
        el.style.translate = '0 ' + (Math.max(-1, Math.min(1, t)) * -60).toFixed(1) + 'px';
      });
    }

    if (statement && !reduce) {
      var r = statement.getBoundingClientRect();
      var prog = (vh * 0.85 - r.top) / (r.height + vh * 0.35);
      prog = Math.max(0, Math.min(1, prog));
      var n = Math.round(prog * litUnits.length);
      litUnits.forEach(function (u, i) { u.classList.toggle('lit', i < n); });
    }
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
  }, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();

  /* ---------- Menu ---------- */
  var menuBtn = document.getElementById('menuBtn');
  var menu = document.getElementById('menuPanel');
  function setMenu(open) {
    header.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.style.overflow = open ? 'hidden' : '';
  }
  if (menuBtn && menu) {
    menuBtn.addEventListener('click', function () { setMenu(!header.classList.contains('menu-open')); });
    menu.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  }

  /* ---------- Areas: photo panels that open on hover, focus or tap ---------- */
  var panels = Array.prototype.slice.call(document.querySelectorAll('.area-panel'));
  var panelMq = window.matchMedia('(min-width: 901px)');
  panels.forEach(function (panel) {
    ['mouseenter', 'focus', 'click'].forEach(function (ev) {
      panel.addEventListener(ev, function () {
        if (!panelMq.matches) return; // stacked and fully open on small screens
        panels.forEach(function (other) { other.classList.toggle('is-active', other === panel); });
      });
    });
  });

  /* ---------- Testimonial slider ---------- */
  var slides = Array.prototype.slice.call(document.querySelectorAll('.testi-slide'));
  var dotsWrap = document.getElementById('tDots');
  var countEl = document.getElementById('tCount');
  var current = 0;
  var timer = null;
  function two(n) { return (n < 10 ? '0' : '') + n; }
  function show(i) {
    current = (i + slides.length) % slides.length;
    slides.forEach(function (s, k) { s.classList.toggle('is-active', k === current); s.setAttribute('aria-hidden', String(k !== current)); });
    if (dotsWrap) Array.prototype.slice.call(dotsWrap.children).forEach(function (d, k) { d.classList.toggle('is-active', k === current); });
    if (countEl) countEl.textContent = two(current + 1) + ' / ' + two(slides.length);
  }
  function autoplay() {
    clearInterval(timer);
    if (!reduce) timer = setInterval(function () { show(current + 1); }, 5000);
  }
  if (slides.length && dotsWrap) {
    slides.forEach(function (_, k) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', 'Show review ' + (k + 1));
      b.addEventListener('click', function () { show(k); autoplay(); });
      dotsWrap.appendChild(b);
    });
    document.getElementById('tPrev').addEventListener('click', function () { show(current - 1); autoplay(); });
    document.getElementById('tNext').addEventListener('click', function () { show(current + 1); autoplay(); });
    var stage = document.getElementById('testiStage');
    stage.addEventListener('mouseenter', function () { clearInterval(timer); });
    stage.addEventListener('mouseleave', autoplay);
    // swipe on touch screens
    var touchX = null;
    stage.addEventListener('touchstart', function (e) { touchX = e.touches[0].clientX; }, { passive: true });
    stage.addEventListener('touchend', function (e) {
      if (touchX === null) return;
      var dx = e.changedTouches[0].clientX - touchX;
      touchX = null;
      if (Math.abs(dx) > 40) { show(current + (dx < 0 ? 1 : -1)); autoplay(); }
    }, { passive: true });
    show(0);
    autoplay();
  }

  /* ---------- Guide read more ---------- */
  var guideBody = document.getElementById('guideBody');
  var guideToggle = document.getElementById('guideToggle');
  if (guideBody && guideToggle) {
    guideToggle.addEventListener('click', function () {
      var open = guideBody.classList.toggle('is-open');
      guideToggle.setAttribute('aria-expanded', String(open));
      guideToggle.firstChild.nodeValue = open ? 'Show less ' : 'Read full guide ';
      if (!open) guideBody.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  }

  /* ---------- Forms → Web3Forms (email) ---------- */
  // Every form on the site posts to Web3Forms, which emails the lead to the
  // inbox tied to this access key (nehalogisticpackersandmovers@gmail.com).
  // If the request fails, the visitor gets a WhatsApp link with the same text.
  var WEB3FORMS_KEY = '0b603efe-6f03-4c3b-bc6a-bc74db6892d6';
  var WEB3FORMS_URL = 'https://api.web3forms.com/submit';
  function waLink(text) {
    return 'https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(text);
  }
  function safe(v) {
    return String(v).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
  }
  // state: 'error', 'ok' or nothing (neutral, e.g. "Sending…")
  function setMsg(el, html, state) {
    if (!el) return;
    el.innerHTML = html;
    el.classList.toggle('is-error', state === 'error');
    el.classList.toggle('is-ok', state === 'ok');
  }
  function honeypot(form) {
    var b = form.querySelector('input[name="botcheck"]');
    return !!(b && b.checked);
  }
  function sendLead(fields, opts) {
    // FormData keeps this a "simple" CORS request (no preflight), which Web3Forms accepts.
    var body = new FormData();
    body.append('access_key', WEB3FORMS_KEY);
    body.append('subject', opts.subject);
    body.append('from_name', 'Neha Logistics Website');
    body.append('Form', opts.formName);
    body.append('Page', document.title + ' – ' + location.href.split('#')[0]);
    Object.keys(fields).forEach(function (k) { body.append(k, fields[k]); });
    if (opts.botcheck) body.append('botcheck', 'true');
    if (opts.button) { opts.button.disabled = true; opts.button.setAttribute('aria-busy', 'true'); }
    setMsg(opts.msgEl, 'Sending your request…');
    return fetch(WEB3FORMS_URL, {
      method: 'POST',
      headers: { Accept: 'application/json' },
      body: body
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) {
        if (!r.ok || !j.success) throw new Error(j.message || ('HTTP ' + r.status));
        return j;
      });
    }).then(function () {
      setMsg(opts.msgEl, opts.okHtml, 'ok');
      if (opts.onOk) opts.onOk();
    }, function () {
      setMsg(opts.msgEl, 'Sorry, the form could not be sent. Please <a href="' + waLink(opts.waText) +
        '" target="_blank" rel="noopener">send it on WhatsApp</a> or call <a href="tel:+919203209423">92032 09423</a>.', 'error');
    }).then(function () {
      if (opts.button) { opts.button.disabled = false; opts.button.removeAttribute('aria-busy'); }
    });
  }
  function formatDate(v) {
    if (!v) return 'Flexible';
    var p = v.split('-');
    return p.length === 3 ? p[2] + '-' + p[1] + '-' + p[0] : v;
  }
  // Every quote form (home, contact, service and city pages) shares one handler.
  // Fields used: name, phone, from, to (required) and size, date, msg (optional).
  function bindQuoteForm(form) {
    var f = form.elements;
    var msgEl = form.querySelector('.form-msg');
    var btn = form.querySelector('button[type="submit"]');
    if (f.date) {
      var t = new Date();
      f.date.min = t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0');
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (btn && btn.disabled) return;
      var name = f.name.value.trim();
      var phone = f.phone.value.replace(/\D/g, '');
      var from = f.from.value.trim();
      var to = f.to.value.trim();
      var errors = [];
      [f.name, f.phone, f.from, f.to].forEach(function (el) { el.classList.remove('is-invalid'); });
      if (!name) { errors.push('your name'); f.name.classList.add('is-invalid'); }
      if (!/^[6-9]\d{9}$/.test(phone)) { errors.push('a valid 10-digit mobile number'); f.phone.classList.add('is-invalid'); }
      if (!from) { errors.push('pickup location'); f.from.classList.add('is-invalid'); }
      if (!to) { errors.push('delivery location'); f.to.classList.add('is-invalid'); }
      if (errors.length) {
        setMsg(msgEl, 'Please add ' + errors.join(', ') + '.', 'error');
        return;
      }
      var size = f.size ? f.size.value : '';
      var date = formatDate(f.date ? f.date.value : '');
      var notes = f.msg ? f.msg.value.trim() : '';
      var waText = 'Hi Neha Logistics, I need a moving quote.\nName: ' + name + '\nMobile: ' + phone +
        '\nFrom: ' + from + '\nTo: ' + to + '\nMoving: ' + size + '\nDate: ' + date + (notes ? '\nNotes: ' + notes : '');
      sendLead({
        'Name': name,
        'Mobile': '+91 ' + phone,
        'Moving from': from,
        'Moving to': to,
        'What is moving': size || '-',
        'Pickup date': date,
        'Notes': notes || '-'
      }, {
        formName: form.getAttribute('data-form-name') || 'Quote form',
        subject: 'New moving quote request: ' + name + ' (' + from + ' to ' + to + ')',
        botcheck: honeypot(form),
        msgEl: msgEl,
        button: btn,
        waText: waText,
        okHtml: 'Thank you, ' + safe(name) + '. Your request has reached us and we will call you on ' + phone +
          ' shortly. Need it faster? <a href="' + waLink(waText) + '" target="_blank" rel="noopener">Send it on WhatsApp</a>.',
        onOk: function () {
          form.reset();
          if (f.size && size) f.size.value = size;
        }
      });
    });
    f.phone.addEventListener('input', function () { this.value = this.value.replace(/\D/g, '').slice(0, 10); });
  }
  document.querySelectorAll('form[data-quote-form]').forEach(bindQuoteForm);

  var footerForm = document.getElementById('footerForm');
  if (footerForm) {
    var fPhone = document.getElementById('fPhone');
    var fMsg = document.getElementById('footerMsg');
    var fBtn = footerForm.querySelector('button[type="submit"]');
    fPhone.addEventListener('input', function () { this.value = this.value.replace(/\D/g, '').slice(0, 10); });
    footerForm.addEventListener('submit', function (e) {
      e.preventDefault();
      if (fBtn && fBtn.disabled) return;
      var v = fPhone.value.replace(/\D/g, '');
      if (!/^[6-9]\d{9}$/.test(v)) {
        fPhone.focus(); fPhone.style.borderColor = '#E8323C';
        setMsg(fMsg, 'Please enter a valid 10-digit mobile number.', 'error');
        return;
      }
      fPhone.style.borderColor = '';
      sendLead({ 'Mobile': '+91 ' + v, 'Request': 'Please call me back about a move.' }, {
        formName: 'Footer call-back box',
        subject: 'Call-back request: +91 ' + v,
        botcheck: honeypot(footerForm),
        msgEl: fMsg,
        button: fBtn,
        waText: 'Hi Neha Logistics, please call me back about a move. My number: ' + v,
        okHtml: 'Thanks! We will call you on ' + v + ' shortly.',
        onOk: function () { footerForm.reset(); }
      });
    });
  }

  /* ---------- Footer year ---------- */
  var yEl = document.getElementById('year');
  if (yEl) yEl.textContent = new Date().getFullYear();
})();
