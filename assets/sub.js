(function () {
  var b = document.getElementById('cx-menu'), n = document.getElementById('cx-nav');
  if (!b || !n) return;
  b.addEventListener('click', function () {
    var o = n.classList.toggle('is-open');
    b.setAttribute('aria-expanded', String(o));
  });
})();
