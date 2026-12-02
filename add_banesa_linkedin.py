from pathlib import Path
from html.parser import HTMLParser
import re,runpy
p=Path(__file__).parent
file=p/'staff-section.html';s=file.read_text(encoding='utf-8')
url='https://www.linkedin.com/in/banesa-sanchez-24ba50453/'
if url not in s:
    original=re.search(r'<a class="staff-linkedin".*?</a>',s,re.S).group()
    link=original.replace('https://www.linkedin.com/in/igor-karaba-796a8b453/',url).replace('Igor Karaba','Dayenny Banesa')
    marker='<small>+53 54345943</small>'
    assert s.count(marker)==1
    s=s.replace(marker,marker+link)
file.write_text(s,encoding='utf-8')
runpy.run_path(str(p/'build_staff.py'))
class CheckLinks(HTMLParser):
    def __init__(self):super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='a' and a.get('class')=='staff-linkedin':self.links.append(a)
check=CheckLinks();check.feed((p/'dist/index.html').read_text(encoding='utf-8'))
assert len(check.links)==3
assert {x['href'] for x in check.links}=={url,'https://www.linkedin.com/in/franco-nu%C3%B1ez-3323561a3/','https://www.linkedin.com/in/igor-karaba-796a8b453/'}
assert all(x['target']=='_blank' and 'noopener' in x['rel'] for x in check.links)
print('Tres perfiles de LinkedIn verificados en sus tarjetas')
