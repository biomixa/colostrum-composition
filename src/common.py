"""Общий шаблон страниц BIOMIXA на GitHub Pages."""
import html, json

SITE = 'https://biomixa.com/'
BLOG = 'https://biomixa.com/blogs/news/'
ORG = 'https://github.com/biomixa'
HUB = 'https://biomixa.github.io/'
FAVICON = open('/root/biomixa/theme-live/assets/favicon.svg').read()

FDA = ('These statements have not been evaluated by the Food and Drug Administration. This product is not intended to '
       'diagnose, treat, cure, or prevent any disease. Not medical advice — talk to your doctor, especially if pregnant, '
       'nursing, or allergic to dairy.')

CSS = r"""
:root{--bg:#f7f3ea;--surface:#fffdf8;--ink:#1d2a22;--muted:#5b6a60;--line:#e2dccd;--accent:#24513a;--accent-2:#b8860b;--cream:#f1e6c8;
--r:10px;--max:1180px;--font:"Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;--serif:"Fraunces",Georgia,serif}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#141a16;--surface:#1b231e;--ink:#ece8dd;--muted:#a3ae a6;--line:#2c3830;--accent:#8fc4a5;--accent-2:#e0b860;--cream:#2a2a1f}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 var(--font)}
a{color:var(--accent);text-underline-offset:3px}a:hover{text-decoration-thickness:2px}
a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid var(--accent-2);outline-offset:2px;border-radius:4px}
.skip{position:absolute;left:-999px}.skip:focus{left:16px;top:8px;background:var(--surface);padding:8px 12px;z-index:9}
.wrap{max-width:var(--max);margin:0 auto;padding:0 20px}
header.top{border-bottom:1px solid var(--line);background:var(--surface)}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:64px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;font:600 18px/1 var(--serif);color:var(--ink);text-decoration:none;letter-spacing:.02em}
.brand svg{width:30px;height:30px}
nav.main{display:flex;gap:18px;flex-wrap:wrap;font-size:15px}nav.main a{color:var(--ink);text-decoration:none}nav.main a:hover{color:var(--accent);text-decoration:underline}
.hero{padding:56px 0 28px}
.eyebrow{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--accent-2);font-weight:600;margin:0 0 10px}
h1{font:600 clamp(32px,5vw,52px)/1.08 var(--serif);margin:0 0 16px;letter-spacing:-.01em;max-width:20ch}
h2{font:600 clamp(22px,3vw,30px)/1.2 var(--serif);margin:48px 0 12px}
h3{font:600 18px/1.3 var(--font);margin:24px 0 6px}
.lede{font-size:19px;color:var(--muted);max-width:68ch;margin:0}
.meta{display:flex;gap:10px;flex-wrap:wrap;margin:22px 0 0}
.pill{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);background:var(--surface);border-radius:999px;padding:6px 14px;font-size:14px;color:var(--ink);text-decoration:none}
a.pill:hover{border-color:var(--accent)}
.btn{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:8px;background:var(--accent);color:var(--surface);font-weight:600;text-decoration:none}
.btn:hover{filter:brightness(1.08)}
.prose{max-width:72ch}.prose p,.prose li{color:var(--ink)}
.band{background:var(--cream);border-radius:var(--r);padding:22px 24px;margin:28px 0}
.band p{margin:0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px;margin:20px 0}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:20px;display:flex;flex-direction:column;gap:8px;min-width:0}
.card h3{margin:0}.card p{margin:0;color:var(--muted);font-size:15px}.card .go{margin-top:auto;font-weight:600}
.controls{display:flex;gap:12px;flex-wrap:wrap;align-items:end;margin:18px 0}
.controls label{display:flex;flex-direction:column;font-size:13px;color:var(--muted);gap:4px}
.controls input,.controls select{font:inherit;font-size:15px;padding:9px 12px;min-height:44px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink);min-width:0}
.controls input[type=search]{width:min(380px,100%)}
.count{font-size:14px;color:var(--muted);margin-left:auto}
.tbl{overflow-x:auto;border:1px solid var(--line);border-radius:var(--r);background:var(--surface)}
table{border-collapse:collapse;width:100%;font-size:14.5px}
th,td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
thead th{position:sticky;top:0;background:var(--surface);font-weight:600;white-space:nowrap}
th button{all:unset;cursor:pointer;display:inline-flex;gap:4px;align-items:center}
th button::after{content:"↕";color:var(--muted);font-size:12px}
th[aria-sort=ascending] button::after{content:"↑";color:var(--accent)}th[aria-sort=descending] button::after{content:"↓";color:var(--accent)}
tbody tr:hover{background:var(--bg)}
td.num{font-variant-numeric:tabular-nums;white-space:nowrap}
.tag{display:inline-block;font-size:12.5px;padding:2px 8px;border-radius:999px;background:var(--cream);white-space:nowrap}
dl.gloss{margin:0}
.term{border-top:1px solid var(--line);padding:22px 0;display:grid;grid-template-columns:minmax(180px,260px) 1fr;gap:6px 32px}
.term dt{font:600 19px/1.3 var(--serif)}.term dt .cat{display:block;font:500 12px/1.6 var(--font);letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-top:4px}
.term dd{margin:0}.term dd p{margin:0 0 8px}.term .src{font-size:13.5px;color:var(--muted)}
.az{display:flex;flex-wrap:wrap;gap:6px;margin:16px 0}.az a{min-width:36px;min-height:36px;display:inline-flex;align-items:center;justify-content:center;border:1px solid var(--line);border-radius:8px;text-decoration:none;background:var(--surface)}
.chart{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:16px;position:relative}
.chart svg{width:100%;height:auto;display:block}
.tip{position:absolute;pointer-events:none;background:var(--ink);color:var(--bg);font-size:13px;padding:6px 10px;border-radius:6px;opacity:0;transition:opacity .12s;white-space:nowrap}
.note{font-size:14px;color:var(--muted)}
footer.foot{margin-top:72px;border-top:1px solid var(--line);background:var(--surface);padding:36px 0 44px;font-size:14.5px}
footer.foot .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:24px}
footer.foot h2{font:600 15px/1.3 var(--font);margin:0 0 10px}
footer.foot ul{list-style:none;margin:0;padding:0}footer.foot li{margin:6px 0}
.disc{font-size:13px;color:var(--muted);margin-top:28px;max-width:90ch}
@media (max-width:640px){nav.main{gap:4px 14px;font-size:14px}header.top .wrap{padding-top:10px;padding-bottom:10px}.term{grid-template-columns:1fr}.hero{padding:36px 0 16px}.count{margin-left:0}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
""".replace('#a3ae a6', '#a3aea6')

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">')

