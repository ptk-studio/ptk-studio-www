/* Shared App Store link builder for mochi-factory.com app pages.
   Pages mark a store button with data-store="<key>". The link is built here, once.

   GO LIVE SWITCH: set an app's id below (one line). Until an app has an id its
   button stays hidden and the page shows its pre-launch note instead.

   Campaign tags: blank until the provider token is given (board #30). While
   blank, links carry no tags. No analytics or tracking is added here. */
(function () {
  var APP_IDS = {
    'hanzi-echo': '',             // <- set the App Store id here on launch day
    'photo-tidy-up': '',          // <- set the App Store id here on launch day
    'love-coupons': '',           // <- set the App Store id here on launch day
    'passport-photo': '',         // <- set the App Store id here on launch day
    'gym': '6806344752'
  };
  var CAMPAIGN = { pt: '', ct: '', mt: '' };   // provider token, campaign, media type

  function build(key) {
    var id = APP_IDS[key];
    if (!id) return null;
    var url = 'https://apps.apple.com/app/id' + id, q = [];
    ['pt', 'ct', 'mt'].forEach(function (k) { if (CAMPAIGN[k]) q.push(k + '=' + encodeURIComponent(CAMPAIGN[k])); });
    return q.length ? url + '?' + q.join('&') : url;
  }

  document.querySelectorAll('[data-store]').forEach(function (a) {
    var href = build(a.getAttribute('data-store'));
    if (href) { a.href = href; a.hidden = false; }
  });
  document.querySelectorAll('[data-prelaunch]').forEach(function (n) {
    if (build(n.getAttribute('data-prelaunch'))) n.hidden = true;
  });
})();
