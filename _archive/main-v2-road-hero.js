/* Neha Logistics – home page interactions */
(function () {
  'use strict';

  var WHATSAPP_NUMBER = '919203209423';

  /* ---------- Header: scrolled state + mobile menu ---------- */
  var header = document.getElementById('siteHeader');
  var toggle = document.getElementById('navToggle');
  var nav = document.getElementById('mainNav');

  function onScroll() {
    header.classList.toggle('is-scrolled', window.scrollY > 40);
  }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  function setNav(open) {
    header.classList.toggle('nav-open', open);
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.style.overflow = open ? 'hidden' : '';
  }
  toggle.addEventListener('click', function () {
    setNav(!header.classList.contains('nav-open'));
  });
  nav.querySelectorAll('a').forEach(function (a) {
    a.addEventListener('click', function () { setNav(false); });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') setNav(false);
  });
  window.addEventListener('resize', function () {
    if (window.innerWidth > 1080) setNav(false);
  });

  /* ---------- Active nav link on scroll ---------- */
  var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav-list > li > a'));
  var linkFor = {};
  navLinks.forEach(function (a) {
    var id = (a.getAttribute('href') || '').replace('#', '');
    if (id) linkFor[id] = a;
  });

  if ('IntersectionObserver' in window) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && linkFor[en.target.id]) {
          navLinks.forEach(function (l) { l.classList.remove('is-active'); });
          linkFor[en.target.id].classList.add('is-active');
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(linkFor).forEach(function (id) {
      var s = document.getElementById(id);
      if (s) spy.observe(s);
    });
  }

  /* ---------- Reveal on scroll ---------- */
  var revealEls = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('is-visible');
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('is-visible'); });
  }

  /* ---------- Stat counters ---------- */
  var counters = document.querySelectorAll('[data-count]');
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function runCounter(el) {
    var target = parseInt(el.getAttribute('data-count'), 10);
    if (reduceMotion || !target) { el.textContent = target; return; }
    var start = null;
    var dur = 1200;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { runCounter(en.target); cio.unobserve(en.target); }
      });
    }, { threshold: 0.6 });
    counters.forEach(function (c) { cio.observe(c); });
  }

  /* ---------- Testimonials slider ---------- */
  var track = document.getElementById('tTrack');
  var prev = document.getElementById('tPrev');
  var next = document.getElementById('tNext');
  function slide(dir) {
    var card = track.querySelector('.t-card');
    if (!card) return;
    var gap = parseFloat(getComputedStyle(track).columnGap) || 22;
    track.scrollBy({ left: dir * (card.offsetWidth + gap), behavior: 'smooth' });
  }
  if (track && prev && next) {
    prev.addEventListener('click', function () { slide(-1); });
    next.addEventListener('click', function () {
      var atEnd = track.scrollLeft + track.clientWidth >= track.scrollWidth - 4;
      if (atEnd) track.scrollTo({ left: 0, behavior: 'smooth' });
      else slide(1);
    });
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

  /* ---------- Quote form → WhatsApp ---------- */
  var form = document.getElementById('quoteForm');
  var msgEl = document.getElementById('formMsg');
  var dateInput = document.getElementById('qDate');
  if (dateInput) {
    var t = new Date();
    dateInput.min = t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0');
  }

  function formatDate(v) {
    if (!v) return 'Flexible';
    var p = v.split('-');
    return p.length === 3 ? p[2] + '-' + p[1] + '-' + p[0] : v;
  }

  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = form.elements;
      var name = f.name.value.trim();
      var phone = f.phone.value.replace(/\D/g, '');
      var from = f.from.value.trim();
      var to = f.to.value.trim();
      var errors = [];

      [f.name, f.phone, f.from, f.to].forEach(function (el) { el.classList.remove('is-invalid'); });
      if (!name) { errors.push('your name'); f.name.classList.add('is-invalid'); }
      if (!/^[6-9]\d{9}$/.test(phone)) { errors.push('a valid 10-digit mobile number'); f.phone.classList.add('is-invalid'); }
      if (!from) { errors.push('moving from'); f.from.classList.add('is-invalid'); }
      if (!to) { errors.push('moving to'); f.to.classList.add('is-invalid'); }

      if (errors.length) {
        msgEl.textContent = 'Please add ' + errors.join(', ') + '.';
        msgEl.classList.add('is-error');
        return;
      }

      var text = 'Hi Neha Logistics, I need a shifting quote.\n' +
        'Name: ' + name + '\n' +
        'Mobile: ' + phone + '\n' +
        'From: ' + from + '\n' +
        'To: ' + to + '\n' +
        'Moving: ' + f.size.value + '\n' +
        'Date: ' + formatDate(f.date.value) +
        (f.msg.value.trim() ? '\nNotes: ' + f.msg.value.trim() : '');

      msgEl.classList.remove('is-error');
      msgEl.textContent = 'Opening WhatsApp… If it does not open, call us on 92032 09423.';
      window.open('https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
    });

    form.phone.addEventListener('input', function () {
      this.value = this.value.replace(/\D/g, '').slice(0, 10);
    });
  }

  /* ---------- Footer year ---------- */
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
