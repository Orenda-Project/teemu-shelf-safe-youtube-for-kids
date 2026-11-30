import os
D=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
FONTS=open(D+'/assets/fonts/fonts.css').read()
IC={
'back':'<path d="M15 5l-7 7 7 7"/>','next':'<path d="M9 5l7 7-7 7"/>',
'home':'<path d="M4 11l8-7 8 7v9H15v-6H9v6H4z"/>',
'lock':'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
'play':'<path d="M8 5v14l11-7z" fill="currentColor"/>',
'pause':'<path d="M8 5v14M16 5v14"/>',
'replay':'<path d="M4 12a8 8 0 1 0 2.6-5.9"/><path d="M4 4v5h5"/>',
'grid':'<rect x="4" y="4" width="7" height="7" rx="2"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/>',
'moon':'<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
'plus':'<path d="M12 5v14M5 12h14"/>','check':'<path d="M5 12.5l4.5 4.5L19 7"/>',
'trash':'<path d="M5 7h14M10 7V4h4v3M7 7l1 13h8l1-13"/>',
'clock':'<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
'x':'<path d="M6 6l12 12M18 6L6 18"/>',
'link':'<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
'caution':'<path d="M12 4l9 16H3z"/><path d="M12 10v4M12 17v.5"/>',
'down':'<path d="M6 9l6 6 6-6"/>',
'library':'<rect x="4" y="4" width="4" height="16" rx="1"/><rect x="10" y="4" width="4" height="16" rx="1"/><path d="M16.5 5.5l3.5-1 3 14.5-3.5 1z" transform="translate(-3 0)"/>',
'user':'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.5 3.5-7 8-7s8 2.5 8 7"/>',
'users':'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-4 3-6 6.5-6s6.5 2 6.5 6"/><circle cx="17.5" cy="9" r="2.5"/><path d="M17 14c3 0 4.5 1.8 4.5 5"/>',
'pack':'<path d="M4 8l8-4 8 4v9l-8 4-8-4z"/><path d="M4 8l8 4 8-4M12 12v9"/>',
'timer':'<circle cx="12" cy="13" r="7.5"/><path d="M12 9v4l2.5 2M9.5 3h5"/>',
'backspace':'<path d="M9 5h11v14H9l-6-7z"/><path d="M12.5 9.5l5 5M17.5 9.5l-5 5"/>',
'paste':'<rect x="6" y="5" width="12" height="16" rx="2"/><path d="M9 5V3.5h6V5"/>',
'info':'<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
'pictures':'<rect x="3" y="6" width="14" height="12" rx="2"/><path d="M7 3h12a2 2 0 0 1 2 2v10"/><circle cx="8" cy="10.5" r="1.5"/><path d="M3 16l4-3 3 2 3-3 4 4"/>','sleep':'<path d="M19 15.5A7.5 7.5 0 0 1 9 5a7.5 7.5 0 1 0 10 10.5z"/><path d="M14 3h4l-4 4h4"/>',
'up':'<path d="M5 15l7-7 7 7"/>','down':'<path d="M5 9l7 7 7-7"/>','grip':'<circle cx="9" cy="6" r="1.4" fill="currentColor"/><circle cx="15" cy="6" r="1.4" fill="currentColor"/><circle cx="9" cy="12" r="1.4" fill="currentColor"/><circle cx="15" cy="12" r="1.4" fill="currentColor"/><circle cx="9" cy="18" r="1.4" fill="currentColor"/><circle cx="15" cy="18" r="1.4" fill="currentColor"/>','shuffle':'<path d="M4 7h4l8 10h4M4 17h4l3-4M13 11l3-4h4"/><path d="M18 5l2 2-2 2M18 15l2 2-2 2"/>','clipsic':'<rect x="7" y="3" width="10" height="18" rx="2.5"/><path d="M20 9l-2 -2-2 2M20 15l-2 2-2-2"/>','hand':'<path d="M9 11V5a1.5 1.5 0 0 1 3 0v5M12 10V4a1.5 1.5 0 0 1 3 0v7M15 11V6a1.5 1.5 0 0 1 3 0v8c0 4-2 6-6 6s-5-2-7-5l-1-2a1.5 1.5 0 0 1 2.5-1.5L9 14"/>','breathe':'<circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="8"/>',
'adult':'<circle cx="9" cy="6" r="3.2"/><path d="M3 21v-6a6 6 0 0 1 12 0v6"/><path d="M19 8v6M16 11h6"/>',
}
def ic(n,s=24,sw=2,cls='',label=None):
    a=f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="ic {cls}" {a} width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{IC[n]}</svg>'
