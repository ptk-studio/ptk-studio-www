/* PTK Studio screenshot lightbox. One shared script for every app page.
   Click or tap a screenshot (any img inside .shots, or an img with data-zoom)
   to enlarge it. Esc closes, left/right arrows and the buttons go to the
   previous/next shot in the same set, tapping outside the image closes,
   swipe left/right on a phone. No third-party code, no network calls.
   board #35 PVTI_lADOD779R84BullKzhQpxvE */
(function () {
  var SEL = '.shots img, img[data-zoom]';
  var imgs = [], idx = 0, root, view, cap, count, closeBtn, opener, startX = null;

  function css() {
    var s = document.createElement('style');
    s.textContent =
      SEL.split(', ').map(function (x) { return x; }).join(',') + '{cursor:zoom-in}' +
      '#ptk-lb{position:fixed;inset:0;z-index:2147483647;display:none;align-items:center;justify-content:center;' +
      'background:rgba(20,16,30,.88);touch-action:pan-y pinch-zoom;overscroll-behavior:contain}' +
      '#ptk-lb[data-open]{display:flex}' +
      '#ptk-lb figure{margin:0;display:flex;flex-direction:column;align-items:center;gap:.6rem;max-width:100%}' +
      '#ptk-lb img{max-width:min(92vw,520px);max-height:calc(100vh - 7rem);max-height:calc(100dvh - 7rem);width:auto;height:auto;' +
      'border-radius:.9rem;box-shadow:0 8px 40px rgba(0,0,0,.5);cursor:default;background:#fff}' +
      '#ptk-lb figcaption{max-width:min(92vw,520px);color:#fff;font:14px/1.4 system-ui,-apple-system,sans-serif;text-align:center}' +
      '#ptk-lb button{position:absolute;display:flex;align-items:center;justify-content:center;width:44px;height:44px;' +
      'border:0;border-radius:50%;background:rgba(255,255,255,.16);color:#fff;font:26px/1 system-ui,sans-serif;cursor:pointer}' +
      '#ptk-lb button:hover{background:rgba(255,255,255,.3)}' +
      '#ptk-lb button:focus-visible{outline:3px solid #9ecbff;outline-offset:2px}' +
      '#ptk-lb .lb-x{top:max(12px,env(safe-area-inset-top));right:12px}' +
      '#ptk-lb .lb-p{left:12px;top:50%;margin-top:-22px}' +
      '#ptk-lb .lb-n{right:12px;top:50%;margin-top:-22px}' +
      '#ptk-lb .lb-c{position:absolute;top:max(22px,calc(env(safe-area-inset-top) + 10px));left:16px;color:#fff;' +
      'font:14px/1 system-ui,-apple-system,sans-serif;opacity:.85}' +
      '@media (max-width:34rem){#ptk-lb .lb-p,#ptk-lb .lb-n{top:auto;bottom:14px;margin:0}#ptk-lb .lb-p{left:calc(50% - 56px)}#ptk-lb .lb-n{right:calc(50% - 56px)}' +
      '#ptk-lb img{max-height:calc(100vh - 11rem);max-height:calc(100dvh - 11rem)}}';
    document.head.appendChild(s);
  }

  function build() {
    root = document.createElement('div');
    root.id = 'ptk-lb';
    root.setAttribute('role', 'dialog');
    root.setAttribute('aria-modal', 'true');
    root.setAttribute('aria-label', 'Screenshot viewer');
    root.innerHTML =
      '<span class="lb-c" aria-live="polite"></span>' +
      '<button type="button" class="lb-x" aria-label="Close">&times;</button>' +
      '<button type="button" class="lb-p" aria-label="Previous screenshot">&#8249;</button>' +
      '<button type="button" class="lb-n" aria-label="Next screenshot">&#8250;</button>' +
      '<figure><img alt=""><figcaption></figcaption></figure>';
    view = root.querySelector('img');
    cap = root.querySelector('figcaption');
    count = root.querySelector('.lb-c');
    closeBtn = root.querySelector('.lb-x');
    root.addEventListener('click', function (e) {
      var t = e.target;
      if (t.closest('.lb-p')) go(-1);
      else if (t.closest('.lb-n')) go(1);
      else if (t.closest('.lb-x') || t === root || t.tagName === 'FIGURE' || t.tagName === 'FIGCAPTION') close();
    });
    root.addEventListener('touchstart', function (e) { startX = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
    root.addEventListener('touchend', function (e) {
      if (startX === null) return;
      var dx = e.changedTouches[0].clientX - startX;
      startX = null;
      if (Math.abs(dx) > 50) go(dx < 0 ? 1 : -1);
    }, { passive: true });
    document.body.appendChild(root);
  }

  function show() {
    var el = imgs[idx];
    view.src = el.currentSrc || el.src;
    view.alt = el.alt;
    cap.textContent = el.alt;
    count.textContent = imgs.length > 1 ? (idx + 1) + ' / ' + imgs.length : '';
    var multi = imgs.length > 1;
    root.querySelector('.lb-p').style.display = multi ? '' : 'none';
    root.querySelector('.lb-n').style.display = multi ? '' : 'none';
    [1, -1].forEach(function (d) {
      var nb = imgs[(idx + d + imgs.length) % imgs.length];
      if (nb && nb !== el) { var p = new Image(); p.src = nb.currentSrc || nb.src; }
    });
  }

  function go(d) {
    if (imgs.length < 2) return;
    idx = (idx + d + imgs.length) % imgs.length;
    show();
  }

  function open(el) {
    if (!root) { css(); build(); }
    document.body.appendChild(root);
    var set = el.closest('.shots');
    imgs = set ? Array.prototype.slice.call(set.querySelectorAll('img')) : [el];
    idx = Math.max(0, imgs.indexOf(el));
    opener = el;
    show();
    root.setAttribute('data-open', '');
    document.documentElement.style.overflow = 'hidden';
    closeBtn.focus();
  }

  function close() {
    root.removeAttribute('data-open');
    view.removeAttribute('src');
    document.documentElement.style.overflow = '';
    if (opener) opener.focus();
  }

  document.addEventListener('click', function (e) {
    var el = e.target.closest && e.target.closest(SEL);
    if (el && !(root && root.contains(el))) { e.preventDefault(); open(el); }
  });

  document.addEventListener('keydown', function (e) {
    if (root && root.hasAttribute('data-open')) {
      if (e.key === 'Escape') close();
      else if (e.key === 'ArrowLeft') go(-1);
      else if (e.key === 'ArrowRight') go(1);
      else if (e.key === 'Tab') {
        /* keep focus inside the viewer */
        var f = Array.prototype.filter.call(root.querySelectorAll('button'), function (b) { return b.style.display !== 'none'; });
        var i = f.indexOf(document.activeElement);
        e.preventDefault();
        f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus();
      } else return;
      if (e.key !== 'Tab') e.preventDefault();
    } else if ((e.key === 'Enter' || e.key === ' ') && e.target.matches && e.target.matches(SEL)) {
      e.preventDefault();
      open(e.target);
    }
  });

  /* make shots reachable by keyboard */
  function init() {
    Array.prototype.forEach.call(document.querySelectorAll(SEL), function (el) {
      el.tabIndex = 0;
      el.setAttribute('role', 'button');
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
