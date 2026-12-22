#!/usr/bin/env python3
"""Generates the static pages. Shared header/footer live here; edit texts and run: python3 build.py"""
import hashlib, json, re, pathlib
HERE = pathlib.Path(__file__).parent
JAR = '''<svg class="jar" viewBox="0 0 40 48" aria-hidden="true"><g stroke="#D9A95F" stroke-width="2.6"><path d="M13 40 14.5 8M20 41V5.5M27 40 25.5 8"/></g><g fill="#C4161C"><ellipse cx="14.4" cy="7" rx="2.7" ry="3.7"/><ellipse cx="20" cy="4.4" rx="2.7" ry="3.7"/><ellipse cx="25.6" cy="7" rx="2.7" ry="3.7"/></g><path d="M9 14.5h22M11 14.5v3.2c0 1.6-5 2.6-5 7.300V41a4.500 4.500 0 0 0 4.500 4.500h19A4.500 4.500 0 0 0 34 41V25c0-4.700-5-5.700-5-7.300v-3.200" fill="none" stroke="#0F4A38" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg>'''

def asset(path):
    """Version the URL so phones never keep an old stylesheet or script."""
    return f'assets/{path}?v=' + hashlib.md5((HERE / 'assets' / path).read_bytes()).hexdigest()[:8]

def page(name, title, desc, body, cls=''):
    html = f'''<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0F4A38">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://betlemskesirky.github.io/assets/img/sdileni.jpg">
<link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="{asset('style.css')}">
</head>
<body class="{cls}">
<a class="skip" href="#obsah">Přeskočit na obsah</a>
<header class="top">
  <a class="brand" href="index.html">{JAR}<span>Betlémské sirky</span></a>
  <nav aria-label="Hlavní">
    <a href="index.html#sirky">Sirky</a>
    <a href="index.html#dotazy">Časté dotazy</a>
    <a class="cartlink" href="kosik.html">Košík <span class="count" data-count hidden></span></a>
  </nav>
</header>
<main id="obsah">
{body}
</main>
<footer>
  <a class="brand" href="index.html">{JAR}<span>Betlémské sirky</span></a>
  <p>Sirky nepatří dětem do rukou. Hořící svíčku nenechávejte bez dozoru, ani když je z Betléma.</p>
</footer>
<script src="{asset('products.js')}"></script>
<script src="{asset('app.js')}"></script>
</body>
</html>
'''
    html = re.sub(r'(?<=[\s>(])([AIKOSUVZaikosuvz]) (?=[\w<])', '\\1\u00a0', html)  # no one-letter words at line ends
    (HERE / name).write_text(html, encoding='utf-8')

P = json.loads(re.search(r'=\s*(\[.*\]);', (HERE / 'assets/products.js').read_text(encoding='utf-8'), re.S).group(1))
STAR = '<span class="star"><svg viewBox="0 0 120 120" aria-hidden="true"><path d="{}"/></svg><b>Novinka</b></span>'
import math
pts = []
for i in range(28):
    a, r = math.pi * i / 14 - math.pi / 2, 59 if i % 2 == 0 else 48
    pts.append(f'{60 + r * math.cos(a):.1f} {60 + r * math.sin(a):.1f}')
STAR = STAR.format('M' + 'L'.join(pts) + 'Z')

cards = ''.join(f'''
    <a class="card" href="{p['id']}.html">
      <span class="pic"><img src="assets/img/{p['images'][0][0]}" alt="{p['images'][0][1]}" width="1190" height="1190">{STAR if p.get('new') else ''}</span>
      <span class="row"><b>{p['name']}</b><b class="price">{p['price']} Kč</b></span>
      <span class="sub">{p['short']}</span>
    </a>''' for p in P if not p.get('addon'))  # add-ons are offered in the cart only

MATCH_L = '''<button class="strike" type="button" aria-label="Sfouknout sirku"><svg viewBox="0 0 30 128" aria-hidden="true"><path class="flame" d="M15 2C19 14 26 20 26 32a11 11 0 0 1-22 0C4 22 12 15 15 2Z"/><path class="core" d="M15 17c2 6 6 9 6 16a6 6 0 0 1-12 0c0-6 4-9 6-16Z"/><rect x="6" y="44" width="18" height="84" fill="#DDB06C"/><rect x="18" y="44" width="6" height="84" fill="#C4934F"/><path class="head" d="M15 29c7.500 0 12 6 12 13s-4 14-12 14S3 49 3 42s4.500-13 12-13Z"/></svg></button>'''

