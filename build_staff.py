from pathlib import Path
import re,runpy
p=Path(__file__).parent
index=p/'dist'/'index.html';s=index.read_text(encoding='utf-8')
section=(p/'staff-section.html').read_text(encoding='utf-8')
s=re.sub(r'<section class="staff-section section" id="staff">.*?</section>','',s,flags=re.S)
s=s.replace('</main>',section+'</main>')
footer='<footer class="logo-footer"><a href="#inicio" aria-label="Volver al inicio"><img class="brand-logo" src="logo.svg" alt="IK dorado"></a><p class="legal-line">Proyectos conceptuales con cifras de simulación; no constituyen una oferta.</p></footer>'
s=re.sub(r'<footer\b[^>]*>.*?</footer>',lambda m:footer,s,flags=re.S)
if 'staff.css' not in s and not re.search(r'staff\.[a-f0-9]{10}\.css',s):s=s.replace('</head>','<link rel="stylesheet" href="staff.css"></head>')
s=s.replace('<a class="nav-button" href="#vision">El proyecto</a>','<a class="nav-button" href="#staff">Nuestro staff</a>')
index.write_text(s,encoding='utf-8')
template=p/'detail-template.html';s=template.read_text(encoding='utf-8')
s=re.sub(r'<footer\b[^>]*>.*?</footer>',lambda m:footer.replace('href="#inicio"','href="index.html"'),s,flags=re.S)
if 'staff.css' not in s:s=s.replace('</head>','<link rel="stylesheet" href="staff.css"></head>')
template.write_text(s,encoding='utf-8')
runpy.run_path(str(p/'build_properties.py'))
