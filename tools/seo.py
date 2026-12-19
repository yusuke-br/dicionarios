#!/usr/bin/env python3
"""SEO de todas as páginas: Open Graph/Twitter, theme-color e dados estruturados (JSON-LD),
entre os marcadores <!--seo--> … <!--/seo-->. Idempotente. uso: python3 tools/seo.py"""
import re, os, glob, json, html
ROOT = '/home/claude/dicsite'; BASE = 'https://portaldotupi.com'
AUTOR = {"@type": "Person", "name": "Rubens Miranda"}
SITE = {"@type": "WebSite", "@id": BASE + "/#site", "name": "Portal do Tupi", "url": BASE + "/",
        "alternateName": ["Dicionário de tupi antigo", "Dicionário de guarani antigo", "Diccionario de guaraní antiguo"],
        "inLanguage": ["pt-BR", "es"]}
VLB = {"@type": ["DefinedTermSet", "Dataset"], "@id": BASE + "/tupi-antigo/#dic", "name": "Vocabulário na língua brasílica (dicionário português–tupi antigo)",
       "url": BASE + "/tupi-antigo/", "inLanguage": ["pt", "tpw"], "isAccessibleForFree": True, "creator": AUTOR,
       "description": "Dicionário português–tupi antigo dos jesuítas do Brasil (séculos XVI–XVII), transcrito da 2.ª edição de Carlos Drumond (1952–1953), com grafia original, português atualizado e tupi normalizado.",
       "keywords": ["tupi antigo", "língua brasílica", "tupinambá", "dicionário tupi", "vocabulário tupi"]}
MON = {"@type": ["DefinedTermSet", "Dataset"], "@id": BASE + "/guarani-antigo/#dic", "name": "Arte, y bocabulario de la lengua guarani — Antonio Ruiz de Montoya, 1640 (diccionario español–guaraní antiguo)",
       "url": BASE + "/guarani-antigo/", "inLanguage": ["es", "gn"], "isAccessibleForFree": True, "creator": AUTOR,
       "description": "Vocabulario español–guaraní antiguo de Antonio Ruiz de Montoya (Madrid, 1640), con el guaraní en grafía actual y traducción al portugués.",
       "keywords": ["guaraní antiguo", "guarani antigo", "Montoya", "diccionario guaraní", "lengua guaraní"]}
