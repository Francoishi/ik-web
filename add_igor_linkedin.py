from pathlib import Path
from html.parser import HTMLParser
import re,runpy
p=Path(__file__).parent
file=p/'staff-section.html';s=file.read_text(encoding='utf-8')
url='https://www.linkedin.com/in/igor-karaba-796a8b453/'
link='<a class="staff-linkedin" href="'+url+'" target="_blank" rel="noopener noreferrer" aria-label="Abrir perfil de LinkedIn de Igor Karaba"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.124 2.062 2.062 0 0 1 0 4.124zM7.119 20.452H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg><span>Igor Karaba</span></a>'
if 'class="staff-linkedin"' not in s:
    anchor='<small>+421 944 772 104</small>'
    assert s.count(anchor)==1
    s=s.replace(anchor,anchor+link)
file.write_text(s,encoding='utf-8')
runpy.run_path(str(p/'build_staff.py'))
class CheckLink(HTMLParser):
    def __init__(self):super().__init__();self.matches=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='a' and attrs.get('class')=='staff-linkedin':self.matches.append(attrs)
parser=CheckLink();parser.feed((p/'dist/index.html').read_text(encoding='utf-8'))
assert len(parser.matches)==1
assert parser.matches[0]['href']==url and parser.matches[0]['target']=='_blank'
assert 'noopener' in parser.matches[0]['rel']
print('LinkedIn de Igor agregado y verificado')
