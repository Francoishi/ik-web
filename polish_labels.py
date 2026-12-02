from pathlib import Path
p=Path(__file__).parent
template=p/'detail-template.html'
s=template.read_text(encoding='utf-8')
s=s.replace('Ficha demostrativa IK','Proyecto de inversión IK')
s=s.replace('<b>Ficha demostrativa · sin inmueble real asociado.</b> Datos ficticios y fotografías de inspiración de distintos alojamientos. No es una oferta de venta ni de inversión.','<b>Proyecto de inversión con números aproximados.</b> Concepto sin inmueble real asociado. Fotografías de referencia y cifras de simulación; no constituye una oferta disponible.')
s=s.replace('SIMULACIÓN · CIFRAS FICTICIAS','ESCENARIO DE SIMULACIÓN')
s=s.replace('Catálogo demostrativo · Imágenes de referencia de Unsplash.','Proyectos conceptuales · Imágenes de referencia de Unsplash.')
s=s.replace('<section class="detail-block wellbeing-block">','<section class="detail-block wellbeing-block" id="bienestar">')
s=s.replace('<aside class="finance-panel">','<aside class="finance-panel" id="numeros">')
s=s.replace('<section class="detail-gallery" aria-label="Galería de inspiración">','<nav class="detail-jumps" aria-label="Contenido de la ficha"><a href="#galeria">Fotos</a><a href="#bienestar">Experiencia y bienestar</a><a href="#numeros">Simulación financiera</a></nav><section class="detail-gallery" id="galeria" aria-label="Galería de inspiración">')
template.write_text(s,encoding='utf-8')
builder=p/'build_properties.py'
s=builder.read_text(encoding='utf-8')
s=s.replace('Abrir ficha demostrativa:','Abrir proyecto conceptual:')
s=s.replace('EJEMPLO · NO DISPONIBLE','PROYECTO CONCEPTUAL')
s=s.replace('<b>Catálogo demostrativo.</b> No hay inmuebles reales asociados ni ofertas disponibles. Superficies, capacidades y cifras son supuestos ficticios para probar el diseño y el simulador.','<b>Proyectos de inversión con números aproximados.</b> Conceptos sin inmuebles reales asociados. Superficies, capacidades y cifras son supuestos de simulación; fotografías de referencia. No hay ofertas disponibles.')
builder.write_text(s,encoding='utf-8')
