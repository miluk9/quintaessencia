/* Quinta Essência · reposicionamento. Único lugar pra trocar o link da aplicação. */
var QE_APLICACAO = 'https://typebot.co/quinta-essencia-aplicar-2026';
(function () {
  var chaves = ['utm_source','utm_medium','utm_campaign','utm_content','utm_term'], utm = {};
  try {
    var qs = new URLSearchParams(location.search), achou = false;
    chaves.forEach(function (k) { if (qs.get(k)) { utm[k] = qs.get(k).slice(0, 80); achou = true; } });
    if (achou) localStorage.setItem('qe-utm', JSON.stringify(utm));
    else utm = JSON.parse(localStorage.getItem('qe-utm') || '{}');
  } catch (e) {}
  var utmTxt = chaves.filter(function (k) { return utm[k]; }).map(function (k) { return k + '=' + encodeURIComponent(utm[k]); }).join('&');
  window.qeLinkAplicar = function (origem, extra) {
    return QE_APLICACAO + '?origem=' + encodeURIComponent(origem) + (extra ? '&' + extra : '') + (utmTxt ? '&' + utmTxt : '');
  };
  document.querySelectorAll('[data-aplicar]').forEach(function (a) {
    a.href = window.qeLinkAplicar(a.getAttribute('data-aplicar') || 'site-nova');
  });
})();