TRY_MATCH = '''<svg class="tm" viewBox="0 0 30 150" aria-hidden="true"><path class="flame" d="M15-34C21-16 31-7 31 8a16 16 0 0 1-32 0C-1-7 9-16 15-34Z"/><path class="core" d="M15-10c3 8 9 12 9 21a9 9 0 0 1-18 0c0-9 6-13 9-21Z"/><rect x="9.500" y="16" width="11" height="134" fill="#E9BE7C"/><rect x="16.500" y="16" width="4" height="134" fill="#C4934F"/><rect class="burn" x="9.500" y="16" width="11" height="134" fill="#2B1D18"/><path class="head" d="M15 2c5.500 0 9 5 9 11s-3 12-9 12-9-6-9-12S9.500 2 15 2Z"/></svg>'''

page('index.html', 'Betlémské sirky', 'Bojíte se, že vám zhasne betlémské světlo? Pořiďte si Betlémské sirky.', f'''
<section class="hero">
  <p class="claim">Bojíte se, že vám zhasne betlémské světlo?<br>Pořiďte si</p>
  <div class="title"><h1 class="vh">Betlémské sirky</h1><div class="word"><span class="nb"><span aria-hidden="true">Bet</span>{MATCH_L}<span aria-hidden="true">émské</span></span> <span aria-hidden="true">sirky</span></div></div>
</section>
<section class="cards" id="sirky" aria-label="Sirky">{cards}
</section>
<section class="band">
  <div class="bandtext">
    <h2>Udržitelnější forma betlémského světla.</h2>
    <p>Betlémské světlo k vám putuje přes půl Evropy. Stačí jeden závan větru a jeho cesta náhle končí. Betlémské sirky žádný vítr nepřekvapí. Stačí jen škrtnout a zapálit znovu, ve výhodném balení až 120krát. Škrtněte a pokračujte ve Vánocích, jako by se nic nestalo.</p>
  </div>
  <picture><source media="(max-width:820px)" srcset="assets/img/zavarovacka-mobil.webp" width="1200" height="1040"><img src="assets/img/zavarovacka.webp" alt="Zavařovačka plná dlouhých sirek vedle zavařovačky s hořící svíčkou" width="2400" height="1200"></picture>
</section>
<section class="try" aria-label="Zkuste si škrtnout">
  <h2>Zkuste si škrtnout.</h2>
  <p role="status" id="trytext">Přejeďte prstem po škrtátku.</p>
  <button class="striker" type="button" aria-label="Škrtnout sirkou"><span class="glow"></span>{TRY_MATCH}</button>
</section>
<section class="compare">
  <h2>Co se hodí vám?</h2>
  <div class="scroll"><table role="table">
    <thead><tr role="row"><td role="cell"></td><th scope="col" role="columnheader">Betlémské světlo</th><th scope="col" role="columnheader">Betlémské sirky</th></tr></thead>
    <tbody>
      <tr role="row"><th scope="row" role="rowheader">Kdy je k mání</th><td role="cell">Pár dní před Vánoci</td><td role="cell">Celý rok</td></tr>
      <tr role="row"><th scope="row" role="rowheader">Jak ho dostanete domů</th><td role="cell">V lucerně, velmi pomalu</td><td role="cell">V kapse</td></tr>
      <tr role="row"><th scope="row" role="rowheader">Když zafouká</th><td role="cell">Zhasne</td><td role="cell">Nic</td></tr>
      <tr role="row"><th scope="row" role="rowheader">Co když zhasne</th><td role="cell">Jdete znovu za skauty</td><td role="cell">Vezmete další sirku</td></tr>
      <tr role="row"><th scope="row" role="rowheader">Vydrží do příštích Vánoc</th><td role="cell">Zatím se to doma nikomu nepovedlo</td><td role="cell">Ano, v suchu</td></tr>
      <tr role="row"><th scope="row" role="rowheader">Cena</th><td role="cell">Zdarma</td><td role="cell">K nezaplacení</td></tr>
    </tbody>
  </table></div>
</section>
<section class="faq" id="dotazy">
  <h2>Časté dotazy</h2>
  <div>
    <details open><summary>Opravdu Betlémské sirky nikdy nevyhasnou?</summary><p>Ano. Nezapálená sirka ještě nikdy nevyhasla. Po škrtnutí máte zhruba patnáct vteřin.</p></details>
    <details><summary>Zhaslo mi betlémské světlo. Co teď?</summary><p>Zachovejte klid, zavřete okno a škrtněte. Rodině to říkat nemusíte.</p></details>
    <details><summary>Můžu s nimi zapálit i obyčejnou svíčku?</summary><p>Ano. Zapalte si svíčku Betlémskými sirkami a máte betlémskou svíčku.</p></details>
    <details><summary>Fungují i mimo Vánoce?</summary><p>Ano. Betlémské světlo po celý rok, včetně dortů, táboráků a výpadků proudu.</p></details>
    <details><summary>Jak si vybrat mezi basic a krbovými?</summary><p>Podívejte se, jestli máte krb.</p></details>
  </div>
</section>
''', 'home')