LIVROS = {
 'biblioteca/staden-1557.html': dict(name="Warhaftige Historia und beschreibung eyner Landtschafft der Wilden Nacketen Grimmigen Menschfresser Leuthen", author="Hans Staden", date="1557", lang=["de", "pt", "es", "tpw"], img="/img/staden/s000.webp"),
 'biblioteca/lery-1578-coloquio.html': dict(name="Colloque de l'entrée ou arrivée en la terre du Brésil (Histoire d'un voyage fait en la terre du Brésil)", author="Jean de Léry", date="1580", lang=["fr", "tpw", "pt", "es"], img="/img/g/lery-1000.webp"),
 'biblioteca/marcgrave-1648-livro-1.html': dict(name="Historia naturalis Brasiliae, liber I: de herbis", author="Georg Marcgrave", date="1648", lang=["la", "tpw", "pt", "es"], img="/img/hnb/n1_033.webp"),
 'biblioteca/marcgrave-1648-livro-2.html': dict(name="Historia naturalis Brasiliae, liber II: de fruticibus", author="Georg Marcgrave", date="1648", lang=["la", "tpw", "pt", "es"], img="/img/hnb/n2_070.webp"),
 'biblioteca/marcgrave-1648-livro-3.html': dict(name="Historia naturalis Brasiliae, liber III: de arboribus", author="Georg Marcgrave", date="1648", lang=["la", "tpw", "pt", "es"], img="/img/hnb/n3_095a.webp"),
 'biblioteca/marcgrave-1648-livro-4.html': dict(name="Historia naturalis Brasiliae, liber IV: de piscibus", author="Georg Marcgrave", date="1648", lang=["la", "tpw", "pt", "es"], img="/img/hnb/n4_165a.webp"),
 'biblioteca/marcgrave-1648-livro-5.html': dict(name="Historia naturalis Brasiliae, liber V: de avibus", author="Georg Marcgrave", date="1648", lang=["la", "tpw", "pt", "es"], img="/img/hnb/n5_206.webp"),
 'biblioteca/marcgrave-1648-livro-6.html': dict(name="Historia naturalis Brasiliae, liber VI: de quadrupedibus et serpentibus", author="Georg Marcgrave", date="1648", lang=["la", "tpw", "pt", "es"], img="/img/hnb/n6_235a.webp"),
 'biblioteca/marcgrave-1648-livro-7.html': dict(name="Historia naturalis Brasiliae, liber VII: de insectis", author="Georg Marcgrave", date="1648", lang=["la", "tpw", "pt", "es"], img="/img/hnb/n7_248a.webp"),
 'biblioteca/marcgrave-1648.html': dict(name="Historia naturalis Brasiliae", author="Georg Marcgrave; Willem Piso", date="1648", lang=["la", "tpw", "pt", "es"], img="/img/gv/marcgrave1648-p001-000.webp"),
 'biblioteca/conquista-1733/index.html': dict(name="Aba reta y caray eŷ baecue Tupâ upe ynemboaguiye uca hague (Conquista espiritual, versão guarani de 1733)", author="Antonio Ruiz de Montoya; Baptista Caetano de Almeida Nogueira", date="1733", lang=["gn", "pt", "es"], img="/img/gv/montoya1639j-p005-000.webp"),
 'biblioteca/sermones-yapuguay-1727/index.html': dict(name="Sermones y exemplos en lengua guarani", author="Nicolás Yapuguay", date="1727", lang=["gn", "es", "pt"], img="/img/gv/araujo1618-p035-002.webp"),
 'biblioteca/catecismo-yapuguay-1724/index.html': dict(name="Explicacion de el catechismo en lengua guarani", author="Nicolás Yapuguay", date="1724", lang=["gn", "es", "pt"], img="/img/gv/araujo1618-p035-002.webp"),
 'biblioteca/arte-anchieta-1595/index.html': dict(name="Arte de grammatica da lingoa mais usada na costa do Brasil", author="José de Anchieta", date="1595", lang=["pt", "tpw", "la", "es"], img="/biblioteca/arte-anchieta-1595/img/f000a.webp"),
 'biblioteca/primeiras-letras-1923/index.html': dict(name="Primeiras letras: cantos de Anchieta, o dialogo de João de Léry, trovas indigenas", author="Afrânio Peixoto", date="1923", lang=["pt", "es", "tpw", "yrl"], img="/biblioteca/primeiras-letras-1923/img/capa.webp"),
 'biblioteca/thevet-insulaire/index.html': dict(name="Le grand insulaire et pilotage (chapitres de l'Amérique)", author="André Thevet", date="1586", lang=["fr", "pt", "es", "tpw"], img="/biblioteca/thevet-insulaire/img/mapa-057.webp"),
 'biblioteca/lery-1580/index.html': dict(name="Histoire d'un voyage faict en la terre du Bresil, autrement dite Amerique", author="Jean de Léry", date="1580", lang=["fr", "pt", "es", "tpw"], img="/biblioteca/lery-1580/img/rosto.webp"),
 'biblioteca/evreux-1615/index.html': dict(name="Voyage dans le nord du Brésil fait durant les années 1613 et 1614", author="Yves d'Évreux", date="1615", lang=["fr", "pt", "es", "tpw"], img="/img/gv/evreux1864-p006-000.webp"),
 'biblioteca/glossario-luccock-1820/index.html': dict(name="A glossary of those Tupi words (Notes on Rio de Janeiro, and the southern parts of Brazil)", author="John Luccock", date="1820", lang=["tpw", "pt", "es"], img="/img/gv/araujo1618-p035-002.webp"),
 'biblioteca/glossario-abbeville-1614/index.html': dict(name="Glossario das palavras e phrases da lingua tupi de Claude d'Abbeville (1614)", author="Rodolfo Garcia", date="1919", lang=["tpw", "pt", "fr", "es"], img="/img/gv/abbeville1614-p709-000.webp"),
 'biblioteca/nomes-corpo-castilho-1613/index.html': dict(name="Nomes das partes do corpo humano pella lingua do Brasil (1613)", author="Pero de Castilho", date="1613", lang=["tpw", "pt", "es"], img="/img/gv/araujo1618-p035-002.webp"),
 'biblioteca/oracoes-dialogos/index.html': dict(name="Orações e diálogos da doutrina cristã na língua brasílica", author="Anônimo", date="1700/1740", lang=["tpw", "pt", "es"], img="/img/gv/araujo1618-p035-002.webp"),
 'biblioteca/poesias-anchieta/index.html': dict(name="Poesias", author="José de Anchieta", date="1560/1597", lang=["tpw", "pt", "es"], img="/img/gv/araujo1618-p035-002.webp"),
 'biblioteca/cartas-camaroes-1645/index.html': dict(name="Cartas dos Camarões (1645)", author="Felipe Camarão; Diogo da Costa; Diogo Pinheiro Camarão", date="1645", lang=["tpw", "pt", "es"], img="/img/gv/araujo1618-p035-002.webp", license="https://creativecommons.org/licenses/by/4.0/"),
 'biblioteca/arte-figueira-1621/index.html': dict(name="Arte da lingua brasilica", author="Luís Figueira", date="1621", lang=["pt", "tpw", "la", "es"], img="/biblioteca/arte-figueira-1621/img/fa00.webp"),
 'biblioteca/catecismo-araujo-1686/index.html': dict(name="Catecismo brasilico da doutrina christãa", author="Antonio de Araujo", date="1686", lang=["tpw", "pt", "la"], img="/img/gv/araujo1618-p035-002.webp"),
 'biblioteca/catecismo-montoya-1640/index.html': dict(name="Catecismo de la lengua guarani", author="Antonio Ruiz de Montoya", date="1640", lang=["gn", "es", "pt"], img="/img/gv/araujo1618-p035-002.webp"),
 'biblioteca/manuscripto-guarany-1880/index.html': dict(name="Um manuscripto guarany (Declaracion de la doctrina christiana, 1851)", author="Antonio Joaquim de Macedo Soares; Baptista Caetano de Almeida Nogueira", date="1880", lang=["gn", "pt", "es"], img="/img/gv/araujo1618-p035-002.webp"),
 'biblioteca/prosodia-da-lingoa/index.html': dict(name="Prosodia da lingoa", author="Anônimo", date="17..", lang=["pt", "tpw", "es"], img="/img/gv/araujo1618-p035-002.webp"),
 'biblioteca/diccionario-brasiliano-1795/index.html': dict(name="Diccionario portuguez e brasiliano", author="Anônimo", date="1795", lang=["pt", "tpw"], img="/img/gv/araujo1618-p035-002.webp"),
 'biblioteca/vocabulario-caetano-1879/index.html': dict(name="Vocabulario das palavras guaranis usadas pelo traductor da Conquista espiritual", author="Baptista Caetano de Almeida Nogueira", date="1879", lang=["gn", "pt", "es"], img="/img/gv/montoya1639j-p005-000.webp"),
 'biblioteca/bettendorff.html': dict(name="Compendio da doutrina christãa na lingua portugueza, e brasilica", author="João Filipe Bettendorff", date="1800", lang=["pt", "tpw"], img="/img/gv/bettendorff1687-p002-000.webp"),
}
OGIMG = {'index.html': '/img/gv/abbeville1614-p709-000.webp', 'gravuras.html': '/img/gv/abbeville1614-p709-000.webp',
         'biblioteca/index.html': '/img/gv/araujo1618-p035-002.webp', 'sobre.html': '/img/g/taba-1000.webp', 'creditos.html': '/img/g/lery-1000.webp'}
