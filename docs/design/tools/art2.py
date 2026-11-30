import math
_n=[0]
INK='#1B2233'
def eyes(x,y,s=1,gap=9,sleepy=False):
    if sleepy:
        return f'<path d="M{x-gap*s-4*s} {y}q{4*s} {4*s} {8*s} 0M{x+gap*s-4*s} {y}q{4*s} {4*s} {8*s} 0" stroke="{INK}" stroke-width="{1.8*s}" fill="none" stroke-linecap="round"/>'
    o=''
    for dx in(-gap,gap):
        o+=f'<circle cx="{x+dx*s}" cy="{y}" r="{5*s}" fill="#fff"/><circle cx="{x+dx*s+.6*s}" cy="{y+.4*s}" r="{3*s}" fill="{INK}"/><circle cx="{x+dx*s+1.6*s}" cy="{y-.8*s}" r="{1.1*s}" fill="#fff"/>'
    return o
def smile(x,y,w=6,s=1,open=False):
    if open: return f'<path d="M{x-w*s} {y}q{w*s} {9*s} {2*w*s} 0z" fill="{INK}"/><path d="M{x-w*.5*s} {y+3.4*s}q{w*.5*s} {3*s} {w*s} 0" stroke="#FF7A8A" stroke-width="{2*s}" fill="none" stroke-linecap="round"/>'
    return f'<path d="M{x-w*s} {y}q{w*s} {7*s} {2*w*s} 0" stroke="{INK}" stroke-width="{1.8*s}" fill="none" stroke-linecap="round"/>'
def cheeks(x,y,gap=15,s=1):
    return ''.join(f'<ellipse cx="{x+d*s}" cy="{y}" rx="{3.6*s}" ry="{2.6*s}" fill="#FF8FA3" opacity=".6"/>' for d in(-gap,gap))
def shadow(x,y,rx): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.18}" fill="#000" opacity=".12"/>'
def chick(x,y,s=1):
    y-=11
    return (shadow(x,y+23*s,20*s)+f'<g transform="translate({x} {y}) scale({s})"><path d="M-3 -24q3 -9 8 -4M2 -24q6 -6 9 0" stroke="#FFB300" stroke-width="3" fill="none" stroke-linecap="round"/>'
    '<circle r="22" fill="#FFD43B"/><ellipse cx="0" cy="8" rx="14" ry="11" fill="#FFE98A"/><ellipse cx="-22" cy="4" rx="6" ry="9" fill="#FFC21A" transform="rotate(20 -22 4)"/><ellipse cx="22" cy="4" rx="6" ry="9" fill="#FFC21A" transform="rotate(-20 22 4)"/>'
    '<path d="M-5 -1h10l-5 7z" fill="#FF8A1F" stroke="#FF8A1F" stroke-width="2" stroke-linejoin="round"/><path d="M-8 22v5M8 22v5" stroke="#FF8A1F" stroke-width="3" stroke-linecap="round"/>'
    +eyes(0,-8,.9,9)+cheeks(0,2,14)+'</g>')
def fox(x,y,s=1,hat=False,book=False):
    y-=11
    o=shadow(x,y+24*s,22*s)+f'<g transform="translate({x} {y}) scale({s})">'
    o+='<path d="M20 12q26 -6 22 -26q-14 6 -22 16z" fill="#FF8A3D"/><path d="M36 -10q4 -2 6 -4q0 8 -6 14z" fill="#FFF3E0"/>'
    o+='<ellipse cx="0" cy="14" rx="19" ry="17" fill="#FF8A3D"/><ellipse cx="0" cy="18" rx="11" ry="12" fill="#FFF3E0"/>'
    o+='<path d="M-20 -14l-3 -22l17 10zM20 -14l3 -22l-17 10z" fill="#FF8A3D"/><path d="M-18 -17l-1 -12l8 6zM18 -17l1 -12l-8 6z" fill="#FFC9A0"/>'
    o+='<ellipse cx="0" cy="-6" rx="23" ry="19" fill="#FF8A3D"/><path d="M-23 -2q10 14 23 12q13 2 23 -12q-6 -6 -23 -2q-17 -4 -23 2z" fill="#FFF3E0"/><ellipse cx="0" cy="1" rx="3.4" ry="2.4" fill="'+INK+'"/>'
    o+=eyes(0,-9,.9,10)+smile(0,5,4,.9)+cheeks(0,0,17,.9)
    if hat: o+='<path d="M-14 -22q-4 -16 8 -14q4 -10 14 -2q12 -4 10 12q4 6 -4 8h-26q-6 -2 -2 -4z" fill="#fff" stroke="#E5ECF5" stroke-width="1.5"/><rect x="-14" y="-17" width="28" height="6" rx="2" fill="#E5ECF5"/>'
    if book: o+='<path d="M-24 18l24 -6l24 6v14l-24 -6l-24 6z" fill="#fff" stroke="#8FB0F5" stroke-width="2"/><path d="M0 12v14" stroke="#8FB0F5" stroke-width="2"/><path d="M-18 20l14 -3M-18 25l14 -3M4 17l14 3M4 22l14 3" stroke="#C9D7F7" stroke-width="2"/>'
    return o+'</g>'
