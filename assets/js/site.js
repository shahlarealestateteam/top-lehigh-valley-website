(function () {
  document.documentElement.classList.remove('no-js');

  // Header: solid after scrolling past the top
  var header = document.querySelector('.site-header');
  function onScroll() {
    if (!header) return;
    header.classList.toggle('solid', window.scrollY > 40);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Mobile menu
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.textContent = open ? 'Close' : 'Menu';
    });
  }

  // Fade-in on scroll
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Animated stat counters
  function animate(el) {
    var target = parseFloat(el.getAttribute('data-count'));
    var prefix = el.getAttribute('data-prefix') || '';
    var suffix = el.getAttribute('data-suffix') || '';
    var decimals = parseInt(el.getAttribute('data-decimals') || '0', 10);
    if (isNaN(target)) return;
    if (reduce) { el.textContent = prefix + target.toFixed(decimals) + suffix; return; }
    var start = null, dur = 1600;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      var v = target * eased;
      el.textContent = prefix + v.toLocaleString('en-US', { minimumFractionDigits: decimals, maximumFractionDigits: decimals }) + suffix;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var counters = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { animate(e.target); co.unobserve(e.target); }
      });
    }, { threshold: 0.4 });
    counters.forEach(function (el) { co.observe(el); });
  } else {
    counters.forEach(animate);
  }

  // Lead forms: submit with fetch, fall back to normal post
  document.querySelectorAll('form[data-lead-form]').forEach(function (form) {
    form.addEventListener('submit', function (ev) {
      if (!window.fetch || !window.FormData) return;
      ev.preventDefault();
      var status = form.querySelector('.form-status');
      var btn = form.querySelector('button[type="submit"]');
      if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = 'Sending…'; }
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' } })
        .then(function (r) { return r.json().catch(function () { return { ok: r.ok }; }); })
        .then(function (data) {
          if (data && data.ok) {
            var formInput = form.querySelector('[name="form_type"]');
            var formName = (formInput && formInput.value) || 'contact';
            window.location.href = '/thank-you.html?form=' + encodeURIComponent(formName) + '&page=' + encodeURIComponent(location.pathname || '/');
          } else {
            throw new Error((data && data.error) || 'error');
          }
        })
        .catch(function (err) {
          if (status) status.textContent = (err && err.message && err.message !== 'error')
            ? err.message
            : 'Sorry, that did not go through. Please call 484-547-8259 (cell) or 888-397-7352 (office).';
          if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label; }
        });
    });
  });

  // Year
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();

/* Hamburger drawer */
(function () {
  var drawer = document.getElementById('site-drawer');
  var burger = document.querySelector('.burger');
  if (!drawer || !burger) return;
  var lastFocus = null;
  function open() {
    lastFocus = document.activeElement;
    drawer.classList.add('open'); drawer.setAttribute('aria-hidden', 'false');
    burger.setAttribute('aria-expanded', 'true'); document.body.classList.add('no-scroll');
    var c = drawer.querySelector('.dr-close'); if (c) c.focus();
  }
  function close() {
    drawer.classList.remove('open'); drawer.setAttribute('aria-hidden', 'true');
    burger.setAttribute('aria-expanded', 'false'); document.body.classList.remove('no-scroll');
    if (lastFocus) lastFocus.focus();
  }
  burger.addEventListener('click', open);
  drawer.querySelectorAll('[data-close]').forEach(function (el) { el.addEventListener('click', close); });
  drawer.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', close); });
  document.addEventListener('keydown', function (ev) {
    if (!drawer.classList.contains('open')) return;
    if (ev.key === 'Escape') close();
    if (ev.key === 'Tab') {
      var f = drawer.querySelectorAll('a, button'); var first = f[0], last = f[f.length - 1];
      if (ev.shiftKey && document.activeElement === first) { ev.preventDefault(); last.focus(); }
      else if (!ev.shiftKey && document.activeElement === last) { ev.preventDefault(); first.focus(); }
    }
  });
})();

/* Scroll progress + gentle parallax */
(function () {
  var bar = document.querySelector('.progress span');
  var heroImg = document.querySelector('.hero-photo img');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var ticking = false;
  function update() {
    var h = document.documentElement.scrollHeight - window.innerHeight;
    if (bar) bar.style.transform = 'scaleX(' + (h > 0 ? window.scrollY / h : 0) + ')';
    if (heroImg && !reduce && window.innerWidth > 1020) {
      heroImg.style.transform = 'translateY(' + Math.min(window.scrollY * 0.08, 60) + 'px) scale(1.04)';
    }
    ticking = false;
  }
  window.addEventListener('scroll', function () { if (!ticking) { requestAnimationFrame(update); ticking = true; } }, { passive: true });
  update();
  document.documentElement.classList.add('loaded');
})();