NOMES = {'tupi-antigo': 'Tupi antigo', 'guarani-antigo': 'Guarani antigo', 'biblioteca': 'Biblioteca', 'conquista-1733': 'Conquista espiritual em guarani (1733)', 'catecismo-montoya-1640': 'Catecismo de la lengua guarani (1640)', 'catecismo-araujo-1686': 'Catecismo brasilico (1686)', 'arte-anchieta-1595': 'Arte de Anchieta (1595)', 'arte-figueira-1621': 'Arte de Figueira (1621)', 'cartas-camaroes-1645': 'Cartas dos Camarões (1645)', 'poesias-anchieta': 'Poesias de Anchieta', 'oracoes-dialogos': 'Orações e diálogos (séc. XVIII)', 'nomes-corpo-castilho-1613': 'Nomes das partes do corpo humano (1613)', 'glossario-abbeville-1614': 'Palavras tupis de Abbeville (1614)', 'evreux-1615': 'Yves d’Évreux (1615)', 'lery-1580': 'Jean de Léry (1580)', 'thevet-insulaire': 'Thevet, Grand insulaire (c. 1586)', 'primeiras-letras-1923': 'Primeiras letras (1923)', 'glossario-luccock-1820': 'Glossário tupi de Luccock (1820)', 'sermones-yapuguay-1727': 'Sermones y exemplos en lengua guarani (1727)', 'catecismo-yapuguay-1724': 'Explicacion de el catechismo en lengua guarani (1724)', 'manuscripto-guarany-1880': 'Um manuscripto guarany (1880)', 'vocabulario-caetano-1879': 'Vocabulario guarani da Conquista (1879)', 'diccionario-brasiliano-1795': 'Diccionario portuguez e brasiliano (1795)', 'prosodia-da-lingoa': 'Prosodia da lingoa (séc. XVIII)'}
DESC_FALTA = {'creditos.html': 'Créditos das gravuras e ornamentos usados no Portal do Tupi: xilogravuras de Staden, Thevet, Léry e Marcgrave, todas em domínio público, com a biblioteca de origem.'}

