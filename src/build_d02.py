import json, csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import *

OUT = '/root/biomixa/freebies/gh/out/colostrum-composition'
os.makedirs(OUT + '/data', exist_ok=True)
P21 = ('Playford & Weiser 2021, Nutrients 13(1):265, Table 1', 'https://pubmed.ncbi.nlm.nih.gov/33477653/', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7831509/')
R26 = ('Riaz et al. 2026, Food Sci Anim Resour 46, Table 1', 'https://pubmed.ncbi.nlm.nih.gov/41925999/', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13047012/')
S24 = ('Silva et al. 2024, Animals 14(7):1130, Table 6', 'https://pubmed.ncbi.nlm.nih.gov/38612369/', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11010951/')
GI98 = ('Ginjala & Pakkanen 1998, J Immunoassay', 'https://pubmed.ncbi.nlm.nih.gov/9682131/', '')
PA98 = ('Pakkanen 1998, J Immunoassay', 'https://pubmed.ncbi.nlm.nih.gov/9530609/', '')

T1 = [  # group, component, unit, colostrum, mature milk
 ('Macronutrients', 'Total solids', '%', '24–28', '12.9'), ('Macronutrients', 'Fat', '%', '6–7', '3.6–4.0'),
 ('Macronutrients', 'Protein', '%', '14–16', '3.1–3.2'), ('Macronutrients', 'Casein', '%', '4.8', '2.5–2.6'),
 ('Macronutrients', 'Albumin', '%', '6.0', '0.4–0.5'), ('Macronutrients', 'Total immunoglobulin', 'mg/mL', '42–90', '0.4–0.9'),
 ('Macronutrients', 'Lactose', '%', '2–3', '4.7–5.0'),
 ('Minerals', 'Calcium', 'g/kg', '2.6–4.7', '1.2–1.3'), ('Minerals', 'Phosphorus', 'g/kg', '4.5', '0.9–1.2'),
 ('Minerals', 'Potassium', 'g/kg', '1.4–2.8', '1.5–1.7'), ('Minerals', 'Sodium', 'g/kg', '0.7–1.1', '0.4'),
 ('Minerals', 'Magnesium', 'g/kg', '0.4–0.7', '0.1'), ('Minerals', 'Zinc', 'mg/kg', '11.6–38.1', '3.0–6.0'),
 ('Vitamins', 'Thiamin (B1)', 'µg/mL', '0.58–0.90', '0.4–0.5'), ('Vitamins', 'Riboflavin (B2)', 'µg/mL', '4.55–4.83', '1.5–1.7'),
 ('Vitamins', 'Niacin (B3)', 'µg/mL', '0.34–0.96', '0.8–0.9'), ('Vitamins', 'Cobalamin (B12)', 'µg/mL', '0.05–0.60', '0.004–0.006'),
 ('Vitamins', 'Vitamin A', 'µg/100 mL', '25', '34'), ('Vitamins', 'Vitamin D', 'IU/g fat', '0.89–1.81', '0.41'),
 ('Vitamins', 'Tocopherol (E)', 'µg/g', '2.92–5.63', '0.06'),
 ('Immunoglobulins', 'IgG1', 'g/L', '34.0–87.0', '0.31–0.40'), ('Immunoglobulins', 'IgG2', 'g/L', '1.6–6.0', '0.03–0.08'),
 ('Immunoglobulins', 'IgA', 'g/L', '3.2–6.2', '0.04–0.06'), ('Immunoglobulins', 'IgM', 'g/L', '3.7–6.1', '0.03–0.06'),
 ('Antimicrobial proteins', 'Lactoferrin', 'g/L', '1.5–5', '0.02–0.75'), ('Antimicrobial proteins', 'Lactoperoxidase', 'mg/L', '11–45', '13–30'),
 ('Antimicrobial proteins', 'Lysozyme', 'mg/L', '0.14–0.7', '0.07–0.6'),
]
T2 = [  # hours, IgG, IgA, IgM (mg/mL), protein, casein, fat, lactose (%)
 (0, 64.4, 13.1, 8.4, 16.8, 4.1, 6.7, 2.9), (6, 59.9, 11.4, 7.3, 11.7, 3.5, 6.1, 3.5), (12, 34.7, 9.3, 4.8, 6.3, 3.1, 4.4, 3.9),
 (24, 10.3, 5.0, 3.5, 5.5, 2.9, 4.1, 4.1), (48, 5.7, 3.8, 2.7, 4.8, 2.8, 3.9, 4.2), (72, 3.1, 4.1, 3.1, None, None, None, None)]
T3 = [('IGF-1', 'ng/mL', '248–1,850', '27.0–101', GI98), ('TGF-β1', 'ng/mL', '12.4–42.6', '0.80–3.49', GI98), ('TGF-β2 (activated)', 'ng/mL', '150–1,150', '12–71', PA98)]
T4 = [('3′-Sialyllactose (3′SL)', '341–867', '42–114'), ('6′-Sialyllactose (6′SL)', '103–243', '17–89'), ('6′-Sialyllactosamine (6′SLN)', '117–239', '11–170'), ('Disialyllactose (DSL)', '84–520', '4–38')]

with open(OUT + '/data/colostrum-vs-mature-milk.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['group', 'component', 'unit', 'bovine_colostrum', 'mature_milk', 'source']); [w.writerow(list(r) + [P21[0]]) for r in T1]
with open(OUT + '/data/colostrum-by-hour.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['hours_after_calving', 'IgG_mg_per_mL', 'IgA_mg_per_mL', 'IgM_mg_per_mL', 'protein_pct', 'casein_pct', 'fat_pct', 'lactose_pct', 'source'])
    [w.writerow(['' if v is None else v for v in r] + [R26[0]]) for r in T2]
with open(OUT + '/data/growth-factors-by-milking.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['factor', 'unit', 'first_milking', 'fifth_milking', 'source']); [w.writerow([a, b, c, d, s[0]]) for a, b, c, d, s in T3]
with open(OUT + '/data/oligosaccharides.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['oligosaccharide', 'raw_colostrum_mg_per_L', 'mature_milk_mg_per_L', 'source']); [w.writerow(list(r) + [S24[0]]) for r in T4]
json.dump({'name': 'Bovine colostrum vs mature milk composition', 'publisher': 'BIOMIXA', 'license': 'CC-BY-4.0',
           'tables': {'colostrum_vs_mature_milk': [dict(zip(['group', 'component', 'unit', 'bovine_colostrum', 'mature_milk'], r)) for r in T1],
                      'by_hour': [dict(zip(['hours', 'IgG_mg_mL', 'IgA_mg_mL', 'IgM_mg_mL', 'protein_pct', 'casein_pct', 'fat_pct', 'lactose_pct'], r)) for r in T2],
                      'growth_factors_by_milking': [dict(zip(['factor', 'unit', 'first_milking', 'fifth_milking'], r[:4])) for r in T3],
                      'oligosaccharides_mg_L': [dict(zip(['oligosaccharide', 'raw_colostrum', 'mature_milk'], r)) for r in T4]},
           'sources': [P21, R26, GI98, PA98, S24]}, open(OUT + '/data/colostrum-composition.json', 'w'), indent=1, ensure_ascii=False)

def cite(s): return f'<a href="{s[1]}">{esc(s[0])}</a>' + (f' · <a href="{s[2]}">free full text</a>' if s[2] else '')

rows1, g0 = [], None
for g, c, u, a, b in T1:
    if g != g0:
        rows1.append(f'<tr><th colspan="4" scope="rowgroup" style="background:var(--cream)">{esc(g)}</th></tr>'); g0 = g
    rows1.append(f'<tr><td>{esc(c)}</td><td>{esc(u)}</td><td class="num"><b>{a}</b></td><td class="num">{b}</td></tr>')
rows2 = ''.join('<tr>' + ''.join(f'<td class="num">{"—" if v is None else v}</td>' for v in r) + '</tr>' for r in T2)
rows3 = ''.join(f'<tr><td>{a}</td><td>{b}</td><td class="num"><b>{c}</b></td><td class="num">{d}</td><td>{cite(s)}</td></tr>' for a, b, c, d, s in T3)
rows4 = ''.join(f'<tr><td>{a}</td><td class="num"><b>{b}</b></td><td class="num">{c}</td></tr>' for a, b, c in T4)

# line chart IgG by hour (single series)
W, H, L, R, T, Bm = 640, 300, 48, 20, 20, 40
xs = lambda h: L + (W - L - R) * h / 72
ys = lambda v: T + (H - T - Bm) * (1 - v / 70)
pts = [(xs(r[0]), ys(r[1]), r[0], r[1]) for r in T2]
grid = ''.join(f'<line x1="{L}" x2="{W-R}" y1="{ys(v):.1f}" y2="{ys(v):.1f}" stroke="var(--line)" stroke-width="1"/><text x="{L-8}" y="{ys(v)+4:.1f}" text-anchor="end" font-size="12" fill="var(--muted)">{v}</text>' for v in (0, 20, 40, 60))
xt = ''.join(f'<text x="{xs(h):.1f}" y="{H-Bm+20}" text-anchor="middle" font-size="12" fill="var(--muted)">{h} h</text>' for h, *_ in T2)
path = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y, *_ in pts)
dots = ''.join(f'<g class="pt" data-tip="{h} h after calving: IgG {v} mg/mL"><circle cx="{x:.1f}" cy="{y:.1f}" r="16" fill="transparent"/><circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="var(--accent)" stroke="var(--surface)" stroke-width="2"/></g>' for x, y, h, v in pts)
labels = f'<text x="{pts[0][0]+10:.1f}" y="{pts[0][1]-8:.1f}" font-size="12.5" fill="var(--ink)">64.4 at calving</text><text x="{pts[3][0]+10:.1f}" y="{pts[3][1]-10:.1f}" font-size="12.5" fill="var(--ink)">10.3 at 24 h</text>'
svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="ct cd"><title id="ct">IgG in bovine colostrum by hours after calving</title>'
       f'<desc id="cd">IgG falls from 64.4 mg/mL at calving to 59.9 at 6 hours, 34.7 at 12 hours, 10.3 at 24 hours, 5.7 at 48 hours and 3.1 at 72 hours.</desc>'
       f'{grid}<text x="{L}" y="12" font-size="12" fill="var(--muted)">IgG, mg/mL</text>{xt}<path d="{path}" fill="none" stroke="var(--accent)" stroke-width="2" stroke-linejoin="round"/>{dots}{labels}</svg>')

body = f'''
<div class="band"><p><b>The short version.</b> Compared with regular milk, bovine colostrum has about four to five times the protein, roughly 100 times the immunoglobulins and about half the lactose — and most of that difference fades within the first one to two days after calving.</p></div>

<h2>IgG falls fast after calving</h2>
<p class="prose">Immunoglobulin G is the antibody most colostrum labels report. In the time-course data below it drops by about 40% between 6 and 12 hours, and by 24 hours is down to roughly one-sixth of the level at calving. That is why the timing of collection is a fair question to ask any colostrum maker — <a href="https://biomixa.com/">BIOMIXA</a> collects within the first 6 hours.</p>
<figure class="chart" id="chart">{svg}<div class="tip" id="tip" role="status"></div>
<figcaption class="note">Source: {cite(R26)}. Hover or tap a point for the value; the table below has every number.</figcaption></figure>

<h3>Composition by hours after calving</h3>
<div class="tbl"><table data-sortable><thead><tr><th data-type="num" aria-sort="ascending"><button>Hours</button></th><th data-type="num"><button>IgG, mg/mL</button></th><th data-type="num"><button>IgA, mg/mL</button></th><th data-type="num"><button>IgM, mg/mL</button></th><th data-type="num"><button>Protein %</button></th><th data-type="num"><button>Casein %</button></th><th data-type="num"><button>Fat %</button></th><th data-type="num"><button>Lactose %</button></th></tr></thead><tbody>{rows2}</tbody></table></div>
<p class="note">Source: {cite(R26)}. “—” = not reported. <a href="data/colostrum-by-hour.csv">Download CSV</a>.</p>

<h2>Bovine colostrum vs mature milk</h2>
<div class="tbl"><table><thead><tr><th>Component</th><th>Unit</th><th>Bovine colostrum</th><th>Mature milk</th></tr></thead><tbody>{''.join(rows1)}</tbody></table></div>
<p class="note">Source: {cite(P21)}. Ranges reflect differences between cows, breeds and studies. <a href="data/colostrum-vs-mature-milk.csv">Download CSV</a>.</p>

<h2>Growth factors: first vs fifth milking</h2>
<div class="tbl"><table><thead><tr><th>Factor</th><th>Unit</th><th>First milking</th><th>Fifth milking</th><th>Source</th></tr></thead><tbody>{rows3}</tbody></table></div>
<p class="note">In both studies the growth factors fell in step with total protein. More than 90% of TGF-β2 in colostrum is in an inactive (latent) form; the values shown are after acid activation. <a href="data/growth-factors-by-milking.csv">Download CSV</a>.</p>

<h2>Oligosaccharides</h2>
<div class="tbl"><table><thead><tr><th>Oligosaccharide</th><th>Raw colostrum, mg/L</th><th>Mature milk, mg/L</th></tr></thead><tbody>{rows4}</tbody></table></div>
<p class="note">Source: {cite(S24)}. <a href="data/oligosaccharides.csv">Download CSV</a>.</p>

<section class="prose">
<h2>Reading these numbers</h2>
<p>All values describe <b>liquid</b> colostrum and milk straight from the cow. A dried powder is a different thing: once the water is gone, nutrients are concentrated, and processing (pasteurization, defatting, drying) can change them. That is why supplement labels state IgG as a percentage of the powder instead of mg/mL — the guide to <a href="{BLOG}reading-a-colostrum-label">reading a colostrum label</a> explains how to compare the two. Terms used on this page are defined in the <a href="https://biomixa.github.io/colostrum-glossary/">Colostrum Glossary</a>, and the human studies are listed in the <a href="https://biomixa.github.io/colostrum-research-index/">Research Index</a>.</p>
<p>Composition varies a lot. A 2024 review that pooled studies from the U.S., Europe, India and Iran found average total solids from about 21% to 28% and average protein from about 13% to 24%, depending on breed, region and test method (<a href="{S24[2]}">Silva et al. 2024, Table 1</a>).</p>
<h2>Reuse</h2>
<p>Tables compiled by BIOMIXA from the cited papers and released under CC BY 4.0. Please cite the original papers alongside this page. Files: <a href="data/colostrum-composition.json">all tables as JSON</a>. Source on <a href="{ORG}/colostrum-composition">GitHub</a>.</p>
</section>'''
script = SORT_JS + r'''<script>(function(){var c=document.getElementById('chart'),tip=document.getElementById('tip');
c.querySelectorAll('.pt').forEach(function(g){function show(){var r=c.getBoundingClientRect(),b=g.getBoundingClientRect();tip.textContent=g.dataset.tip;tip.style.left=Math.min(b.left-r.left+b.width/2+10,r.width-tip.offsetWidth-8)+'px';tip.style.top=(b.top-r.top-30)+'px';tip.style.opacity=1}
g.addEventListener('mouseenter',show);g.addEventListener('click',show);g.addEventListener('mouseleave',function(){tip.style.opacity=0})})})();</script>'''
ld = {'@context': 'https://schema.org', '@type': 'Dataset', 'name': 'Bovine colostrum vs mature milk: composition tables',
      'description': 'Published values for protein, fat, lactose, minerals, vitamins, immunoglobulins, growth factors and oligosaccharides in bovine colostrum and mature milk, plus IgG by hours after calving.',
      'url': 'https://biomixa.github.io/colostrum-composition/', 'license': 'https://creativecommons.org/licenses/by/4.0/',
      'creator': {'@type': 'Organization', 'name': 'BIOMIXA', 'url': 'https://biomixa.com/'}, 'isAccessibleForFree': True,
      'citation': [P21[1], R26[1], GI98[1], PA98[1], S24[1]],
      'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'application/json', 'contentUrl': 'https://biomixa.github.io/colostrum-composition/data/colostrum-composition.json'}]}
open(OUT + '/index.html', 'w').write(page(
    title='Colostrum vs Mature Milk — Composition by the Hour (data)',
    desc='How bovine colostrum differs from regular milk: protein, fat, lactose, minerals, vitamins, IgG, IgA, IgM, IGF-1, TGF-β and oligosaccharides, with IgG by hours after calving. Sourced tables, CSV and JSON.',
    path='colostrum-composition/', h1='Bovine Colostrum vs Mature Milk', eyebrow='Open data · composition',
    lede='What is actually in the first milk, how it compares with regular cow’s milk, and how quickly it changes in the hours after calving — every number from a published paper.',
    pills='<a class="pill" href="data/colostrum-composition.json">All tables (JSON)</a><a class="pill" href="data/colostrum-vs-mature-milk.csv">CSV</a><span class="pill">5 sources</span><span class="pill">CC BY 4.0</span>',
    body=body, jsonld=ld, script=script))
open(OUT + '/README.md', 'w').write(f'''# Bovine Colostrum vs Mature Milk — composition data

Published values for bovine colostrum and mature cow’s milk, compiled into tidy CSV/JSON tables.

**View:** https://biomixa.github.io/colostrum-composition/

| File | Contents | Source |
|---|---|---|
| `data/colostrum-vs-mature-milk.csv` | 27 components: solids, fat, protein, lactose, minerals, vitamins, IgG1/IgG2/IgA/IgM, lactoferrin, lactoperoxidase, lysozyme | Playford & Weiser 2021, *Nutrients* 13:265 (PMID 33477653) |
| `data/colostrum-by-hour.csv` | IgG, IgA, IgM, protein, casein, fat, lactose at 0–72 h after calving | Riaz et al. 2026, *Food Sci Anim Resour* (PMID 41925999) |
| `data/growth-factors-by-milking.csv` | IGF-1, TGF-β1, TGF-β2 at first vs fifth milking | Ginjala & Pakkanen 1998 (PMID 9682131); Pakkanen 1998 (PMID 9530609) |
| `data/oligosaccharides.csv` | Sialylated oligosaccharides, colostrum vs milk | Silva et al. 2024, *Animals* 14:1130 (PMID 38612369) |
| `data/colostrum-composition.json` | All of the above | |

Values are for liquid colostrum/milk, not dried supplements.

## License

Compilation © BIOMIXA, CC BY 4.0. Please cite the original papers too.

Maintained by [BIOMIXA](https://biomixa.com/). More: [what bovine colostrum is](https://biomixa.com/blogs/news/what-is-bovine-colostrum).

*{FDA}*
''')
print('ok')
