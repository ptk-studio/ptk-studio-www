/* PTK Studio analytics: Google Analytics 4 (Firebase project ptk-studio-www),
   behind consent. Pattern from all-printable (docs/assets/js/core/analytics.js).

   - Nothing loads and no cookie is set until the visitor says yes. Say no
     (or send Do Not Track / Global Privacy Control) and gtag.js is never
     fetched.
   - The choice is remembered in localStorage and can be changed from any
     element with id="ptk-consent" (a footer link).
   - One page_view per page load (GA4's default for gtag 'config'), with app_id
     on /apps/<slug>/ pages. Also store_link_click, book_buy_click and scroll_depth events.

   The measurement ID is a public identifier, not a secret.
   ptk-studio#129 (Baseline: analytics). */
(function () {
  var MEASUREMENT_ID = 'G-FJNT9SHBYS';
  var KEY = 'ptk.analytics.consent';

  /* Love Coupons cards link to /apps/love-coupons/#<coupon data>. gtag reads the page address
     itself, so take that part out of the address before gtag can load, whatever the consent
     choice. A # that names an element on the page (#section) stays. replaceState is kept from
     before gtag wraps it, so a removal made after load is not reported as a page change. */
  var replaceAddress = history.replaceState.bind(history);
  function dropCouponData() {
    if (!/^\/apps\/love-coupons\/(index\.html)?$/.test(location.pathname)) return;
    var h = location.hash.slice(1);
    if (!h || document.getElementById(h)) return;
    replaceAddress(history.state, '', location.pathname + location.search);
  }
  dropCouponData();
  window.addEventListener('popstate', dropCouponData);
  window.addEventListener('hashchange', dropCouponData);

  function stored() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function remember(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function refused() {
    return navigator.doNotTrack === '1' || window.doNotTrack === '1' ||
           navigator.globalPrivacyControl === true;
  }
  /* Internal opt-out: ?mf_internal=1 sets a localStorage flag and GA4 is never loaded on this browser
     (no banner either); ?mf_internal=0 clears it. No GA4 Admin settings involved. */
  var INTERNAL_KEY = 'ptk.analytics.internal';
  try {
    var q = location.search.match(/[?&]mf_internal=([01])(?:&|$)/);
    if (q) { if (q[1] === '1') localStorage.setItem(INTERNAL_KEY, '1'); else localStorage.removeItem(INTERNAL_KEY); }
  } catch (e) {}
  function internal() { try { return localStorage.getItem(INTERNAL_KEY) === '1'; } catch (e) { return false; } }
  function granted() { return !refused() && !internal() && stored() === 'yes'; }

  /* /apps/<slug>/... -> "<slug>"; empty elsewhere. Sent as app_id. */
  function appSlug() {
    var m = location.pathname.match(/^\/apps\/([^\/]+)\//);
    return m && m[1] !== 'category' ? m[1] : '';
  }

  /* Events (only run after consent, so nothing here fires without it):
     store_link_click {app_id, store, placement}: any link to the App Store.
     app_click {product, destination, page}: every link to an app, store or book.
     persona_card_click {persona, target, placement}: /for/ cards and persona-page product links.
     signup_click {placement, product, utm_source}: a link to platform.88eggs.com (Builders sign-up).
     scroll_depth {app_id, percent}: first time 25/50/75/90 is passed.
     No personal data; only the page's app slug and the link position. */
  function track(slug) {
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href*="apps.apple.com"]');
      if (!a) return;
      var u = a.href.match(/[?&]utm_content=([^&]+)/);
      window.gtag('event', 'store_link_click', {
        app_id: slug || 'none',
        store: 'app_store',
        placement: a.getAttribute('data-placement') || (u ? u[1] : 'link'),
        transport_type: 'beacon'
      });
    }, true);
    /* book_buy_click {book, placement}: a "Buy on Amazon" button on /books/<slug>/. */
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a.buy[href*="amazon."]');
      if (!a) return;
      var m = location.pathname.match(/^\/books\/([^\/]+)\//);
      var all = document.querySelectorAll('a.buy[href*="amazon."]');
      window.gtag('event', 'book_buy_click', {
        book: m ? m[1] : 'none',
        placement: all.length > 1 && a === all[all.length - 1] ? 'bottom' : 'top',
        transport_type: 'beacon'
      });
    }, true);
    /* app_click {product, destination, page}: any link to an app, store or book, site-wide.
       destination: app_store | amazon | play_store | app_page | book_page. product: data-target, else the
       App Store ct= name, else the app/book slug in the link or page path, else the Amazon ASIN. */
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a) return;
      var u;
      try { u = new URL(a.href, location.href); } catch (x) { return; }
      var dest = '', product = '';
      if (u.hostname === 'apps.apple.com') {
        dest = 'app_store';
        var ct = u.search.match(/[?&]ct=(?:mf-www-)?([^&]+)/);
        product = ct ? ct[1] : '';
      } else if (/(^|\.)amazon\./.test(u.hostname)) {
        dest = 'amazon';
        var d = u.pathname.match(/\/dp\/([A-Z0-9]+)/);
        var pb = location.pathname.match(/^\/books\/([^\/]+)\//);
        product = pb ? pb[1] : (d ? d[1] : '');
      } else if (u.hostname === 'play.google.com') {
        dest = 'play_store';
      } else if (u.hostname === location.hostname) {
        var m = u.pathname.match(/^\/(apps|books)\/([^\/]+)\/$/);
        if (!m || m[2] === 'category') return;
        dest = m[1] === 'apps' ? 'app_page' : 'book_page';
        product = m[2];
      } else return;
      product = a.getAttribute('data-target') || product || slug || 'none';
      window.gtag('event', 'app_click', {
        product: product,
        destination: dest,
        page: location.pathname,
        transport_type: 'beacon'
      });
    }, true);
    /* persona_card_click {persona, target, placement}: a card on /for/ (placement hub), or a product
       link on a /for/<persona>/ page (placement page, target = the product). */
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[data-persona]');
      if (!a) return;
      window.gtag('event', 'persona_card_click', {
        persona: a.getAttribute('data-persona'),
        target: a.getAttribute('data-target') || 'persona_page',
        placement: a.getAttribute('data-placement') || 'page',
        transport_type: 'beacon'
      });
    }, true);
    /* signup_click {placement, product, utm_source}: a link to platform.88eggs.com (Builders sign-up).
       placement: data-placement, else the link's utm_content. product: data-target, else "platform".
       utm_source: the link's own utm_source, else "none". Counts clicks only; a completed sign-up is
       counted on the platform side. */
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href]');
      if (!a) return;
      var u;
      try { u = new URL(a.href, location.href); } catch (x) { return; }
      if (u.hostname !== 'platform.88eggs.com') return;
      window.gtag('event', 'signup_click', {
        placement: a.getAttribute('data-placement') || u.searchParams.get('utm_content') || 'link',
        product: a.getAttribute('data-target') || 'platform',
        utm_source: u.searchParams.get('utm_source') || 'none',
        transport_type: 'beacon'
      });
    }, true);
    var marks = [25, 50, 75, 90], seen = {};
    function onScroll() {
      var d = document.documentElement;
      var room = d.scrollHeight - window.innerHeight;
      if (room <= 0) return;
      var pct = (window.scrollY / room) * 100;
      marks.forEach(function (m) {
        if (pct >= m && !seen[m]) {
          seen[m] = 1;
          window.gtag('event', 'scroll_depth', { app_id: slug || 'none', percent: m });
        }
      });
    }
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  var loaded = false;
  function load() {
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    var cfg = {};
    var slug = appSlug();
    if (slug) cfg.app_id = slug;
    window.gtag('config', MEASUREMENT_ID, cfg);
    track(slug);
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + MEASUREMENT_ID;
    document.head.appendChild(s);
  }

  function label() { return granted() ? 'Usage stats: on' : 'Usage stats: off'; }
  function refreshToggle() {
    var t = document.getElementById('ptk-consent');
    if (t) t.textContent = label();
  }

  function set(yes) {
    if (internal()) { refreshToggle(); return; }
    remember(yes ? 'yes' : 'no');
    var bar = document.getElementById('ptk-consent-bar');
    if (bar) bar.remove();
    if (yes) load();
    else if (loaded) location.reload(); /* drop the loaded tag */
    refreshToggle();
  }

  function banner() {
    if (refused() || internal() || stored()) return;
    var bar = document.createElement('div');
    bar.id = 'ptk-consent-bar';
    bar.setAttribute('role', 'region');
    bar.setAttribute('aria-label', 'Usage statistics choice');
    bar.style.cssText = 'position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;' +
      'max-width:560px;margin:0 auto;padding:12px 14px;border-radius:10px;' +
      'background:#1f2328;color:#fff;font:14px/1.4 system-ui,-apple-system,sans-serif;' +
      'box-shadow:0 4px 18px rgba(0,0,0,.25);display:flex;gap:12px;align-items:center;flex-wrap:wrap';
    bar.innerHTML =
      '<span style="flex:1 1 260px">May we count anonymous visits with Google Analytics, ' +
      'so we know what people find useful? <a href="/privacy/" style="color:#9ecbff">Privacy</a></span>' +
      '<span style="display:flex;gap:8px">' +
      '<button type="button" data-c="no" style="padding:6px 12px;border-radius:6px;border:1px solid #888;background:transparent;color:#fff;cursor:pointer">No thanks</button>' +
      '<button type="button" data-c="yes" style="padding:6px 12px;border-radius:6px;border:0;background:#2f81f7;color:#fff;cursor:pointer">Allow</button>' +
      '</span>';
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('[data-c]');
      if (b) set(b.getAttribute('data-c') === 'yes');
    });
    document.body.appendChild(bar);
  }

  function init() {
    if (refused()) { remember('no'); }
    if (granted()) load();
    banner();
    var t = document.getElementById('ptk-consent');
    if (t) {
      refreshToggle();
      t.addEventListener('click', function (e) { e.preventDefault(); set(!granted()); });
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