def migalhas(rel, titulo):
    it = [("Portal do Tupi", BASE + "/")]
    parts = rel.split('/')
    if len(parts) > 1:
        it.append((NOMES.get(parts[0], parts[0]), f"{BASE}/{parts[0]}/"))
        if len(parts) > 2:
            it.append((NOMES.get(parts[1], parts[1]), f"{BASE}/{parts[0]}/{parts[1]}/"))
            if parts[2] != 'index.html': it.append((titulo, f"{BASE}/{rel}"))
        elif parts[1] != 'index.html': it.append((titulo, f"{BASE}/{rel}"))
    elif rel != 'index.html': it.append((titulo, f"{BASE}/{rel}"))
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(it)]}

def processa(f):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    s = open(f, encoding='utf-8').read()
    head_end = s.find('</head>')
    if head_end < 0: return False
    head = re.sub(r'<!--seo-->.*?<!--/seo-->', '', s[:head_end], flags=re.S)
    tit = html.unescape(re.search(r'<title>(.*?)</title>', head, re.S).group(1)).strip()
    curto = tit.split(' — ')[0].split(' | ')[0]
    d = re.search(r'<meta name="description" content="([^"]*)"', head)
    desc = html.unescape(d.group(1)) if d else DESC_FALTA.get(rel, '')
    url = BASE + '/' + (rel[:-10] if rel.endswith('index.html') else rel)
    img = OGIMG.get(rel) or ('/img/gv/montoya1639j-p005-000.webp' if rel.startswith('biblioteca/conquista-1733/') else None)
    img = img or (LIVROS[rel]['img'] if rel in LIVROS else '/img/gv/marcgrave1648-p001-000.webp')
    graph = [SITE]
    if rel == 'index.html':
        site = dict(SITE); site["potentialAction"] = {"@type": "SearchAction", "target": BASE + "/?q={search_term_string}", "query-input": "required name=search_term_string"}
        graph = [site, VLB, MON]
    else:
        wp = {"@type": "WebPage", "@id": url + "#pagina", "url": url, "name": tit, "description": desc, "isPartOf": {"@id": BASE + "/#site"}, "inLanguage": ["pt-BR", "es"], "breadcrumb": migalhas(rel, curto)}
        if rel.startswith('tupi-antigo/'): wp["about"] = {"@id": VLB["@id"]}; graph += [VLB]
        if rel.startswith('guarani-antigo/'): wp["about"] = {"@id": MON["@id"]}; graph += [MON]
        if rel == 'gravuras.html': wp["@type"] = ["CollectionPage", "ImageGallery"]
        if rel == 'sobre.html': wp["@type"] = "AboutPage"
        if rel in LIVROS:
            L = LIVROS[rel]
            graph.append({"@type": "Book", "@id": url + "#livro", "name": L["name"], "author": [{"@type": "Person", "name": a.strip()} for a in L["author"].split(';')],
                          "datePublished": L["date"], "inLanguage": L["lang"], "isAccessibleForFree": True, "license": L.get("license", "https://creativecommons.org/publicdomain/mark/1.0/"),
                          "url": url, "image": BASE + L["img"]})
            wp["mainEntity"] = {"@id": url + "#livro"}
        graph.append(wp)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(',', ':'))
    E = lambda x: html.escape(x, quote=True)
    bloco = ('<!--seo-->'
             + ('' if d else f'<meta name="description" content="{E(desc)}">')
             + '<meta name="theme-color" content="#1b2731">'
             + f'<meta property="og:site_name" content="Portal do Tupi"><meta property="og:locale:alternate" content="es_ES">'
             + ('' if 'og:title' in head else f'<meta property="og:title" content="{E(tit)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website">')
             + ('' if 'og:image' in head else f'<meta property="og:image" content="{BASE}{img}">')
             + f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(tit)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}{img}">'
             + f'<link rel="icon" href="/img/icone-64.png" type="image/png"><link rel="apple-touch-icon" href="/img/icone-180.png">'
             + f'<script type="application/ld+json">{ld}</script><!--/seo-->')
    # remove JSON-LD antigo (fora do bloco) e bloco anterior
    s2 = re.sub(r'<!--seo-->.*?<!--/seo-->', '', s, flags=re.S)
    s2 = re.sub(r'<script type="application/ld\+json">.*?</script>', '', s2, flags=re.S)
    s2 = re.sub(r'\n*</head>', '\n' + bloco + '\n</head>', s2, count=1)
    if s2 != s: open(f, 'w', encoding='utf-8').write(s2); return True
    return False

if __name__ == '__main__':
    fs = (glob.glob(f'{ROOT}/*.html') + glob.glob(f'{ROOT}/biblioteca/*.html') + glob.glob(f'{ROOT}/biblioteca/*/*.html') + glob.glob(f'{ROOT}/tupi-antigo/*.html') + glob.glob(f'{ROOT}/guarani-antigo/*.html'))
    print('páginas com SEO atualizado:', sum(processa(f) for f in fs))