for p in P:
    thumbs = ''.join(f'<button type="button" data-img="{i}" data-note="{"".join(note)}" aria-label="{a}"{" aria-current=true" if n == 0 else ""}><img src="assets/img/{i}" alt="" width="120" height="120"></button>' for n, (i, a, *note) in enumerate(p['images']))
    specs = ''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in p['specs'])
    others = ''.join(f'<a href="{o["id"]}.html"><img src="assets/img/{o["images"][0][0]}" alt="" width="120" height="120"><span><b>{o["name"]}</b><br>{o["price"]} Kč</span></a>' for o in P if o is not p and not o.get('addon'))
    page(p['id'] + '.html', p['name'], p['short'], f'''
<article class="product">
  <div class="gallery">
    <div class="pic"><img id="main" src="assets/img/{p['images'][0][0]}" alt="{p['images'][0][1]}" width="1190" height="1190">{STAR if p.get('new') else ''}<a class="note-pic" id="picnote" href="zavarovacka.html" hidden></a></div>
    <div class="thumbs">{thumbs}</div>
  </div>
  <div class="info">
    <h1>{p['name']}</h1>
    <p class="lead">{p['claim']}</p>
    <p class="bigprice">{p['price']} Kč{f' <s>{p["was"]} Kč</s>' if p.get('was') else ''}</p>
    <div class="buy">
      <div class="qty"><button type="button" data-step="-1" aria-label="Ubrat">−</button><output id="qty" aria-live="polite">1</output><button type="button" data-step="1" aria-label="Přidat">+</button></div>
      <button class="btn" type="button" data-add="{p['id']}">Přidat do košíku</button>
    </div>
    <p class="added" role="status" id="added"></p>
    {''.join(f'<p>{t}</p>' for t in p['text'])}
    <table class="specs"><tbody>{specs}</tbody></table>
  </div>
</article>
<section class="others"><h2>K tomu se hodí</h2><div>{others}</div></section>
''', 'detail')

# Anonymous cart counter: a second Google Form with one short-answer question. Left empty, nothing is counted.
COUNT_ID = '1FAIpQLScBRUYbSST2Y_kRqedfkW6H4pKH1101WMTLnG8V73vTYgqqrQ'
COUNT_ENTRY = 'entry.302762062'
COUNT = COUNT_ID and COUNT_ENTRY
page('kosik.html', 'Košík – Betlémské sirky', 'Vaše Betlémské sirky na jednom místě.', f'''
<section class="cart"><h1>Košík</h1><div id="cart"{f' data-count-id="{COUNT_ID}" data-count-entry="{COUNT_ENTRY}"' if COUNT else ''}></div><noscript>Košík potřebuje zapnutý JavaScript.</noscript></section>
''')

