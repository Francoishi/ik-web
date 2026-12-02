from pathlib import Path
import hashlib,re
root=Path(__file__).parent/'dist'
for name in ['detail.js','script.js','style.css','refresh.css','properties.css','details.css','staff.css','logo.svg']:
    source=root/name
    digest=hashlib.sha256(source.read_bytes()).hexdigest()[:10]
    versioned=f'{source.stem}.{digest}{source.suffix}'
    (root/versioned).write_bytes(source.read_bytes())
    pattern=r'((?:src|href)=")'+re.escape(source.stem)+r'(?:\.[a-f0-9]{10})?'+re.escape(source.suffix)+r'(?:\?[^" ]*)?"'
    for page in root.glob('*.html'):
        text=page.read_text(encoding='utf-8-sig')
        page.write_text(re.sub(pattern,lambda m:m[1]+versioned+'"',text),encoding='utf-8')
