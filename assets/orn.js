/* Capitulares xilogravadas: <p class="ini"> recebe a gravura da primeira letra
   (A B C D E G H I L M N O P Q R S T Y). Letras sem gravura (ou acentuadas) usam
   a capitular tipográfica em vermelho. Funciona dentro de .L-pt/.L-es. */
(function () {
  var TEM = "ABCDEGHILMNOPQRSTY";
  function base() {
    var s = document.currentScript && document.currentScript.src;
    return s ? s.replace(/assets\/orn\.js.*$/, "") : "/";
  }
  var B = base();
  function capitular(el) {
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), t;
    while ((t = w.nextNode())) {
      var m = /\S/.exec(t.data);
      if (!m) continue;
      var i = m.index, ch = t.data.charAt(i), up = ch.toUpperCase();
      if (/["“«(¿¡]/.test(ch)) return; // pontuação inicial: deixa como está
      var rest = t.splitText(i); rest.data = rest.data.slice(1);
      var s = document.createElement("span");
      s.textContent = ch;
      if (TEM.indexOf(up) < 0 || ch !== up) s.className = "capt";
      else {
        s.className = "cap"; s.setAttribute("data-l", ch.toLowerCase());
        s.style.setProperty("--m", "url(" + B + "img/orn/ini-" + ch.toLowerCase() + ".webp)");
      }
      t.parentNode.insertBefore(s, rest);
      return;
    }
  }
  function run() {
    document.querySelectorAll("p.ini, .ini > p:first-of-type").forEach(function (p) {
      var parts = p.querySelectorAll(":scope > .L-pt, :scope > .L-es");
      if (parts.length) parts.forEach(capitular); else capitular(p);
    });
  }
  function navAtual(){var a=document.querySelector('.topo [aria-current]');if(a&&a.scrollIntoView&&window.innerWidth<760)try{a.scrollIntoView({inline:'center',block:'nearest'})}catch(e){}}
  var _r=run; run=function(){_r();navAtual()};
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
})();
