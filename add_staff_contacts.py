from pathlib import Path
import re,json
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics import renderSVG
p=Path(__file__).parent
contacts=[('igor','Igor Karaba','421944772104','+421 944 772 104'),('banesa','Dayenny Banesa','5354345943','+53 54345943'),('franco','Franco Núñez','5493541225623','+54 9 3541 225623')]
folder=p/'dist'/'images'/'staff';folder.mkdir(parents=True,exist_ok=True)
section=(p/'staff-section.html').read_text(encoding='utf-8')
cards=re.findall(r'<article class="staff-card">.*?</article>',section,re.S)
assert len(cards)==3
for card,(id,name,number,display) in zip(cards,contacts):
    url='https://wa.me/'+number
    widget=QrCodeWidget(url,barLevel='M',barBorder=4)
    x1,y1,x2,y2=widget.getBounds()
    width,height=x2-x1,y2-y1
    drawing=Drawing(320,320,transform=[320/width,0,0,320/height,0,0]);drawing.add(widget)
    renderSVG.drawToFile(drawing,str(folder/f'whatsapp-{id}.svg'))
    clean=re.sub(r'<div class="staff-contact">.*?</div>','',card,flags=re.S)
    contact=f'<div class="staff-contact"><a class="staff-qr" href="{url}" target="_blank" rel="noopener noreferrer" aria-label="Contactar a {name} por WhatsApp"><img src="images/staff/whatsapp-{id}.svg" alt="QR para abrir el WhatsApp de {name}" width="100" height="100" loading="lazy"></a><div class="staff-contact-copy"><span>CONVERSEMOS / LET’S TALK</span><a href="{url}" target="_blank" rel="noopener noreferrer">WhatsApp</a><small>{display}</small><p>Escaneá o tocá el QR<br><span lang="en">Scan or tap the QR</span></p></div></div>'
    new=clean.replace('</article>',contact+'</article>')
    section=section.replace(card,new)
section=section.replace('images/staff/banesa.png','images/staff/banesa-v2.png').replace('images/staff/franco.png','images/staff/franco-v2.png')
(p/'staff-section.html').write_text(section,encoding='utf-8')
(p/'staff-contacts.json').write_text(json.dumps([{'id':i,'name':n,'number':num,'url':'https://wa.me/'+num} for i,n,num,d in contacts],ensure_ascii=False,indent=2),encoding='utf-8')