def panda(x,y,s=1):
    y-=11
    o=shadow(x,y+26*s,22*s)+f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="14" rx="20" ry="18" fill="#fff" stroke="#E5ECF5" stroke-width="1.5"/><ellipse cx="-17" cy="22" rx="6" ry="9" fill="#2B2F3A"/><ellipse cx="17" cy="22" rx="6" ry="9" fill="#2B2F3A"/>'
    o+='<circle cx="-18" cy="-18" r="8" fill="#2B2F3A"/><circle cx="18" cy="-18" r="8" fill="#2B2F3A"/><ellipse cx="0" cy="-5" rx="24" ry="20" fill="#fff" stroke="#E5ECF5" stroke-width="1.5"/>'
    o+='<ellipse cx="-10" cy="-6" rx="7" ry="8" fill="#2B2F3A" transform="rotate(20 -10 -6)"/><ellipse cx="10" cy="-6" rx="7" ry="8" fill="#2B2F3A" transform="rotate(-20 10 -6)"/>'
    o+='<circle cx="-10" cy="-7" r="3.4" fill="#fff"/><circle cx="10" cy="-7" r="3.4" fill="#fff"/><circle cx="-9.4" cy="-6.6" r="1.8" fill="#000"/><circle cx="10.6" cy="-6.6" r="1.8" fill="#000"/>'
    o+='<ellipse cx="0" cy="2" rx="3.6" ry="2.6" fill="#2B2F3A"/>'+smile(0,5,4,.9)+'<circle cx="-10" cy="-6" r="10" fill="none" stroke="#35C6E0" stroke-width="2.4"/><circle cx="10" cy="-6" r="10" fill="none" stroke="#35C6E0" stroke-width="2.4"/><path d="M0 -6h0" stroke="#35C6E0" stroke-width="2.4"/></g>'
    return o
def whale(x,y,s=1):
    y-=11
    return (shadow(x,y+30*s,24*s)+f'<g transform="translate({x} {y}) scale({s})"><path d="M-6 -22q-4 -14 -14 -14M-6 -22q4 -14 14 -14" stroke="#CFF1FF" stroke-width="3" fill="none" stroke-linecap="round"/>'
    '<path d="M28 4q20 -4 22 -18q-14 0 -22 8z" fill="#3E7BE8"/><ellipse cx="0" cy="6" rx="34" ry="26" fill="#4C8DF5"/><path d="M-30 14q30 26 62 -4q-4 22 -32 22q-24 0 -30 -18z" fill="#DDF1FF"/>'
    +eyes(-12,-2,.9,8)+smile(-10,12,6,.9)+cheeks(-10,8,13)+'<ellipse cx="14" cy="-8" rx="9" ry="4" fill="#8DBBFF" opacity=".6"/></g>')
def cat(x,y,s=1,sleepy=True):
    y-=11
    return (shadow(x,y+24*s,22*s)+f'<g transform="translate({x} {y}) scale({s})"><path d="M20 14q30 2 26 -20q-12 4 -20 10z" fill="#9B6BE0"/><ellipse cx="0" cy="12" rx="19" ry="17" fill="#A678EA"/>'
    '<path d="M-22 -10l-2 -22l18 10zM22 -10l2 -22l-18 10z" fill="#A678EA"/><path d="M-19 -14l-1 -12l8 6zM19 -14l1 -12l-8 6z" fill="#F7B6D2"/><ellipse cx="0" cy="-3" rx="24" ry="19" fill="#B58AF0"/>'
    '<path d="M-4 3h8l-4 4z" fill="#F7B6D2"/>'+eyes(0,-6,.9,10,sleepy)+smile(0,8,3.5,.9)+cheeks(0,3,17,.9)+'<path d="M-24 2h-10M-24 6l-9 3M24 2h10M24 6l9 3" stroke="#fff" stroke-width="1.2" opacity=".8"/></g>')
