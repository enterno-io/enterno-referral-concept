/* Страница /referral — концепт: состояния прототипа, копирование, QR, системное «Поделиться», калькулятор. */
(function () {
  'use strict';
  var body = document.body, main = document.querySelector('.ref');
  if (!main) return;

  /* состояния прототипа: гость / вошел без приглашений / вошел с приглашениями */
  var states = main.querySelectorAll('[data-ref-state]');
  states.forEach(function (b) {
    b.addEventListener('click', function () {
      var s = b.getAttribute('data-ref-state');
      body.setAttribute('data-auth', s === 'guest' ? 'out' : 'in');
      body.setAttribute('data-refs', s === 'full' ? '1' : '0');
      states.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      document.querySelectorAll('[data-set-auth]').forEach(function (x) {
        x.setAttribute('aria-pressed', String(x.getAttribute('data-set-auth') === body.getAttribute('data-auth')));
      });
    });
  });

  /* копирование: ссылка и готовые сообщения */
  var copiedText = main.getAttribute('data-copied') || 'OK';
  function copy(text) {
    if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(text);
    return new Promise(function (ok, fail) {
      var t = document.createElement('textarea');
      t.value = text; t.setAttribute('readonly', ''); t.className = 'sr';
      document.body.appendChild(t); t.select();
      try { document.execCommand('copy') ? ok() : fail(); } catch (e) { fail(e); }
      t.remove();
    });
  }
  main.querySelectorAll('[data-copy-from]').forEach(function (b) {
    var label = b.querySelector('span'), orig = label ? label.textContent : '';
    b.addEventListener('click', function () {
      var src = document.getElementById(b.getAttribute('data-copy-from'));
      if (!src) return;
      var text = 'value' in src && src.tagName === 'INPUT' ? src.value : src.textContent;
      if (src.tagName === 'INPUT') src.select();
      copy(text).then(function () {
        if (!label) return;
        label.textContent = copiedText;
        b.setAttribute('aria-live', 'polite');
        setTimeout(function () { label.textContent = orig; }, 2000);
      }, function () {});
    });
  });

  /* QR-код */
  var qrBtn = main.querySelector('[data-qr]'), qr = document.getElementById('qr-panel');
  if (qrBtn && qr) qrBtn.addEventListener('click', function () {
    var open = qrBtn.getAttribute('aria-expanded') !== 'true';
    qrBtn.setAttribute('aria-expanded', String(open)); qr.hidden = !open;
  });

  /* системное «Поделиться» — только где оно есть (телефоны) */
  var nat = main.querySelector('[data-native]'), link = document.getElementById('ref-link');
  if (nat && navigator.share) {
    nat.hidden = false;
    nat.addEventListener('click', function () {
      navigator.share({ title: nat.getAttribute('data-title'), text: nat.getAttribute('data-text'), url: link ? link.value : location.href }).catch(function () {});
    });
  }

  /* калькулятор */
  var calc = main.querySelector('[data-calc]');
  if (calc) {
    var cfg = JSON.parse(calc.getAttribute('data-calc'));
    var r = document.getElementById('calc-n'), out = document.getElementById('calc-out'),
      unit = document.getElementById('calc-unit'), days = document.getElementById('calc-days'), money = document.getElementById('calc-money');
    var nf = new Intl.NumberFormat(cfg.lang === 'en' ? 'en-US' : 'ru-RU');
    var plural = function (n) {
      if (cfg.lang === 'en') return n === 1 ? cfg.unit[0] : cfg.unit[1];
      var a = n % 10, b = n % 100;
      if (a === 1 && b !== 11) return cfg.unit[0];
      if (a >= 2 && a <= 4 && (b < 12 || b > 14)) return cfg.unit[1];
      return cfg.unit[2];
    };
    var upd = function () {
      var n = parseInt(r.value, 10);
      out.textContent = n; unit.textContent = plural(n);
      days.textContent = nf.format(n * 30);
      money.textContent = cfg.rub ? nf.format(n * cfg.price) + ' ₽' : '$' + nf.format(n * cfg.price);
      r.setAttribute('aria-valuetext', n + ' ' + plural(n));
    };
    r.addEventListener('input', upd); upd();
  }
})();
