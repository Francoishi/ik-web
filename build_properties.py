import json,pathlib,html,re
p=pathlib.Path(__file__).parent
props=json.loads((p/'properties-data.json').read_text(encoding='utf-8'))
esc=html.escape
def money(x):return 'US$ '+f'{x:,.0f}'.replace(',','.')
def number(x):return f'{x:,}'.replace(',','.')
cards=[]
for d in props:
    y=d['units']*d['rate']*365*d['occupancy']/100*(1-(d['expenses']+d['reserve'])/100)/d['investment']*100
    href=f"propiedad-{d['id']}.html"
    cards.append(f'''<article class="property-card listing-card"><a class="property-photo" href="{href}" aria-label="Abrir proyecto conceptual: {esc(d['name'])}"><img src="images/{d['photos'][0][0]}" width="1400" height="933" loading="lazy" alt="{esc(d['photos'][0][1])}"><span class="photo-label">PROYECTO CONCEPTUAL</span><span class="property-category">{esc(d['category'])}</span></a><div class="property-content"><h3><a href="{href}">{esc(d['name'])}</a></h3><p class="listing-location">{esc(d['country'])} · destino propuesto<br><small>Ciudad por confirmar</small></p><p>{esc(d['subtitle'])}</p><div class="listing-specs"><span><strong>{number(d['built'])} m²</strong>construidos</span><span><strong>{d['capacity']} personas</strong>capacidad</span><span><strong>{d['units']} {d['unitName']}</strong>alojamiento</span></div><div class="listing-finance"><div><strong>{y:.1f}%</strong><span>Resultado operativo anual / inversión</span></div><div><span>Inversión del ejemplo</span><b>{money(d['investment'])}</b></div></div><a class="listing-button" href="{href}">Ver ficha y simulación</a></div></article>''')
gallery='''<section class="properties section" id="propiedades"><div class="section-heading"><div><p class="eyebrow">ALOJAMIENTO · INMUEBLE · PROYECCIÓN</p><h2>Elegí un concepto.<br>Explorá su potencial.</h2></div><p>Entrá en cada ficha para recorrer fotos de inspiración, distribución, capacidad y una simulación de explotación turística.</p></div><div class="property-grid">'''+''.join(cards)+'''</div></section>'''
index=p/'dist'/'index.html';s=index.read_text(encoding='utf-8-sig');s=re.sub(r'<section class="properties section" id="propiedades">.*?</section>',lambda m:gallery,s,flags=re.S)
if 'details.css' not in s:s=s.replace('<link rel="stylesheet" href="properties.css">','<link rel="stylesheet" href="properties.css"><link rel="stylesheet" href="details.css">')
index.write_text(s,encoding='utf-8')
template=(p/'detail-template.html').read_text(encoding='utf-8')
for d in props:(p/'dist'/f"propiedad-{d['id']}.html").write_text(template.replace('__TITLE__',esc(d['name'])).replace('__DATA__',json.dumps(d,ensure_ascii=False)),encoding='utf-8')
import runpy
runpy.run_path(str(p/'version_assets.py'))
