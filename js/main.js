/* Al Ain Approval — site behaviour (no dependencies).
   Hooks: [data-nav-toggle] [data-accordion] [data-toggle] [data-tabs]/[data-filter]
          [data-search] [data-searchable] form[data-lead-form] [data-reveal] [data-toc] */
(function () {
  'use strict';
  document.documentElement.classList.add('js');

  var PHONE = '+971 2 546 4741';
  var ERROR_TEXT = 'We could not send your enquiry. Please call ' + PHONE + ' or WhatsApp +971 50 351 2542 so we do not miss it.';
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* ---------- Sticky header shadow ---------- */
  var header = $('[data-header]');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-stuck', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Mobile navigation drawer ---------- */
  var navToggle = $('[data-nav-toggle]');
  var nav = navToggle && document.getElementById(navToggle.getAttribute('aria-controls'));
  var mqDesktop = window.matchMedia('(min-width: 1024px)');
  function syncInert() {
    // The closed drawer is off-screen on phones: keep it out of the tab order and the accessibility tree.
    if (!nav) return;
    if (mqDesktop.matches || nav.classList.contains('is-open')) nav.removeAttribute('inert');
    else nav.setAttribute('inert', '');
  }
  function setNav(open) {
    if (!nav) return;
    nav.classList.toggle('is-open', open);
    // Start the drawer exactly under the header (top bar + header), whatever the scroll position.
    nav.style.top = open && header ? Math.max(0, header.getBoundingClientRect().bottom) + 'px' : '';
    navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    navToggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.classList.toggle('nav-open', open);
    syncInert();
  }
  if (navToggle && nav) {
    navToggle.addEventListener('click', function () { setNav(!nav.classList.contains('is-open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setNav(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('is-open')) { setNav(false); navToggle.focus(); } });
    var onBreakpoint = function () { setNav(false); };
    if (mqDesktop.addEventListener) mqDesktop.addEventListener('change', onBreakpoint); else if (mqDesktop.addListener) mqDesktop.addListener(onBreakpoint);
    syncInert();
  }

  /* ---------- Disclosure toggles (FAQ accordions, expandable cards) ---------- */
  function setExpanded(btn, open) {
    var target = document.getElementById(btn.getAttribute('aria-controls'));
    if (!target) return;
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    target.hidden = !open;
    var item = btn.closest('.faq-item, .card');
    if (item) item.classList.toggle('is-open', open);
  }
  $$('[data-accordion]').forEach(function (group) {
    var buttons = $$('button[aria-controls]', group);
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var open = btn.getAttribute('aria-expanded') !== 'true';
        buttons.forEach(function (other) { if (other !== btn) setExpanded(other, false); });
        setExpanded(btn, open);
      });
    });
  });
  $$('[data-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () { setExpanded(btn, btn.getAttribute('aria-expanded') !== 'true'); });
  });

  /* Deep links: services.html#civil-defense should open that card and scroll to it. */
  function expandFromHash() {
    var id = decodeURIComponent(location.hash.replace('#', ''));
    if (!id) return;
    var el = document.getElementById(id);
    if (!el) return;
    var btn = el.matches('button[aria-controls]') ? el : $('button[aria-controls]', el);
    if (btn && btn.getAttribute('aria-expanded') !== 'true') setExpanded(btn, true);
    window.setTimeout(function () { el.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' }); }, 60);
  }
  window.addEventListener('hashchange', expandFromHash);
  if (location.hash) window.setTimeout(expandFromHash, 50);

  /* ---------- Tabs / category filters ---------- */
  $$('[data-tabs]').forEach(function (tablist) {
    var tabs = $$('[data-filter]', tablist);
    var scopeSel = tablist.getAttribute('data-tabs');
    var scope = scopeSel ? $(scopeSel) : document;
    tablist.setAttribute('role', 'tablist');
    function apply(filter) {
      tabs.forEach(function (t) {
        var on = t.getAttribute('data-filter') === filter;
        t.classList.toggle('is-active', on);
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.setAttribute('tabindex', on ? '0' : '-1');
      });
      $$('[data-category]', scope).forEach(function (card) {
        card.hidden = !(filter === 'all' || card.getAttribute('data-category') === filter);
      });
      $$('[data-filter-section]', scope).forEach(function (sec) {
        var cat = sec.getAttribute('data-filter-section');
        sec.hidden = !(filter === 'all' || cat === filter);
      });
    }
    tabs.forEach(function (t, i) {
      t.setAttribute('role', 'tab');
      t.addEventListener('click', function () { apply(t.getAttribute('data-filter')); });
      t.addEventListener('keydown', function (e) {
        var dir = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (!dir) return;
        e.preventDefault();
        var next = tabs[(i + dir + tabs.length) % tabs.length];
        next.focus();
        apply(next.getAttribute('data-filter'));
      });
    });
    var initial = tabs.filter(function (t) { return t.classList.contains('is-active'); })[0] || tabs[0];
    if (initial) apply(initial.getAttribute('data-filter'));
  });

  /* ---------- Search + chips (Insights) ---------- */
  var searchInput = $('[data-search]');
  if (searchInput) {
    var scope = $(searchInput.getAttribute('data-search')) || document;
    var items = $$('[data-searchable]', scope);
    var chips = $$('[data-chips] [data-chip]');
    var empty = $('[data-empty]', scope);
    var activeChip = 'all';
    function runSearch() {
      var q = searchInput.value.trim().toLowerCase();
      var visible = 0;
      items.forEach(function (it) {
        var text = (it.getAttribute('data-searchable') + ' ' + it.textContent).toLowerCase();
        var cat = it.getAttribute('data-category') || '';
        var show = (!q || text.indexOf(q) !== -1) && (activeChip === 'all' || cat === activeChip);
        it.hidden = !show;
        if (show) visible++;
      });
      if (empty) empty.hidden = visible !== 0;
    }
    searchInput.addEventListener('input', runSearch);
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        activeChip = chip.getAttribute('data-chip');
        chips.forEach(function (c) { c.classList.toggle('is-active', c === chip); c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'); });
        $$('[data-category-link]').forEach(function (l) { l.classList.toggle('is-active', l.getAttribute('data-category-link') === activeChip); });
        runSearch();
      });
    });
    $$('[data-category-link]').forEach(function (link) {
      link.addEventListener('click', function (e) {
        e.preventDefault();
        var cat = link.getAttribute('data-category-link');
        var chip = chips.filter(function (c) { return c.getAttribute('data-chip') === cat; })[0];
        if (chip) chip.click();
      });
    });
    var params = new URLSearchParams(location.search);
    if (params.get('q')) { searchInput.value = params.get('q'); runSearch(); }
  }

  /* ---------- Lead forms → contact-handler.php ---------- */
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  var loadedAt = Date.now();

  function showAlert(form, type, text) {
    var box = $('.alert', form);
    if (!box) { box = document.createElement('div'); box.className = 'alert'; box.setAttribute('role', 'status'); form.appendChild(box); }
    box.className = 'alert alert-' + type;
    box.textContent = text;
    box.hidden = false;
    if (type === 'error') box.setAttribute('role', 'alert');
  }

  function fileNames(form) {
    var input = $('input[type="file"]', form);
    var out = $('.field-file__names', form);
    if (!input || !out) return;
    input.addEventListener('change', function () {
      var names = Array.prototype.map.call(input.files, function (f) { return f.name; });
      out.textContent = names.length ? names.join(', ') : '';
    });
  }

  function handleLeadForm(form) {
    var endpoint = form.getAttribute('action') || 'contact-handler.php';
    var button = $('button[type="submit"]', form);
    fileNames(form);

    // ?service=<slug or title> preselects the service dropdown.
    var select = $('select[name="service"]', form);
    var wanted = new URLSearchParams(location.search).get('service');
    if (select && wanted) {
      var w = wanted.toLowerCase();
      Array.prototype.some.call(select.options, function (opt) {
        if (opt.value.toLowerCase() === w || (opt.getAttribute('data-slug') || '').toLowerCase() === w) { select.value = opt.value; return true; }
        return false;
      });
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var hp = $('input[name="website"]', form);
      if (hp && hp.value) return; // honeypot
      if (Date.now() - loadedAt < 2000) { showAlert(form, 'error', 'Please take a moment to review your details before sending.'); return; }

      var required = $$('[required]', form);
      var firstInvalid = null;
      required.forEach(function (field) {
        var bad = field.type === 'checkbox' ? !field.checked : !field.value.trim();
        if (!bad && field.type === 'email') bad = !EMAIL_RE.test(field.value.trim());
        field.setAttribute('aria-invalid', bad ? 'true' : 'false');
        if (bad && !firstInvalid) firstInvalid = field;
      });
      if (firstInvalid) {
        var consent = firstInvalid.type === 'checkbox';
        showAlert(form, 'error', consent ? 'Please confirm you agree to the Privacy Policy before sending.' : 'Please complete the highlighted fields with a valid email address and phone number.');
        firstInvalid.focus();
        return;
      }

      var data = new FormData(form);
      var ptype = data.get('project_type');
      if (ptype) {
        data.set('message', 'Project type: ' + ptype + '\n\n' + (data.get('message') || ''));
        data.delete('project_type');
      }
      data.delete('website');
      data.delete('consent');
      if (!data.get('company')) data.set('company', '');
      if (!data.get('subject')) data.set('subject', form.getAttribute('data-subject') || document.title);

      var original = button ? button.innerHTML : '';
      if (button) { button.disabled = true; button.innerHTML = '<span>Sending…</span>'; }
      var alertBox = $('.alert', form);
      if (alertBox) alertBox.hidden = true;

      fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } })
        .then(function (res) { return res.text().then(function (txt) { return { ok: res.ok, txt: txt }; }); })
        .then(function (r) {
          var json = null;
          try { json = JSON.parse(r.txt); } catch (err) { json = null; }
          if (r.ok && json && json.success) {
            showAlert(form, 'success', json.message || 'Thank you. Your enquiry has been sent; our team will respond within one working day.');
            form.reset();
            $$('[aria-invalid]', form).forEach(function (f) { f.removeAttribute('aria-invalid'); });
            var names = $('.field-file__names', form); if (names) names.textContent = '';
            if (window.gtag) window.gtag('event', 'generate_lead', { form_id: form.id || 'lead-form' });
          } else {
            showAlert(form, 'error', (json && json.message) ? json.message + ' ' + ERROR_TEXT : ERROR_TEXT);
          }
        })
        .catch(function () { showAlert(form, 'error', ERROR_TEXT); })
        .then(function () { if (button) { button.disabled = false; button.innerHTML = original; } });
    });
  }
  $$('form[data-lead-form]').forEach(handleLeadForm);

  /* ---------- Scroll reveal ---------- */
  var revealItems = $$('[data-reveal]');
  revealItems.forEach(function (el) { el.classList.add('reveal'); });
  if (revealItems.length) {
    if (!('IntersectionObserver' in window) || reduceMotion) {
      revealItems.forEach(function (el) { el.classList.add('is-visible'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-visible'); io.unobserve(en.target); } });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
      revealItems.forEach(function (el) { io.observe(el); });
    }
  }

  /* ---------- Table of contents / side nav highlighting ---------- */
  $$('[data-toc]').forEach(function (toc) {
    var links = $$('a[href^="#"]', toc);
    var sections = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); }).filter(Boolean);
    if (!sections.length || !('IntersectionObserver' in window)) return;
    function activate(id) { links.forEach(function (a) { a.classList.toggle('is-active', a.getAttribute('href') === '#' + id); }); }
    var tocObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) activate(en.target.id); });
    }, { rootMargin: '-30% 0px -60% 0px', threshold: 0 });
    sections.forEach(function (s) { tocObserver.observe(s); });
    activate(sections[0].id);
  });
})();