def star(cx,cy,r,fill):
    import math
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*0.5
        pts.append(f'{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{fill}" stroke-width="3" stroke-linejoin="round"/>'
def art(kind,txt=''):
    h='<svg viewBox="0 0 160 120" preserveAspectRatio="xMidYMid slice" width="100%" height="100%" aria-hidden="true">'
    if kind=='hills':
        h+='<rect width="160" height="120" fill="#AEE7F4"/><circle cx="118" cy="34" r="17" fill="#FFCB04"/><ellipse cx="42" cy="30" rx="22" ry="9" fill="#fff"/><ellipse cx="56" cy="36" rx="16" ry="8" fill="#fff"/><circle cx="36" cy="150" r="80" fill="#58EC89"/><circle cx="140" cy="150" r="66" fill="#17C65D"/><circle cx="96" cy="84" r="9" fill="#F79857"/><circle cx="96" cy="84" r="4" fill="#FFE01D"/>'
    elif kind=='blocks':
        h+='<rect width="160" height="120" fill="#EFD69C"/><g transform="translate(12 10) scale(.85)"><rect x="14" y="50" width="42" height="42" rx="10" fill="#3860C1"/><rect x="60" y="30" width="42" height="42" rx="10" fill="#17C65D"/><rect x="100" y="62" width="42" height="42" rx="10" fill="#B25CE0"/>'
        h+='<g font-family="Fredoka" font-weight="700" font-size="30" fill="#fff" text-anchor="middle"><text x="35" y="82">1</text><text x="81" y="62" fill="#151719">2</text><text x="121" y="94">3</text></g></g>'
    elif kind=='critter':
        h+='<rect width="160" height="120" fill="#A7C2FB"/><circle cx="52" cy="38" r="12" fill="#C786F2"/><circle cx="108" cy="38" r="12" fill="#C786F2"/><circle cx="80" cy="70" r="44" fill="#C786F2"/><circle cx="64" cy="64" r="8" fill="#fff"/><circle cx="96" cy="64" r="8" fill="#fff"/><circle cx="66" cy="65" r="4" fill="#151719"/><circle cx="94" cy="65" r="4" fill="#151719"/><path d="M68 80q12 12 24 0" stroke="#151719" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="50" cy="78" r="6" fill="#F2C3B7"/><circle cx="110" cy="78" r="6" fill="#F2C3B7"/>'
    elif kind=='waves':
        h+='<rect width="160" height="120" fill="#68AAF9"/><circle cx="34" cy="28" r="14" fill="#FFE01D"/><path d="M60 78h50l-10 16H70z" fill="#fff"/><path d="M84 30v44l-22 0z" fill="#FFCB04"/><path d="M88 40v34h20z" fill="#F97C1E"/><path d="M0 92q20-14 40 0t40 0 40 0 40 0v28H0z" fill="#3F93E8"/><path d="M0 106q20-12 40 0t40 0 40 0 40 0v14H0z" fill="#1A4395"/>'
    elif kind=='rainbow':
        h+='<rect width="160" height="120" fill="#BAFCFA"/>'
        for r,c in [(62,'#F97C1E'),(52,'#FFCB04'),(42,'#58EC89'),(32,'#3F93E8'),(22,'#B25CE0')]:
            h+=f'<path d="M{80-r} 100a{r} {r} 0 0 1 {2*r} 0" stroke="{c}" stroke-width="10" fill="none"/>'
        h+='<ellipse cx="26" cy="98" rx="24" ry="12" fill="#fff"/><ellipse cx="136" cy="98" rx="24" ry="12" fill="#fff"/>'
    elif kind=='night':
        h+='<rect width="160" height="120" fill="#1A4395"/><path d="M110 28a26 26 0 1 0 14 40 22 22 0 1 1-14-40z" fill="#BAFCFA"/>'+star(40,36,12,'#FFCB04')+star(64,84,9,'#FFCB04')+star(132,92,8,'#FFCB04')+star(22,92,6,'#FFE01D')
    elif kind=='train':
        h+='<rect width="160" height="120" fill="#B8F4C9"/><circle cx="34" cy="26" r="9" fill="#fff"/><circle cx="46" cy="18" r="6" fill="#fff"/><g transform="translate(14 12) scale(.85)"><rect x="8" y="46" width="52" height="40" rx="12" fill="#3860C1"/><rect x="40" y="34" width="14" height="16" rx="4" fill="#3860C1"/><rect x="16" y="54" width="20" height="16" rx="6" fill="#AEE7F4"/><rect x="64" y="56" width="40" height="30" rx="10" fill="#FFCB04"/><rect x="108" y="56" width="40" height="30" rx="10" fill="#B25CE0"/><path d="M0 98h160" stroke="#1A4395" stroke-width="4"/><g fill="#1A4395"><circle cx="24" cy="92" r="9"/><circle cx="50" cy="92" r="9"/><circle cx="78" cy="92" r="7"/><circle cx="94" cy="92" r="7"/><circle cx="122" cy="92" r="7"/><circle cx="138" cy="92" r="7"/></g></g>'
    elif kind=='flower':
        h+='<rect width="160" height="120" fill="#F2C3B7"/><rect x="77" y="60" width="6" height="60" fill="#0F9069"/><path d="M80 100q-26-6-30-24q22 0 30 24z" fill="#17C65D"/>'
        for a in range(6):
            import math
            x=80+26*math.cos(a*math.pi/3); y=50+26*math.sin(a*math.pi/3)
            h+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="#A84BD1"/>'
        h+='<circle cx="80" cy="50" r="13" fill="#FFCB04"/>'
    elif kind=='letters':
        h+='<rect width="160" height="120" fill="#A7C2FB"/><rect x="20" y="82" width="120" height="14" rx="7" fill="#FFCB04"/><g font-family="Fredoka" font-weight="700" font-size="56" fill="#1A4395" text-anchor="middle"><text x="40" y="76">A</text><text x="82" y="76" fill="#fff">B</text><text x="122" y="76">C</text></g>'
    h+='</svg>'
    return h
TITLE_FONT='Fredoka,"Baloo Bhaijaan 2",sans-serif'
def page(name,body,css,cls='',lang='en',dir='ltr',html_cls='',title=''):
    return f'''<!doctype html>
<html lang="{lang}" dir="{dir}" class="{html_cls}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title or name} - Teemu Shelf mockup</title>
<style>
{FONTS}
{css}
</style></head>
<body class="{cls}">
{body}
</body></html>'''

from art2 import art,artv
