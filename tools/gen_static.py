import json, html, os, re, unicodedata, datetime
ROOT = '/home/claude/dicsite'
BASE = 'https://portaldotupi.com'
E = html.escape
def slug(l): return unicodedata.normalize('NFD', l).encode('ascii', 'ignore').decode().lower()
DICTS = [
  dict(id='vlb', dir='tupi-antigo', lang='Tupi antigo', src='português', tgt='tupi antigo',
       book='Vocabulário na língua brasílica', short='Vocabulário na língua brasílica', cite='anônimo jesuítico, séc. XVI–XVII; 2.ª ed. de Carlos Drumond, 1952–1953',
       intro='Dicionário português–tupi antigo (língua brasílica) dos jesuítas do Brasil, compilado entre o fim do século XVI e o começo do XVII. Cada verbete traz o português (em ortografia atual e na original), o tupi antigo como está na fonte e, entre ‹ ›, uma forma normalizada.'),
  dict(id='montoya', dir='guarani-antigo', lang='Guarani antigo', src='espanhol', tgt='guarani antigo',
       book='Arte, y bocabulario de la lengua guarani', short='Montoya, Arte, y bocabulario (1640)', cite='Antonio Ruiz de Montoya, Madri, 1640',
       intro='Vocabulário espanhol–guarani antigo do jesuíta Antonio Ruiz de Montoya (1640), o grande dicionário do guarani das missões. Cada verbete traz o espanhol de 1640, o guarani antigo como está na fonte e, entre ‹ ›, a forma em grafia guarani atual.'),
]
CSS = open(f'{ROOT}/tools/static.css').read()
import sys as _sys; _sys.path.insert(0, f'{ROOT}/tools'); from nav import nav as _nav
def page(title, desc, canon, body, crumbs=''):
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:type" content="website"><meta property="og:locale" content="pt_BR">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style><link rel="stylesheet" href="/assets/orn.css"><script src="/assets/orn.js" defer></script>
</head><body>{_nav('tupi' if '/tupi-antigo/' in canon else ('gn' if '/guarani-antigo/' in canon else ''))}
<header><div class="in"><nav class="ui crumbs"><a href="/">Portal do Tupi</a>{crumbs}</nav>
{body}
<footer class="ui"><p>Projeto pessoal de preservação cultural e democratização do conhecimento. <a href="/sobre.html">Fontes, método e contato</a> · <a href="/">Busca nos dicionários</a></p></footer>
<i class="fecho" aria-hidden="true"></i>
</main></body></html>'''
urls = [('/', '1.0'), ('/sobre.html', '0.8'), ('/creditos.html', '0.5'), ('/gravuras.html', '0.8'), ('/biblioteca/', '0.9'), ('/biblioteca/manuscripto-guarany-1880/', '0.8'), ('/biblioteca/catecismo-montoya-1640/', '0.8'), ('/biblioteca/sermones-yapuguay-1727/', '0.8'), ('/biblioteca/catecismo-yapuguay-1724/', '0.8'), ('/biblioteca/vocabulario-caetano-1879/', '0.8'), ('/biblioteca/diccionario-brasiliano-1795/', '0.8'), ('/biblioteca/prosodia-da-lingoa/', '0.8'), ('/biblioteca/prosodia-da-lingoa/a.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/b.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/c.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/cancioneiro.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/corpo.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/d.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/e.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/f-g.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/h-i.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/l.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/m.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/n-o.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/p.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/q-r.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/s.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/t.html', '0.6'), ('/biblioteca/prosodia-da-lingoa/v-z.html', '0.6'), ('/biblioteca/bettendorff.html', '0.9'), ('/biblioteca/marcgrave-1648.html', '0.8'), ('/biblioteca/marcgrave-1648-livro-1.html', '0.8'), ('/biblioteca/marcgrave-1648-livro-2.html', '0.8'), ('/biblioteca/marcgrave-1648-livro-3.html', '0.8'), ('/biblioteca/marcgrave-1648-livro-4.html', '0.8'), ('/biblioteca/marcgrave-1648-livro-5.html', '0.8'), ('/biblioteca/marcgrave-1648-livro-6.html', '0.8'), ('/biblioteca/marcgrave-1648-livro-7.html', '0.8'), ('/biblioteca/lery-1578-coloquio.html', '0.8'), ('/biblioteca/staden-1557.html', '0.8'), ('/biblioteca/conquista-1733/', '0.9')] + [(f'/biblioteca/conquista-1733/{x}', '0.6') for x in sorted(os.listdir('/home/claude/dicsite/biblioteca/conquista-1733')) if x.startswith('s') and x.endswith('.html')] + [(f'/biblioteca/sermones-yapuguay-1727/{x}', '0.6') for x in sorted(os.listdir('/home/claude/dicsite/biblioteca/sermones-yapuguay-1727')) if x.endswith('.html') and x!='index.html'] + [(f'/biblioteca/catecismo-yapuguay-1724/{x}', '0.6') for x in sorted(os.listdir('/home/claude/dicsite/biblioteca/catecismo-yapuguay-1724')) if x.endswith('.html') and x!='index.html'] + [('/biblioteca/arte-anchieta-1595/', '0.9')] + [(f'/biblioteca/arte-anchieta-1595/{x}', '0.7') for x in sorted(os.listdir('/home/claude/dicsite/biblioteca/arte-anchieta-1595')) if x.endswith('.html') and x!='index.html'] + [('/biblioteca/cartas-camaroes-1645/', '0.9'), ('/biblioteca/cartas-camaroes-1645/sampaio-1906.html', '0.6'), ('/biblioteca/nomes-corpo-castilho-1613/', '0.9'), ('/biblioteca/glossario-abbeville-1614/', '0.9'), ('/biblioteca/evreux-1615/', '0.9'), ('/biblioteca/glossario-luccock-1820/', '0.9'), ('/biblioteca/evreux-1615/apendice.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-i.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-ii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-iii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-ix.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-l.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-vii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-viii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-x.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xiii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xiv.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xix.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xl.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xli.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xliii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xliv.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xlix.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xlv.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xlvi.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xlvii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xlviii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xv.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xvi.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xvii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xviii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xx.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxi.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxiii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxix.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxv.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxvi.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxviii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxx.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxxi.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxxii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxxiii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxxiv.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxxix.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxxv.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxxvi.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxxvii.html', '0.6'), ('/biblioteca/evreux-1615/cap-1-xxxviii.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-i.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-ii.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-iii.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-iv.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-ix.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-v.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-vi.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-vii.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-viii.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-xi.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-xii.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-xiiii.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-xix.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-xvi.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-xvii.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-xviii.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-xx.html', '0.6'), ('/biblioteca/evreux-1615/cap-2-xxi.html', '0.6'), ('/biblioteca/evreux-1615/introducao.html', '0.6'), ('/biblioteca/evreux-1615/notas.html', '0.6'), ('/biblioteca/evreux-1615/preliminares.html', '0.6')] + [('/biblioteca/lery-1580/', '0.9')] + [(f'/biblioteca/lery-1580/{x}', '0.6') for x in sorted(os.listdir('/home/claude/dicsite/biblioteca/lery-1580')) if x.endswith('.html') and x!='index.html'] + [('/biblioteca/thevet-insulaire/', '0.9')] + [(f'/biblioteca/thevet-insulaire/{x}', '0.6') for x in sorted(os.listdir('/home/claude/dicsite/biblioteca/thevet-insulaire')) if x.endswith('.html') and x!='index.html'] + [('/biblioteca/primeiras-letras-1923/', '0.9')] + [(f'/biblioteca/primeiras-letras-1923/{x}', '0.6') for x in sorted(os.listdir('/home/claude/dicsite/biblioteca/primeiras-letras-1923')) if x.endswith('.html') and x!='index.html'] + [(f'/biblioteca/cartas-camaroes-1645/carta-{i}.html', '0.7') for i in range(1, 7)] + [('/biblioteca/oracoes-dialogos/', '0.9')] + [(f'/biblioteca/oracoes-dialogos/{x}', '0.7') for x in sorted(os.listdir('/home/claude/dicsite/biblioteca/oracoes-dialogos')) if x.endswith('.html') and x!='index.html'] + [('/biblioteca/poesias-anchieta/', '0.9')] + [(f'/biblioteca/poesias-anchieta/{x}', '0.7') for x in sorted(os.listdir('/home/claude/dicsite/biblioteca/poesias-anchieta')) if x.endswith('.html') and x!='index.html'] + [('/biblioteca/arte-figueira-1621/', '0.9')] + [(f'/biblioteca/arte-figueira-1621/{x}', '0.7') for x in sorted(os.listdir('/home/claude/dicsite/biblioteca/arte-figueira-1621'), key=lambda x: (len(x), x)) if x.endswith('.html') and x!='index.html'] + [('/biblioteca/catecismo-araujo-1686/', '0.9'), ('/biblioteca/catecismo-araujo-1686/edicao-1618.html', '0.6')] + [(f'/biblioteca/catecismo-araujo-1686/{x}', '0.6') for x in sorted(os.listdir('/home/claude/dicsite/biblioteca/catecismo-araujo-1686')) if x.endswith('.html') and x!='index.html']
for d in DICTS:
    rows = json.load(open(f'{ROOT}/data/{d["id"]}.json'))
    os.makedirs(f'{ROOT}/{d["dir"]}', exist_ok=True)
    letters = []
    for r in rows:
        if r[6] not in letters: letters.append(r[6])
    nav = '<nav class="letters ui" aria-label="Letras">' + ''.join(f'<a href="/{d["dir"]}/{slug(l)}.html">{E(l)}</a>' for l in letters) + '</nav>'
    # index of the dictionary
    counts = {l: sum(1 for r in rows if r[6] == l) for l in letters}
    nfmt = f'{len(rows):,}'.replace(',', '.')
    body = f'''<h1>{E(d["lang"])}: {E(d["book"])}</h1>