def owl(x,y,s=1):
    y-=11
    return (shadow(x,y+26*s,20*s)+f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="4" rx="22" ry="24" fill="#4F86F0"/><ellipse cx="0" cy="12" rx="14" ry="13" fill="#CFE0FF"/><path d="M-20 -14l-4 -12l12 6zM20 -14l4 -12l-12 6z" fill="#3A6FDB"/>'
    '<circle cx="-9" cy="-6" r="10" fill="#fff"/><circle cx="9" cy="-6" r="10" fill="#fff"/><circle cx="-8" cy="-5" r="5" fill="'+INK+'"/><circle cx="10" cy="-5" r="5" fill="'+INK+'"/><circle cx="-6.5" cy="-7" r="1.8" fill="#fff"/><circle cx="11.5" cy="-7" r="1.8" fill="#fff"/>'
    '<path d="M-4 3h8l-4 7z" fill="#FF9A1F"/><path d="M-10 26v4M10 26v4" stroke="#FF9A1F" stroke-width="3" stroke-linecap="round"/></g>')
def pig(x,y,s=1):
    y-=11
    return (shadow(x,y+26*s,22*s)+f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="12" rx="20" ry="18" fill="#FF9DB5"/><circle cx="-18" cy="-14" r="8" fill="#FF86A5"/><circle cx="18" cy="-14" r="8" fill="#FF86A5"/><ellipse cx="0" cy="-3" rx="24" ry="20" fill="#FFAFC4"/>'
    '<ellipse cx="0" cy="3" rx="10" ry="7" fill="#FF8DAB"/><circle cx="-3.6" cy="3" r="1.6" fill="#C4476B"/><circle cx="3.6" cy="3" r="1.6" fill="#C4476B"/>'+eyes(0,-10,.85,11)+smile(0,12,5,.9,True)+cheeks(0,3,19,.9)+'</g>')
def elephant(x,y,s=1):
    y-=11
    return (shadow(x,y+28*s,26*s)+f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="12" rx="22" ry="19" fill="#8DB4EE"/><ellipse cx="-24" cy="-4" rx="13" ry="16" fill="#7BA2E3"/><ellipse cx="24" cy="-4" rx="13" ry="16" fill="#7BA2E3"/><ellipse cx="-24" cy="-4" rx="7" ry="10" fill="#F3B6CB"/><ellipse cx="24" cy="-4" rx="7" ry="10" fill="#F3B6CB"/>'
    '<ellipse cx="0" cy="-2" rx="22" ry="20" fill="#9CC0F5"/><path d="M-6 8q-2 20 8 24q8 2 8 -8" stroke="#9CC0F5" stroke-width="12" fill="none" stroke-linecap="round"/>'+eyes(0,-8,.85,10)+cheeks(0,2,17,.9)+'</g>')
def bee(x,y,s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-8" cy="-12" rx="9" ry="6" fill="#fff" opacity=".85" transform="rotate(-25 -8 -12)"/><ellipse cx="9" cy="-12" rx="9" ry="6" fill="#fff" opacity=".85" transform="rotate(25 9 -12)"/><ellipse cx="0" cy="0" rx="15" ry="12" fill="#FFD43B"/><path d="M-4 -11v22M5 -11v22" stroke="'+INK+'" stroke-width="3.4"/>'
    +eyes(-8,-2,.5,4)+'</g>')
def sky(c1,c2,u):
    return f'<defs><linearGradient id="s{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="160" height="120" fill="url(#s{u})"/>'
def cloud(x,y,s=1,face=False):
    o=f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="18" ry="9" fill="#fff"/><circle cx="-8" cy="-6" r="9" fill="#fff"/><circle cx="6" cy="-9" r="11" fill="#fff"/><ellipse cx="2" cy="4" rx="16" ry="4" fill="#E9F3FF"/>'
    if face: o+=eyes(0,-3,.55,7)+smile(0,2,3,.7)
    return o+'</g>'
