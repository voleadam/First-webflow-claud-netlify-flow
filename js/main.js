(function () {
  'use strict';

  // ── Mobile navbar toggle ──────────────────────────────────────────────────
  var btn = document.querySelector('.w-nav-button');
  var menu = document.querySelector('.w-nav-menu');

  if (btn && menu) {
    btn.setAttribute('aria-expanded', 'false');

    btn.addEventListener('click', function () {
      var open = menu.classList.toggle('w--open');
      btn.classList.toggle('w--open', open);
      btn.setAttribute('aria-expanded', String(open));
    });

    // Close on nav-link click (mobile)
    menu.querySelectorAll('.w-nav-link').forEach(function (link) {
      link.addEventListener('click', function () {
        menu.classList.remove('w--open');
        btn.classList.remove('w--open');
        btn.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // ── Homepage slider ───────────────────────────────────────────────────────
  var slider = document.querySelector('.w-slider');
  if (!slider) return;

  var mask = slider.querySelector('.w-slider-mask');
  var slides = Array.from(mask.querySelectorAll('.w-slide'));
  var navEl = slider.querySelector('.w-slider-nav');
  var leftBtn = slider.querySelector('.w-slider-arrow-left');
  var rightBtn = slider.querySelector('.w-slider-arrow-right');
  var total = slides.length;
  var current = 0;

  if (total < 2) return;

  // Slides are display:inline-block width:100% inside overflow:hidden mask.
  // Shift all slides by setting margin-left on the first slide.
  slides[0].style.transition = 'margin-left 0.45s ease';

  // Generate dot nav
  slides.forEach(function (_, i) {
    var dot = document.createElement('div');
    dot.className = 'w-slider-dot' + (i === 0 ? ' w-active' : '');
    dot.setAttribute('role', 'button');
    dot.setAttribute('aria-label', 'Slide ' + (i + 1));
    dot.addEventListener('click', function () { goTo(i); });
    navEl.appendChild(dot);
  });

  function updateDots() {
    navEl.querySelectorAll('.w-slider-dot').forEach(function (dot, i) {
      dot.classList.toggle('w-active', i === current);
    });
  }

  function goTo(n) {
    current = ((n % total) + total) % total;
    slides[0].style.marginLeft = current === 0 ? '' : '-' + (current * 100) + '%';
    updateDots();
  }

  leftBtn && leftBtn.addEventListener('click', function () { goTo(current - 1); });
  rightBtn && rightBtn.addEventListener('click', function () { goTo(current + 1); });
})();