/* GA4 events. No names, emails, or phone numbers in the parameters. */
(function () {
  function track(name, params) {
    if (typeof gtag !== 'function') return;
    gtag('event', name, params || {});
  }

  document.addEventListener('click', function (ev) {
    var node = ev.target;
    if (!node || !node.closest) return;
    var link = node.closest('a');
    if (!link) return;
    var href = link.getAttribute('href') || '';
    if (href.indexOf('tel:') === 0) track('click_to_call', { page: location.pathname });
    else if (href.indexOf('mailto:') === 0) track('click_email', { page: location.pathname });
  });

  if (document.body && document.body.getAttribute('data-track') === 'checklist') {
    track('view_checklist', { page: location.pathname });
    window.addEventListener('beforeprint', function () {
      track('print_checklist', { page: location.pathname });
    });
  }

  if (/\/thank-you\.html$/.test(location.pathname)) {
    var query = new URLSearchParams(location.search);
    var formName = query.get('form') || '';
    var fromPage = query.get('page') || '';
    if (/^[a-z]{1,40}$/.test(formName)) {
      if (fromPage.charAt(0) !== '/' || fromPage.indexOf('//') === 0 || fromPage.indexOf(' ') !== -1) fromPage = location.pathname;
      if (window.history && history.replaceState) history.replaceState(null, '', '/thank-you.html');
      track('generate_lead', { form_name: formName, page: fromPage });
    }
  }
})();

/* Rockin Rescues signup popup. Markup exists only on that page. */
(function () {
  var modal = document.getElementById('rr-signup');
  if (!modal) return;
  var KEY = 'tlvh-rr-signup';
  var dialog = modal.querySelector('.rr-modal-dialog');
  var form = document.getElementById('rr-signup-form');
  var formWrap = modal.querySelector('.rr-modal-form-wrap');
  var thanks = modal.querySelector('.rr-modal-thanks');
  var lastFocus = null;
  var opened = false;
  var autoDone = false;

  function seen() {
    try { return localStorage.getItem(KEY) === '1'; } catch (err) { return false; }
  }
  function markSeen() {
    try { localStorage.setItem(KEY, '1'); } catch (err) {}
  }
  function visible(el) {
    return el && !el.disabled && !el.closest('[hidden]') && el.offsetParent !== null;
  }
  function focusables() {
    return Array.prototype.slice.call(dialog.querySelectorAll('a[href], button, input, select, textarea')).filter(visible);
  }
  function showForm() {
    if (formWrap) formWrap.hidden = false;
    if (thanks) thanks.hidden = true;
    dialog.setAttribute('aria-labelledby', 'rr-signup-title');
    dialog.setAttribute('aria-describedby', 'rr-signup-desc');
  }
  function showThanks() {
    if (formWrap) formWrap.hidden = true;
    if (thanks) thanks.hidden = false;
    dialog.setAttribute('aria-labelledby', 'rr-thanks-title');
    dialog.removeAttribute('aria-describedby');
    var closeBtn = thanks.querySelector('[data-rr-close]');
    if (closeBtn) closeBtn.focus();
  }
  function openModal(fromAuto) {
    if (opened) return;
    opened = true;
    lastFocus = document.activeElement;
    showForm();
    modal.hidden = false;
    modal.classList.add('is-open');
    document.body.classList.add('no-scroll');
    markSeen();
    var first = form && form.querySelector('#rr-first');
    if (first) first.focus();
    if (fromAuto) autoDone = true;
  }
  function closeModal() {
    if (!opened) return;
    opened = false;
    modal.classList.remove('is-open');
    modal.hidden = true;
    document.body.classList.remove('no-scroll');
    markSeen();
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  function maybeAuto() {
    if (autoDone || opened || seen()) return;
    if (document.getElementById('site-drawer') && document.getElementById('site-drawer').classList.contains('open')) return;
    autoDone = true;
    openModal(true);
  }

  document.querySelectorAll('[data-rr-open]').forEach(function (btn) {
    btn.addEventListener('click', function () { openModal(false); });
  });
  modal.querySelectorAll('[data-rr-close]').forEach(function (el) {
    el.addEventListener('click', closeModal);
  });
  document.addEventListener('keydown', function (ev) {
    if (!opened) return;
    if (ev.key === 'Escape') { ev.preventDefault(); closeModal(); }
    if (ev.key === 'Tab') {
      var items = focusables();
      if (!items.length) return;
      var first = items[0], last = items[items.length - 1];
      if (ev.shiftKey && document.activeElement === first) { ev.preventDefault(); last.focus(); }
      else if (!ev.shiftKey && document.activeElement === last) { ev.preventDefault(); first.focus(); }
    }
  });

  if (form) {
    form.addEventListener('submit', function (ev) {
      if (!window.fetch || !window.FormData) return;
      ev.preventDefault();
      var status = form.querySelector('.form-status');
      var btn = form.querySelector('button[type="submit"]');
      if (status) status.textContent = '';
      if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = 'Sending...'; }
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { 'Accept': 'application/json' } })
        .then(function (r) { return r.json().catch(function () { return { ok: r.ok }; }); })
        .then(function (data) {
          if (data && data.ok) {
            markSeen();
            showThanks();
            if (typeof gtag === 'function') gtag('event', 'generate_lead', { form_name: 'rockin', page: location.pathname });
          } else {
            throw new Error((data && data.error) || 'error');
          }
        })
        .catch(function (err) {
          if (status) status.textContent = (err && err.message && err.message !== 'error')
            ? err.message
            : 'Sorry, that did not go through. Please call 484-547-8259 (cell) or 888-397-7352 (office).';
        })
        .then(function () {
          if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label || 'Send me updates'; }
        });
    });
  }

  setTimeout(maybeAuto, 8000);
  window.addEventListener('scroll', function () {
    var h = document.documentElement.scrollHeight - window.innerHeight;
    if (h > 0 && (window.scrollY / h) >= 0.5) maybeAuto();
  }, { passive: true });
})();