PROJECTS = [
    ('Colostrum Research Index', 'https://biomixa.github.io/colostrum-research-index/', 'Human studies of bovine colostrum indexed from PubMed — CSV, JSON and a sortable table.'),
    ('Colostrum Glossary', 'https://biomixa.github.io/colostrum-glossary/', 'Plain-English definitions of IgG, lactoferrin, PRPs, IGF-1, Brix and more, each with a source.'),
    ('Colostrum vs Mature Milk', 'https://biomixa.github.io/colostrum-composition/', 'How the first milk differs from regular milk, hour by hour, with published numbers.'),
]


def esc(s):
    return html.escape(str(s), quote=True)


def page(*, title, desc, path, body, h1, eyebrow, lede, pills='', extra_head='', jsonld=None, script=''):
    url = HUB + path
    ld = ''
    if jsonld:
        ld = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + '</script>'
    fav = 'data:image/svg+xml,' + FAVICON.replace('#', '%23').replace('"', "'")
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<meta name="author" content="BIOMIXA">
<link rel="icon" href="{fav}">
{FONTS}
<style>{CSS}</style>
{extra_head}{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="{SITE}">{FAVICON}<span>BIOMIXA</span></a>
<nav class="main" aria-label="Main">
<a href="{HUB}">Open colostrum resources</a>
<a href="{BLOG}what-is-bovine-colostrum">What is bovine colostrum?</a>
<a href="{BLOG}">BIOMIXA blog</a>
<a href="{ORG}">GitHub</a>
</nav></div></header>
<main id="main" class="wrap">
<section class="hero">
<p class="eyebrow">{esc(eyebrow)}</p>
<h1>{esc(h1)}</h1>
<p class="lede">{lede}</p>
<div class="meta">{pills}</div>
</section>
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="cols">
<div><h2>About this resource</h2><p>Made and maintained by <a href="{SITE}">BIOMIXA</a>, a small company in Irvine, California that makes grass-fed bovine colostrum powder from colostrum collected within the first six hours after calving. Data is free to reuse under CC BY 4.0 — please credit “BIOMIXA” and link back.</p></div>
<div><h2>Read next</h2><ul>
<li><a href="{BLOG}what-is-bovine-colostrum">What bovine colostrum is</a></li>
<li><a href="{BLOG}reading-a-colostrum-label">How to read a colostrum label</a></li>
<li><a href="{BLOG}third-party-testing">Why third-party testing matters</a></li>
<li><a href="{BLOG}how-much-colostrum-per-day">How much colostrum per day</a></li>
</ul></div>
<div><h2>More free resources</h2><ul>
{''.join(f'<li><a href="{u}">{esc(n)}</a></li>' for n, u, _ in PROJECTS)}
<li><a href="{ORG}">Source on GitHub</a></li>
</ul></div>
</div>
<p class="disc">{FDA}</p>
<p class="disc">© 2026 BIOMIXA · <a href="{SITE}">biomixa.com</a></p>
</div></footer>
{script}
</body>
</html>
'''


SORT_JS = r"""<script>
(function(){
document.querySelectorAll('table[data-sortable]').forEach(function(t){
 var ths=t.querySelectorAll('thead th');
 ths.forEach(function(th,i){var b=th.querySelector('button');if(!b)return;b.addEventListener('click',function(){
  var asc=th.getAttribute('aria-sort')!=='ascending';ths.forEach(function(x){x.removeAttribute('aria-sort')});th.setAttribute('aria-sort',asc?'ascending':'descending');
  var tb=t.tBodies[0],rows=[].slice.call(tb.rows);var num=th.dataset.type==='num';
  rows.sort(function(a,b){var x=a.cells[i].dataset.v||a.cells[i].textContent.trim(),y=b.cells[i].dataset.v||b.cells[i].textContent.trim();
   if(num){x=parseFloat(x);y=parseFloat(y);if(isNaN(x))x=-1;if(isNaN(y))y=-1;return asc?x-y:y-x}return asc?x.localeCompare(y):y.localeCompare(x)});
  rows.forEach(function(r){tb.appendChild(r)})})});
});
})();
</script>"""