<p class="ui sub">{E(d["cite"])} · {nfmt} verbetes</p></div></header><main>
<p>{E(d["intro"])}</p>
<p>Escolha uma letra para ler o dicionário de {E(d["tgt"])}, ou use a <a href="/#{d["id"]}">busca</a> (em {E(d["src"])} ou em {E(d["tgt"])}, na grafia antiga ou na atual).</p>
{nav}
<ul class="ui count">''' + ''.join(f'<li><a href="/{d["dir"]}/{slug(l)}.html">{E(l)}</a> <span>{counts[l]} verbetes</span></li>' for l in letters) + '</ul>'
    open(f'{ROOT}/{d["dir"]}/index.html', 'w').write(page(
        f'Dicionário de {d["tgt"]} online ({d["src"]}–{d["tgt"]}): {d["book"]} | Portal do Tupi',
        f'{d["lang"]}: {d["book"]} ({d["cite"]}). Dicionário {d["src"]}–{d["tgt"]} completo, com {len(rows)} verbetes, grafia original e atualizada.',
        f'{BASE}/{d["dir"]}/', body, f' › {E(d["lang"])}'))
    urls.append((f'/{d["dir"]}/', '0.9'))
    for i, l in enumerate(letters):
        es = [r for r in rows if r[6] == l]
        items = []
        for r in es:
            _, pt, pm, tp, tn, pg, _ = r
            o = f'<small>{E(pt)}</small>' if pm != pt else ''
            n = f'<div class="tn">‹{E(tn)}›</div>' if tn and tn != tp else ''
            items.append(f'<div class="e"><div class="pt">{E(pm)}{o}</div><div class="pg">{E(d["short"])}, {E(pg)}</div><div class="tp" lang="{"tpw" if d["id"]=="vlb" else "gn"}">{E(tp)}</div>{n}</div>')
        prev = f'<a href="/{d["dir"]}/{slug(letters[i-1])}.html">← {E(letters[i-1])}</a>' if i else ''
        nxt = f'<a href="/{d["dir"]}/{slug(letters[i+1])}.html">{E(letters[i+1])} →</a>' if i < len(letters) - 1 else ''
        sample = ', '.join(r[2].split(',')[0].split('.')[0] for r in es[:6])
        body = f'''<h1>{E(d["lang"])} — letra {E(l)}</h1>
