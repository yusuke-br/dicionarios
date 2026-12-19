/* Portal do Tupi — idiomas da interface e das traduções.
   Cada texto traduzível vem em elementos irmãos com classe L-xx (L-pt, L-es, L-en, L-gn, L-yrl, L-fr, L-de).
   Para incluir um idioma novo: acrescente-o em LANGS (com ready:true quando houver tradução da interface)
   e escreva os elementos L-xx correspondentes. Onde faltar tradução, vale a cadeia de reserva (FALLBACK). */
(function(){
var LANGS=[
 {id:'pt',name:'Português',ready:true},
 {id:'es',name:'Español',ready:true},
 {id:'en',name:'English',ready:false},
 {id:'gn',name:'Avañe’ẽ',ready:false},
 {id:'yrl',name:'Nheengatu',ready:false},
 {id:'fr',name:'Français',ready:false},
 {id:'de',name:'Deutsch',ready:false}];
var FALLBACK={pt:['pt','es'],es:['es','pt'],en:['en','pt','es'],gn:['gn','es','pt'],yrl:['yrl','pt','es'],fr:['fr','en','pt','es'],de:['de','en','pt','es']};
var HTMLLANG={pt:'pt-BR',es:'es',en:'en',gn:'gn',yrl:'yrl',fr:'fr',de:'de'};
var H=document.documentElement, ids=LANGS.map(function(l){return l.id}), hooks=[];
function ok(l){return ids.indexOf(l)>=0}
var cur='pt';
try{var u=new URLSearchParams(location.search).get('lang'),s=localStorage.getItem('dic-lang'),n=(navigator.language||'').slice(0,2).toLowerCase();
 var ready=function(l){return LANGS.some(function(x){return x.id===l&&x.ready})};
 cur=ok(u)?u:(location.hash==='#es'?'es':(ok(s)?s:(ready(n)?n:'pt')));}catch(e){}
function chain(l){return FALLBACK[l]||[l,'pt']}
function pick(avail,l){var c=chain(l||cur);for(var i=0;i<c.length;i++)if(avail.indexOf(c[i])>=0)return c[i];return avail[0]}
function langsOf(el){var r=[];(el.className||'').toString().replace(/(?:^|\s)L-([a-z]{2,3})(?=\s|$)/g,function(_,x){r.push(x)});return r}
function apply(root){
 var els=(root||document).querySelectorAll('[class*="L-"]'),groups=new Map();
 els.forEach(function(e){var ls=langsOf(e);if(!ls.length)return;var p=e.parentNode;if(!groups.has(p))groups.set(p,[]);groups.get(p).push([e,ls])});
 groups.forEach(function(list){var avail=[];list.forEach(function(x){x[1].forEach(function(l){if(avail.indexOf(l)<0)avail.push(l)})});
  var w=pick(avail);list.forEach(function(x){x[0].classList.toggle('L-on',x[1].indexOf(w)>=0)})});
}
function set(l,save){if(!ok(l))l='pt';cur=l;H.lang=HTMLLANG[l]||l;H.setAttribute('data-lang',l);
 H.classList.toggle('es',pick(['pt','es'])==='es');/* compatibilidade com o CSS antigo */
 if(save!==false){try{localStorage.setItem('dic-lang',l)}catch(e){}}
 apply();document.querySelectorAll('.lang button[data-lang]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.lang===l)});
 hooks.forEach(function(f){try{f(l)}catch(e){}});}
function buildSwitch(){document.querySelectorAll('.lang').forEach(function(box){
 box.innerHTML=LANGS.filter(function(l){return l.ready||l.id===cur}).map(function(l){return '<button type="button" data-lang="'+l.id+'" lang="'+(HTMLLANG[l.id]||l.id)+'">'+l.name+'</button>'}).join('');
 box.addEventListener('click',function(e){var b=e.target.closest('button[data-lang]');if(b)set(b.dataset.lang)});});}
H.classList.add('i18n','pre');var st=document.createElement('style');st.textContent='html.pre .L-'+cur+'{display:revert!important}';document.head.appendChild(st);H.setAttribute('data-lang',cur);H.classList.toggle('es',pick(['pt','es'])==='es');
window.PTI18N={get lang(){return cur},langs:LANGS,chain:chain,pick:pick,set:set,apply:apply,on:function(f){hooks.push(f)}};if(!window.I18N)window.I18N=window.PTI18N;
function init(){buildSwitch();set(cur,false);H.classList.remove('pre');
 var t;new MutationObserver(function(){clearTimeout(t);t=setTimeout(apply,30)}).observe(document.body,{childList:true,subtree:true});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
