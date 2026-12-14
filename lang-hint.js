/* Language hint: if the visitor's browser language differs from the page language and a translated
   version exists (hreflang alternate), offer a one-tap switch. Never redirects automatically
   (Google advises against language redirects). Dismissal or any language-switcher click is remembered. */
(function () {
  var KEY = 'ka_lh_x';
  var T = {
    en: ['This page is also available in English.', 'Switch to English'],
    de: ['Diese Seite gibt es auch auf Deutsch.', 'Auf Deutsch lesen'],
    fr: ['Cette page existe aussi en français.', 'Lire en français'],
    es: ['Esta página también está disponible en español.', 'Leer en español'],
    it: ['Questa pagina è disponibile anche in italiano.', 'Leggi in italiano'],
    nl: ['Deze pagina is ook beschikbaar in het Nederlands.', 'Lees in het Nederlands'],
    pt: ['Esta página também está disponível em português.', 'Ler em português']
  };
  try { if (localStorage.getItem(KEY) === '1') return; } catch (e) {}
  var page = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  var prefs = (navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ''])
    .map(function (l) { return String(l).slice(0, 2).toLowerCase(); });
  if (prefs.indexOf(page) !== -1) return;           // visitor reads this language
  var target = null, href = null;
  for (var i = 0; i < prefs.length; i++) {
    var l = prefs[i];
    if (!T[l]) continue;
    var link = document.querySelector('link[rel="alternate"][hreflang="' + l + '"]');
    if (link) { target = l; href = link.getAttribute('href'); break; }
  }
  if (!target) return;

  function push(ev) { try { (window.dataLayer = window.dataLayer || []).push({ event: ev, hint_from: page, hint_to: target }); } catch (e) {} }
  function remember() { try { localStorage.setItem(KEY, '1'); } catch (e) {} }

  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.lang-sw a')) remember();
  });

  function show() {
    if (document.querySelector('.ka-lh')) return;
    var bar = document.createElement('div');
    bar.className = 'ka-lh';
    bar.setAttribute('role', 'region');
    bar.setAttribute('lang', target);
    bar.setAttribute('aria-label', T[target][0]);
    bar.innerHTML = '<span></span><a></a><button type="button" aria-label="Close">&times;</button>';
    bar.querySelector('span').textContent = T[target][0];
    var a = bar.querySelector('a');
    a.textContent = T[target][1];
    a.href = href;
    a.hreflang = target;
    a.addEventListener('click', function () { remember(); push('lang_hint_click'); });
    bar.querySelector('button').addEventListener('click', function () { remember(); push('lang_hint_dismiss'); bar.remove(); });
    var css = document.createElement('style');
    css.textContent = '.ka-lh{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:9998;display:flex;align-items:center;gap:12px;flex-wrap:wrap;justify-content:center;max-width:calc(100% - 24px);box-sizing:border-box;padding:10px 12px 10px 16px;background:#0B2143;color:#fff;border-radius:12px;box-shadow:0 12px 32px -12px rgba(8,26,54,.5);font:500 14px/1.35 "Instrument Sans",system-ui,sans-serif}'
      + '.ka-lh a{color:#0B2143;background:#fff;padding:7px 12px;border-radius:8px;text-decoration:none;font-weight:600;white-space:nowrap}'
      + '.ka-lh button{background:none;border:0;color:#fff;font-size:20px;line-height:1;cursor:pointer;padding:4px 6px}'
      + '@media(max-width:480px){.ka-lh{bottom:76px;font-size:13px}}';
    document.head.appendChild(css);
    document.body.appendChild(bar);
    push('lang_hint_view');
  }

  // Wait until the cookie banner (.kac) is gone, so the two never stack.
  var tries = 0;
  (function wait() {
    if (!document.body || document.querySelector('.kac')) {
      if (++tries < 120) setTimeout(wait, 1000);
      return;
    }
    setTimeout(show, 1200);
  })();
})();