<p class="ui sub">{E(d["book"])} ({E(d["cite"])}) · {len(es)} verbetes</p></div></header><main>
{nav}
<p class="ui note">Verbetes de {E(d["src"])} começados por {E(l)}, com a tradução em {E(d["tgt"])}. Em vermelho, o {E(d["tgt"])} como está na fonte; entre ‹ ›, a forma {"normalizada" if d["id"]=="vlb" else "em grafia atual"}. <a href="/#{d["id"]}">Buscar uma palavra</a>.</p>
{''.join(items)}
<nav class="pn ui">{prev}<span></span>{nxt}</nav>'''
        open(f'{ROOT}/{d["dir"]}/{slug(l)}.html', 'w').write(page(
            f'{d["lang"]} — letra {l}: dicionário {d["src"]}–{d["tgt"]} | Portal do Tupi',
            f'Dicionário {d["src"]}–{d["tgt"]}, letra {l}: {sample}… {len(es)} verbetes do {d["book"]} ({d["cite"]}), com grafia original e atualizada.',
            f'{BASE}/{d["dir"]}/{slug(l)}.html', body,
            f' › <a href="/{d["dir"]}/">{E(d["lang"])}</a> › {E(l)}'))
        urls.append((f'/{d["dir"]}/{slug(l)}.html', '0.7'))
today = datetime.date.today().isoformat()
open(f'{ROOT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod><priority>{p}</priority></url>\n' for u, p in urls) + '</urlset>\n')
open(f'{ROOT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n')
print(len(urls))