# Waiting list: Google Form id (the part after /d/e/ in its public link) and the id of its e-mail question
# (entry.NNN from a pre-filled link). Without them the section is left out.
FORM_ID = '1FAIpQLSeS-Dvv4pK453aV6R9ee-fjp7V06qfT9Ou8jFzr2f50JS4VDQ'
FORM_ENTRY = 'entry.294303216'
WAIT = f'''
<section class="wait">
  <img src="assets/img/zapalovac.webp" alt="Hořící červený Betlémský zapalovač vedle krabičky Betlémských sirek" width="1190" height="1190">
  <div>
    <h2>Opravdu toužíte po Betlémských sirkách?</h2>
    <p>Nechte nám e-mail. Napíšeme vám hned, jak je začneme nabízet, ideálně včas před sezónou 2027. Možná bude i Betlémský zapalovač.</p>
    <form id="wait" action="https://docs.google.com/forms/d/e/{FORM_ID}/formResponse" method="post" target="_blank">
      <label for="mail">E-mail</label>
      <div class="field"><input id="mail" name="{FORM_ENTRY}" type="email" autocomplete="email" required maxlength="200"><button class="btn" type="submit">Dejte mi vědět</button></div>
      <p role="status" id="waitmsg"></p>
    </form>
    <p class="note">E-mail použijeme jen na zprávu o Betlémských sirkách. Uloží se v Google Forms a nejpozději na konci roku 2027 ho smažeme.</p>
  </div>
</section>''' if FORM_ID and FORM_ENTRY else ''
DATA = 'žádné peníze nevybíráme, e-mail si uložíme, jen když nám ho sami necháte,' if WAIT else 'žádné peníze ani údaje nevybíráme'

ORG = [
 ('childrens-relief-bethlehem', "Children's Relief Bethlehem", 'Děti v Betlémě', 'Provozuje Caritas Baby Hospital, dětskou nemocnici přímo v Betlémě. Ročně ošetří desítky tisíc dětí. Přispívá se převodem na účet uvedený na webu.', 'https://www.kinderhilfe-bethlehem.ch/en', 230),
 ('clovek-v-tisni', 'Člověk v tísni', 'Lidé na Ukrajině', 'Sbírka SOS Ukrajina opravuje domy poničené raketami, obnovuje vytápění a dodává palivo a deky.', 'https://www.clovekvtisni.cz/darujte/jednorazove?accountId=7', 165),
 ('lekari-bez-hranic', 'Lékaři bez hranic', 'Lidé v Palestině', 'Palestinští kolegové Lékařů bez hranic léčí v Gaze zraněné, starají se o podvyživené děti a operují.', 'https://www.darujme.cz/pomoc-palestina', 230),
 ('armada-spasy', 'Armáda spásy', 'Lidé bez domova', 'Nocleženka za 100 Kč zaplatí jednomu člověku noc v teple, polévku a možnost se umýt.', 'https://noclezenka.cz/', 105),
 ('skaut', 'Junák – český skaut', 'Ti, kdo světlo opravdu nosí', 'Betlémské světlo rozvážejí po Česku skauti a skautky. Jako patron je podpoříte pravidelným měsíčním darem.', 'https://www.skaut.cz/patroni-skautingu/', 200),
]
rows = ''.join(f'''
  <li><a href="{u}" target="_blank" rel="noopener"><span class="logo"><img src="assets/logo/{i}.png" alt="{n}" style="width:{w}px"></span><span class="what"><b>{h}</b><span>{t}</span></span><span class="btn small">Přispět<span class="vh"> – {n}, otevře se v novém okně</span></span></a></li>''' for i, n, h, t, u, w in ORG)
page('misto-sirek.html', 'Místo sirek – Betlémské sirky', 'Betlémské sirky zatím nemáme. Přispějte místo nich tam, kde to zahřeje.', f'''
<section class="reveal">
  <h1>Betlémské sirky zatím nemáme.</h1>
  <p class="lead" id="revealtext">Peníze, které jste za ně chtěli dát, ale můžou zahřát jinde. Vyberte si kde.</p>
  <ul>{rows}
  </ul>
  <p class="note">Betlémské sirky jsou vánoční žert. Nic neprodáváme, {DATA} a s uvedenými organizacemi nejsme nijak propojení. Tlačítko vás vezme rovnou na jejich web a celý dar jde jim.{' Obsah košíků počítáme anonymně, bez jmen a e-mailů, jen ze zvědavosti.' if COUNT else ''}</p>
</section>{WAIT}
''')
(HERE / 'assets/logo.svg').write_text(JAR.replace('<svg class="jar"', '<svg xmlns="http://www.w3.org/2000/svg"'), encoding='utf-8')
