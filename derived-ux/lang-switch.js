(function () {
  var KEY = 'aimeee_figma_lang';
  var VALID = { zh: 1, en: 1, both: 1 };
  var root = document.documentElement;
  root.classList.add('js-on');

  function readCookie() {
    var m = document.cookie ? document.cookie.match(/(?:^|;\s*)aimeee_figma_lang=(zh|en|both)(?:;|$)/) : null;
    return m ? m[1] : null;
  }

  function readStored() {
    try {
      var v = window.localStorage.getItem(KEY);
      if (v && VALID[v]) return v;
    } catch (e) {}
    var c = readCookie();
    if (c) return c;
    return 'both';
  }

  function persist(mode) {
    try { window.localStorage.setItem(KEY, mode); } catch (e) {}
    try { document.cookie = 'aimeee_figma_lang=' + mode + '; path=/; max-age=31536000; SameSite=Lax'; } catch (e) {}
  }

  var STATUS = {
    zh: '繁體中文 · English notes hidden',
    en: 'English · Figma screen names & code tokens kept verbatim',
    both: '中英對照 · Bilingual view'
  };

  function apply(mode, save) {
    if (!VALID[mode]) mode = 'both';
    root.setAttribute('data-lang', mode);
    root.setAttribute('lang', mode === 'en' ? 'en' : 'zh-Hant');
    var btns = document.querySelectorAll('[data-setlang]');
    for (var i = 0; i < btns.length; i++) {
      btns[i].setAttribute('aria-pressed', btns[i].getAttribute('data-setlang') === mode ? 'true' : 'false');
    }
    var st = document.querySelectorAll('.gn-lang-status');
    for (var j = 0; j < st.length; j++) st[j].textContent = STATUS[mode];
    if (save) persist(mode);
  }

  apply(readStored(), false);

  function init() {
    apply(readStored(), false);
    document.addEventListener('click', function (ev) {
      var t = ev.target;
      while (t && t !== document && !(t.getAttribute && t.getAttribute('data-setlang'))) {
        t = t.parentNode;
      }
      if (t && t !== document && t.getAttribute('data-setlang')) {
        apply(t.getAttribute('data-setlang'), true);
      }
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();

  window.addEventListener('storage', function (ev) {
    if (ev.key === KEY && ev.newValue && VALID[ev.newValue]) apply(ev.newValue, false);
  });

  window.AimeeeSetLang = function (m) { apply(m, true); };
})();