def hill(cx,cy,r,c): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>'
def tree(x,y,s=1,c='#1F9D6A'): return f'<g transform="translate({x} {y}) scale({s})"><rect x="-2" y="0" width="4" height="12" rx="2" fill="#0F6B5C"/><circle cx="0" cy="-4" r="10" fill="{c}"/><circle cx="-6" cy="2" r="7" fill="{c}"/><circle cx="6" cy="2" r="7" fill="{c}"/></g>'
def star5(cx,cy,r,f='#FFD43B'):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*.5
        pts.append(f'{cx+rr*math.cos(a):.1f},{cy+rr*math.sin(a):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{f}" stroke="{f}" stroke-width="2" stroke-linejoin="round"/>'
def balloon(x,y,c,t,s=1):
    return f'<path d="M{x} {y+18*s}q-4 14 2 26" stroke="#fff" stroke-width="1.2" fill="none"/><ellipse cx="{x}" cy="{y}" rx="{13*s}" ry="{16*s}" fill="{c}"/><ellipse cx="{x-4*s}" cy="{y-6*s}" rx="{3*s}" ry="{5*s}" fill="#fff" opacity=".45"/><path d="M{x-2} {y+16*s}h4l-2 4z" fill="{c}"/><text x="{x}" y="{y+5*s}" font-family="Fredoka" font-weight="700" font-size="{15*s}" fill="#fff" text-anchor="middle">{t}</text>'
def art(kind,txt=''):
    _n[0]+=1;u=_n[0]
    h='<svg viewBox="0 0 160 120" preserveAspectRatio="xMidYMid slice" width="100%" height="100%" aria-hidden="true">'
    if kind=='blocks':
        nums=(txt or '1,2,3').split(',')
        h+=sky('#6FD0F7','#E3F8FF',u)+cloud(30,28,1,True)+cloud(128,22,.8)+hill(50,150,70,'#6DDB8E')+hill(130,150,62,'#3FC172')
        h+=balloon(46,44,'#FF6F91',nums[0])+balloon(80,36,'#F9A826',nums[1] if len(nums)>1 else '2')+balloon(114,46,'#7B61FF',nums[2] if len(nums)>2 else '3')+chick(80,88,1)
    elif kind=='hills':
        h+=sky('#6B52D1','#FFBE86',u)+star5(30,24,4,'#FFF3B0')+star5(130,20,3,'#FFF3B0')+star5(104,36,2.6,'#FFF3B0')+'<circle cx="124" cy="34" r="10" fill="#FFF3C4"/>'+hill(40,140,60,'#2E8F7E')+hill(140,150,58,'#1F7A6D')+tree(32,78,1)+tree(132,82,.9,'#27A57C')+fox(80,80,1,book=True)
    elif kind=='critter':
        h+=sky('#B8EEF3','#F4FFFE',u)+'<rect x="0" y="94" width="160" height="26" fill="#7FD8E2"/><rect x="0" y="92" width="160" height="4" fill="#5CC2CF"/>'
        h+='<circle cx="30" cy="40" r="3" fill="#fff" opacity=".8"/><circle cx="140" cy="30" r="4" fill="#fff" opacity=".8"/>'+panda(66,70,1.05)
        h+='<path d="M108 66h12l8 28h-28z" fill="#E8FBFF" stroke="#8ED6E0" stroke-width="2"/><path d="M104 84h28l2 10h-32z" fill="#4FD1A5"/><rect x="110" y="58" width="8" height="10" fill="#E8FBFF" stroke="#8ED6E0" stroke-width="2"/><circle cx="118" cy="50" r="4" fill="#fff" stroke="#8ED6E0"/><circle cx="124" cy="42" r="3" fill="#fff" stroke="#8ED6E0"/><circle cx="114" cy="38" r="2.4" fill="#fff" stroke="#8ED6E0"/>'
    elif kind=='rainbow':
        h+=sky('#7FCDFF','#E8F8FF',u)
        for r,c in [(58,'#FF6F6F'),(50,'#FFA94D'),(42,'#FFD43B'),(34,'#5AD38A'),(26,'#4DA3FF'),(18,'#9B7BFF')]:
            h+=f'<path d="M{80-r} 96a{r} {r} 0 0 1 {2*r} 0" stroke="{c}" stroke-width="8.4" fill="none"/>'
        h+=hill(30,150,56,'#5ED488')+hill(130,150,54,'#3FBE72')+cloud(40,92,1.1,True)+cloud(122,94,1.1,True)+'<circle cx="132" cy="28" r="9" fill="#FFE27A"/>'
    elif kind=='train':
        h+=sky('#8FDAFF','#FFF4C9',u)+hill(30,150,60,'#68D391')+hill(140,150,60,'#3FB971')
        h+=f'<circle cx="52" cy="38" r="8" fill="#fff" opacity=".9"/><circle cx="40" cy="28" r="6" fill="#fff" opacity=".8"/><circle cx="30" cy="22" r="4" fill="#fff" opacity=".7"/>'
        h+='<path d="M0 100h160" stroke="#26437D" stroke-width="4"/><path d="M0 104h160" stroke="#26437D" stroke-width="1.5" stroke-dasharray="3 5"/>'
        h+='<rect x="90" y="62" width="30" height="28" rx="7" fill="#FFB020"/><rect x="124" y="64" width="26" height="26" rx="7" fill="#FF6F91"/>'
        h+='<rect x="42" y="70" width="46" height="26" rx="10" fill="#4C7BE8"/><rect x="48" y="52" width="26" height="30" rx="10" fill="#5F8DF2"/><rect x="54" y="44" width="14" height="12" rx="3" fill="#26437D"/><circle cx="76" cy="76" r="14" fill="#FFD43B"/>'+eyes(61,66,.8,8)+smile(61,76,4,.9)+cheeks(61,72,13,.9)
        h+='<g fill="#26437D"><circle cx="52" cy="98" r="8"/><circle cx="74" cy="98" r="8"/><circle cx="100" cy="94" r="6"/><circle cx="136" cy="94" r="6"/></g><g fill="#fff"><circle cx="52" cy="98" r="3"/><circle cx="74" cy="98" r="3"/></g>'
    elif kind=='waves':
        h+=sky('#FFE9B0','#A5E2FF',u)+'<circle cx="32" cy="28" r="12" fill="#FFD43B"/><circle cx="32" cy="28" r="18" fill="#FFD43B" opacity=".25"/>'
        h+=f'<defs><linearGradient id="w{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#43B9F5"/><stop offset="1" stop-color="#1F63CC"/></linearGradient></defs><rect y="62" width="160" height="58" fill="url(#w{u})"/>'
        h+=whale(84,70,.95)+'<path d="M0 74q20 -8 40 0t40 0 40 0 40 0v10h-160z" fill="#fff" opacity=".35"/><path d="M0 96q20 -9 40 0t40 0 40 0 40 0v24h-160z" fill="#2A78DC"/><path d="M0 108q20 -8 40 0t40 0 40 0 40 0v12h-160z" fill="#1F63CC"/>'
        h+='<g transform="translate(130 86)"><ellipse rx="8" ry="5" fill="#FF8A3D"/><path d="M8 0l7 -5v10z" fill="#FF8A3D"/><circle cx="-3" cy="-1" r="1.4" fill="'+INK+'"/></g>'
    elif kind=='night':
        h+=sky('#12296E','#4263CC',u)+star5(34,28,4)+star5(132,24,3.4)+star5(118,50,2.6)+star5(26,64,2.6)+star5(144,70,3)
        h+='<circle cx="50" cy="52" r="24" fill="#FFF3C4"/><circle cx="50" cy="52" r="32" fill="#FFF3C4" opacity=".18"/><circle cx="42" cy="60" r="4" fill="#F2DE9B"/><circle cx="60" cy="44" r="3" fill="#F2DE9B"/>'+eyes(50,50,.8,8,True)+smile(50,60,3,.8)+cheeks(50,57,12,.8)
        h+=cloud(106,100,1.5)+cat(112,78,.8)
    elif kind=='flower':
        h+=sky('#C8F2D5','#F5FFDB',u)+hill(40,150,50,'#52C878')+hill(130,150,52,'#35B263')
        for fx,fy,c in [(38,62,'#FF6F91'),(122,66,'#9B7BFF')]:
            h+=f'<rect x="{fx-1.5}" y="{fy}" width="3" height="46" fill="#22914F"/>'+''.join(f'<circle cx="{fx+11*math.cos(a*math.pi/3):.1f}" cy="{fy-2+11*math.sin(a*math.pi/3):.1f}" r="7" fill="{c}"/>' for a in range(6))+f'<circle cx="{fx}" cy="{fy-2}" r="7" fill="#FFD43B"/>'
        h+='<rect x="79" y="62" width="4" height="50" fill="#22914F"/>'+''.join(f'<ellipse cx="{81+19*math.cos(a*math.pi/5):.1f}" cy="{50+19*math.sin(a*math.pi/5):.1f}" rx="8" ry="5" fill="#FFC21A" transform="rotate({a*36} {81+19*math.cos(a*math.pi/5):.1f} {50+19*math.sin(a*math.pi/5):.1f})"/>' for a in range(10))
        h+='<circle cx="81" cy="50" r="15" fill="#F58A1F"/>'+eyes(81,48,.7,6)+smile(81,55,4,.8)+cheeks(81,53,10,.7)+bee(116,34,.9)+'<path d="M96 28q10 -6 16 4" stroke="#fff" stroke-width="1.2" fill="none" stroke-dasharray="2 3"/>'
    elif kind=='letters':
        h+=sky('#FFD9C7','#FFF7EE',u)+'<rect y="92" width="160" height="28" fill="#FFC9B0"/>'+owl(104,64,1)
        for i,(l,c,d) in enumerate([('A','#FF6F91','#D94B72'),('B','#4DA3FF','#2B7DDB'),('C','#5AD38A','#34AE63')]):
            x=26+i*30; y=76-i*4
            h+=f'<rect x="{x}" y="{y+4}" width="28" height="28" rx="6" fill="{d}"/><rect x="{x}" y="{y}" width="28" height="28" rx="6" fill="{c}"/><text x="{x+14}" y="{y+22}" font-family="Fredoka" font-weight="700" font-size="20" fill="#fff" text-anchor="middle">{l}</text>'
    elif kind=='song':
        h+=sky('#6E45CF','#C690F4',u)+'<path d="M80 0l38 120h-76z" fill="#fff" opacity=".13"/>'+star5(30,30,4,'#FFE27A')+star5(134,40,3,'#FFE27A')
        h+=''.join(f'<text x="{x}" y="{y}" font-family="Fredoka" font-weight="700" font-size="{s}" fill="#FFE27A">{n}</text>' for x,y,s,n in[(24,64,20,'♪'),(124,58,24,'♫'),(112,30,16,'♪')])
        h+='<ellipse cx="80" cy="102" rx="46" ry="8" fill="#3A1E8F" opacity=".5"/>'+pig(80,70,1.1)+'<rect x="60" y="76" width="6" height="14" rx="3" fill="#E5ECF5"/><circle cx="63" cy="73" r="6" fill="#444C5C"/>'
    elif kind=='chef':
        h+=sky('#FFEBB8','#FFF9E6',u)+'<rect y="88" width="160" height="32" fill="#4FC6D8"/><rect y="86" width="160" height="5" fill="#2FA9BD"/>'+fox(62,66,1.05,hat=True)
        h+='<rect x="102" y="66" width="34" height="24" rx="6" fill="#5A6CFF"/><rect x="98" y="64" width="42" height="6" rx="3" fill="#4455E0"/><path d="M110 58q-6 -10 2 -16M122 58q-6 -10 2 -18M132 58q-4 -8 2 -14" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" opacity=".9"/>'
    elif kind=='animals':
        h+=sky('#FFCF8A','#FFF3D6',u)+'<circle cx="124" cy="30" r="13" fill="#FFE27A"/><circle cx="124" cy="30" r="20" fill="#FFE27A" opacity=".3"/>'+hill(40,150,58,'#B8D94F')+hill(140,150,56,'#9BC83A')
        h+='<g transform="translate(34 66)"><rect x="-2" y="0" width="4" height="22" fill="#0F6B5C"/><ellipse cx="0" cy="-2" rx="20" ry="8" fill="#1F9D6A"/></g>'+elephant(88,72,1.05)
    elif kind=='clips':
        h+=sky('#5B3FC9','#E9A0E8',u)+star5(26,26,4,'#FFE27A')+star5(136,34,3,'#FFE27A')
        h+='<rect x="30" y="22" width="48" height="84" rx="9" fill="#fff" opacity=".28" transform="rotate(-8 54 64)"/><rect x="82" y="22" width="48" height="84" rx="9" fill="#fff" opacity=".28" transform="rotate(8 106 64)"/>'
        h+='<rect x="54" y="12" width="52" height="94" rx="10" fill="#fff"/><clipPath id="c%d"><rect x="58" y="16" width="44" height="86" rx="7"/></clipPath><g clip-path="url(#c%d)"><rect x="58" y="16" width="44" height="86" fill="#8FDAFF"/><circle cx="80" cy="110" r="34" fill="#4CC47C"/>' % (u,u)
        h+='<image href="../assets/teemu/teemu-waving.png" x="60" y="36" width="40" height="46"/></g>'
        h+='<path d="M120 52l8 -9l8 9M120 80l8 9l8 -9" stroke="#fff" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    elif kind=='clipsrest':
        h+=sky('#14307A','#4A6BD6',u)+star5(26,24,3.5,'#FFD43B')+star5(136,40,3,'#FFD43B')
        h+='<rect x="54" y="12" width="52" height="94" rx="10" fill="#fff" opacity=".9"/><rect x="58" y="16" width="44" height="86" rx="7" fill="#1E3A8A"/><circle cx="80" cy="56" r="17" fill="#FFF3C4"/>'+eyes(80,54,.6,6,True)+smile(80,61,3,.6)
        h+='<g font-family="Fredoka" font-weight="700" fill="#fff"><text x="116" y="40" font-size="16">z</text><text x="126" y="28" font-size="12">z</text></g>'
    h+='</svg>'
    return h
def artv(kind):
    _n[0]+=1;u=_n[0]
    h='<svg viewBox="0 0 90 160" preserveAspectRatio="xMidYMid slice" width="100%" height="100%" aria-hidden="true">'
    S={'chick':('#6FD0F7','#E3F8FF'),'fox':('#6B52D1','#FFBE86'),'whale':('#FFE9B0','#A5E2FF'),'cat':('#12296E','#4263CC')}[kind]
    h+=f'<defs><linearGradient id="v{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{S[0]}"/><stop offset="1" stop-color="{S[1]}"/></linearGradient></defs><rect width="90" height="160" fill="url(#v{u})"/>'
    if kind=='chick':
        h+='<circle cx="22" cy="22" r="9" fill="#fff" opacity=".9"/><circle cx="70" cy="40" r="7" fill="#fff" opacity=".9"/><circle cx="20" cy="150" r="60" fill="#6DDB8E"/><circle cx="80" cy="165" r="55" fill="#3FC172"/>'
        h+=balloon(24,60,'#FF6F91','7',.9)+balloon(66,52,'#7B61FF','8',.9)
        h+='<g transform="translate(-15 40) scale(1.2)">'+chick(50,70,1)+'</g>'
    elif kind=='fox':
        h+=star5(18,20,3.5,'#FFF3B0')+star5(70,30,3,'#FFF3B0')+'<circle cx="62" cy="16" r="9" fill="#FFF3C4"/><circle cx="10" cy="150" r="60" fill="#2E8F7E"/><circle cx="90" cy="160" r="58" fill="#1F7A6D"/>'+tree(16,112,1.1)+tree(76,118,1)
        h+='<g transform="translate(-15 40) scale(1.2)">'+fox(50,70,1,book=True)+'</g>'
    elif kind=='whale':
        h+='<circle cx="68" cy="22" r="11" fill="#FFD43B"/><rect y="80" width="90" height="80" fill="#2A78DC"/><path d="M0 84q11 -7 22 0t22 0 22 0 24 0v8h-90z" fill="#fff" opacity=".4"/><path d="M0 120q11 -8 22 0t22 0 22 0 24 0v40h-90z" fill="#1F63CC"/>'
        h+='<g transform="translate(-12 34) scale(1.15)">'+whale(50,70,.95)+'</g>'
    else:
        h+=star5(16,20,3.5,'#FFD43B')+star5(72,34,3,'#FFD43B')+star5(30,52,2.4,'#FFD43B')+'<circle cx="60" cy="26" r="13" fill="#FFF3C4"/>'+'<g transform="translate(-15 56) scale(1.2)">'+cloud(50,100,1.5)+cat(50,70,.9)+'</g>'
    h+='</svg>'
    return h
