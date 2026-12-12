/* Shared App Store link builder for mochi-factory.com app pages.
   Pages mark a store button with data-store="<key>". The link is built here, once.

   GO LIVE SWITCH: set an app's id below (one line). Until an app has an id its
   button stays hidden and the page shows its pre-launch note instead.

   Campaign tags (source-tags playbook): every link carries
   ct=mf-www-<key> and utm_source/medium/campaign/content, the same as the
   hand-written badges on the live app pages. The provider token (pt) is added
   only once it is set below. No analytics or tracking is added here. */
(function () {
  var APP_IDS = {
    'hanzi-echo': '',             // <- set the App Store id here on launch day
    'photo-tidy-up': '',          // <- set the App Store id here on launch day
    'love-coupons': '',           // <- set the App Store id here on launch day
    'passport-photo': '',         // <- set the App Store id here on launch day
    'gym': '6806344752'
  };
  var CAMPAIGN = { pt: '' };   // provider token: blank until it is given (board #30)
  var MONTH = '2026-12';       // utm_campaign suffix: <key>-YYYY-MM

  function build(key) {
    var id = APP_IDS[key];
    if (!id) return null;
    var q = ['ct=mf-www-' + key];
    if (CAMPAIGN.pt) q.push('pt=' + encodeURIComponent(CAMPAIGN.pt));
    q.push('utm_source=mochi-factory', 'utm_medium=site',
           'utm_campaign=' + key + '-' + MONTH, 'utm_content=app-page-badge');
    return 'https://apps.apple.com/app/id' + id + '?' + q.join('&');
  }

  document.querySelectorAll('[data-store]').forEach(function (a) {
    var href = build(a.getAttribute('data-store'));
    if (href) { a.href = href; a.hidden = false; }
  });
  document.querySelectorAll('[data-prelaunch]').forEach(function (n) {
    if (build(n.getAttribute('data-prelaunch'))) n.hidden = true;
  });
})();
