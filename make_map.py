import json, pathlib, math
p=pathlib.Path(__file__).parent
data=json.loads((p/'world.geojson').read_text(encoding='utf-8'))
def xy(lon,lat): return ((lon+119)*7.05,(34-lat)*7.05)
parts=[]
for f in data['features']:
    prop=f['properties']; name=prop.get('ADMIN','')
    if prop.get('CONTINENT') not in ['North America','South America']: continue
    if name in ['Canada','Greenland','United States of America']: continue
    geom=f['geometry']; polys=geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
    paths=[]
    for polygon in polys:
        for ring in polygon:
            pts=[xy(*pt[:2]) for pt in ring]
            paths.append('M'+'L'.join(f'{x:.2f},{y:.2f}' for x,y in pts)+'Z')
    code=prop.get('ADM0_A3','')
    parts.append(f'<path class="country {code}" d="{"".join(paths)}"><title>{name}</title></path>')
(p/'dist'/'map.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 630 660"><defs><linearGradient id="land" x2=".8" y2="1"><stop stop-color="#a3d98b"/><stop offset=".5" stop-color="#71b96c"/><stop offset="1" stop-color="#d5d49c"/></linearGradient></defs><style>.country{fill:url(#land);stroke:#f6fff0;stroke-width:1.1;stroke-linejoin:round}.CUB,.PAN,.PRY{fill:#e5bc54;stroke:#fff1b6;stroke-width:1.8}</style>'+''.join(parts)+'</svg>',encoding='utf-8')

# Orthographic globe, centred on the Americas. Clip coastlines at the horizon.
def project(lon,lat):
    lon,lat,centre=map(math.radians,[lon+75,lat,-8])
    return [math.cos(lat)*math.sin(lon),math.cos(centre)*math.sin(lat)-math.sin(centre)*math.cos(lat)*math.cos(lon),math.sin(centre)*math.sin(lat)+math.cos(centre)*math.cos(lat)*math.cos(lon)]
def front_clip(vertices):
    result=[]
    for i,b in enumerate(vertices):
        a=vertices[i-1]
        if (a[2]>=0)!=(b[2]>=0):
            t=a[2]/(a[2]-b[2]); result.append([a[j]+t*(b[j]-a[j]) for j in range(3)])
        if b[2]>=0: result.append(b)
    return result
globe=[]
for f in data['features']:
    geom=f['geometry']; polys=geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
    for polygon in polys:
        for ring in polygon[:1]:
            pts=front_clip([project(*pt[:2]) for pt in ring])
            if len(pts)<3: continue
            d='M'+'L'.join(f'{500+x*470:.2f},{500-y*470:.2f}' for x,y,z in pts)+'Z'
            globe.append(f'<path d="{d}"/>')
grid=[]
for lat in range(-60,90,30):
    pts=[project(lon,lat) for lon in range(-180,181,2)]
    grid.append(''.join(('M' if i==0 or pts[i-1][2]<0 else 'L')+f'{500+x*470:.2f},{500-y*470:.2f}' for i,(x,y,z) in enumerate(pts) if z>=0))
for lon in range(-180,181,30):
    pts=[project(lon,lat) for lat in range(-90,91,2)]
    grid.append(''.join(('M' if i==0 or pts[i-1][2]<0 else 'L')+f'{500+x*470:.2f},{500-y*470:.2f}' for i,(x,y,z) in enumerate(pts) if z>=0))
svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><defs><radialGradient id="ocean" cx="32%" cy="28%" r="78%"><stop stop-color="#80d9f3"/><stop offset=".5" stop-color="#2b9dd8"/><stop offset="1" stop-color="#07568d"/></radialGradient><linearGradient id="terrain" x2=".8" y2="1"><stop stop-color="#b7d88c"/><stop offset=".35" stop-color="#6bb86c"/><stop offset=".68" stop-color="#60a45a"/><stop offset="1" stop-color="#d6ca95"/></linearGradient><radialGradient id="shade" cx="32%" cy="28%" r="73%"><stop offset=".55" stop-color="#003254" stop-opacity="0"/><stop offset="1" stop-color="#003254" stop-opacity=".3"/></radialGradient><clipPath id="sphere"><circle cx="500" cy="500" r="470"/></clipPath></defs><circle cx="500" cy="500" r="483" fill="#b4edff" opacity=".28"/><circle cx="500" cy="500" r="470" fill="url(#ocean)"/><g clip-path="url(#sphere)"><g fill="url(#terrain)" stroke="#e0edc9" stroke-width=".6">'''+''.join(globe)+'''</g><g fill="none" stroke="#ecffff" stroke-width=".7" opacity=".24">'''+''.join(f'<path d="{d}"/>' for d in grid)+'''</g><circle cx="500" cy="500" r="470" fill="url(#shade)"/></g></svg>'''
(p/'dist'/'earth.svg').write_text(svg,encoding='utf-8')
