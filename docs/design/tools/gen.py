import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
HERE=os.path.dirname(os.path.abspath(__file__))
CSS_C=open(HERE+'/common.css').read()+open(HERE+'/child.css').read()
CSS_P=open(HERE+'/common.css').read()+open(HERE+'/parent.css').read()+'.narrow{display:none}@media (max-width:419px){.wide{display:none}.narrow{display:inline}.hide-s{display:none}}'
OUT=D+'/mockups/'
def w(n,html): open(OUT+n+'.html','w').write(html)
CH=[('Number Pals','blocks','نمبر دوست'),('Story Nest','hills','کہانی گھونسلہ'),('Tiny Scientists','critter','ننھے سائنسدان'),('Colour Clouds','rainbow','رنگین بادل'),
('Alphabet Train','train','الف ب ٹرین'),('Sea Friends','waves','سمندری دوست'),('Bedtime Moon','night','سونے کا چاند'),('Garden Club','flower','باغ کلب'),
('Letter Land','letters','حرفوں کی دنیا'),('Song Boat','song','گیتوں کی کشتی'),('Little Chefs','chef','چھوٹے باورچی'),('Animal Atlas','animals','جانوروں کا نقشہ')]
CLIPS=[('Shorts','clips','شارٹس')]
CLIPSREST=[('Shorts','clipsrest','شارٹس')]
VID=[('Counting to ten','blocks','4:12'),('Round shapes','rainbow','3:40'),('The number seven song','song','2:58'),('Apples to add','chef','6:05'),
('Count the stars','night','5:21'),('Pairs and groups','critter','4:47'),('Zero is a number','letters','3:15')]
def bar(title,av=True,back=False,urdu=False,hold=False):
    l=''
    if back: l+=f'<a class="rb back" href="#" aria-label="Back to shelf">{ic("back",36,4,"flip")}</a>'
    elif av: l+='<span class="av" role="img" aria-label="Teemu the parrot"></span>'
    t=f'<h1 class="ttl">{title}</h1>' if title else ''
    lk=lockp(urdu,hold)
    if back: lk=lk.replace('class="lockp','class="lockp cmp',1)
    return f'<header class="bar">{l}{t}<span class="sp"></span>{lk}</header>'
def lockp(urdu=False,hold=False):
    return f'<a class="lockp{" hold" if hold else ""}" href="#" aria-label="Parent area. Hold for 3 seconds"><span class="li">{ic("lock",28,3.5)}</span><span class="lt">{"بڑوں کے لیے" if urdu else "Grown-ups"}</span></a>'
def cells(items,urdu=False,vid=False,star_first=False):
    h=''
    for i,it in enumerate(items):
        nm=it[2] if urdu else it[0]
        if vid: nm=it[0]
        meta=f'<div class="meta">{ic("clock",18,2.5)}{it[2]}</div>' if vid else ''
        h+=f'<a class="cell tile" href="#"><div class="pic">{art(it[1])}</div><div class="nm">{nm}</div>{meta}</a>'
    return h
def dots(n,on): return f'<div class="dots" role="img" aria-label="Page {on+1} of {n}">'+''.join(f'<span class="dot{" on" if i==on else ""}"></span>' for i in range(n))+'</div>'
def pager(n,on):
    p=f'<a class="arrow pv" href="#" aria-label="Previous page">{ic("back",40,4.5,"flip")}</a>' if on>0 else f'<span class="arrow pv off" aria-hidden="true">{ic("back",40,4.5,"flip")}</span>'
    x=f'<a class="arrow nx" href="#" aria-label="Next page">{ic("next",40,4.5,"flip")}</a>' if on<n-1 else f'<span class="arrow nx off" aria-hidden="true">{ic("next",40,4.5,"flip")}</span>'
    return f'<div class="pager">{p}{dots(n,on)}{x}</div>'
def shelf(name,dens,urdu=False,night=False):
    title='زارا کی شیلف' if urdu else ("Zara's shelf" if dens=='little' else "Ali's shelf")
    body=f'<main class="screen {dens}">{bar(title,urdu=urdu)}<div class="stage"><div class="grid" role="list">{cells(CLIPS+CH,urdu)}</div></div>{pager(3,0)}</main>'
    w(name,page(name,body,CSS_C,'child','ur' if urdu else 'en','rtl' if urdu else 'ltr','night' if night else '',title))
shelf('child-shelf-little','little'); shelf('child-shelf-big','big'); shelf('child-shelf-night','big',night=True); shelf('child-shelf-urdu','big',urdu=True)
# channel page, last page; end tile has the same anatomy as every tile
end=f'<a class="cell tile endt endc" href="#" aria-label="Home. That’s all"><div class="pic endpic"><img src="../assets/teemu/teemu-waving.png" alt=""></div><div class="nm"><span class="hm">{ic("home",22,3.5)}</span>That’s all</div></a>'
body=f'<main class="screen big">{bar("Number Pals",back=True)}<div class="stage"><div class="grid" role="list">{cells(VID[:7],vid=True,star_first=True)}{end}</div></div>{pager(2,1)}</main>'
w('child-channel',page('child-channel',body,CSS_C+'''
.screen.big .grid>.cell{display:none}
.screen.big .grid>.cell:nth-child(-n+3){display:flex}.screen.big .grid>.endc{display:flex}
@media (max-width:499px) and (min-height:760px){.screen.big .grid>.cell:nth-child(-n+5){display:flex}}
@media (min-width:500px) and (max-width:999px){.screen.big .grid>.cell:nth-child(-n+5){display:flex}}
@media (min-width:1000px){.screen.big .grid>.cell:nth-child(-n+7){display:flex}}''','child','en','ltr','','Number Pals'))
exec(open(HERE+'/gen_face.py').read())
P=[('Zara','#AEE7F4','#58EC89','a'),('Ali','#B8F4C9','#FFCB04','b'),('Maryam','#F2C3B7','#C786F2','d'),('Hamza','#A7C2FB','#68AAF9','c')]
pr=''.join(f'<a class="prof" href="#"><div class="face" style="background:{b}">{face(b,f,k)}</div><div class="nm">{n}</div></a>' for n,b,f,k in P)
body=f'<main class="screen">{bar("",av=False)}<div class="center" style="flex-direction:column;gap:24px;align-items:center"><h1 class="ttl disp">Who is watching?</h1><div class="who">{pr}</div></div></main>'
w('child-profile-picker',page('child-profile-picker',body,CSS_C,'child','en','ltr','','Who is watching?'))
# player and paused
def chan(): return f'<div class="chan"><span class="cav">{art("blocks")}</span><span class="cn">Number Pals</span><span class="cl">2:58</span></div>'
def pb(main,ctl,prog=True):
    pg='<div class="prog"><div class="seek"><div class="track" role="progressbar" aria-valuenow="34" aria-valuemin="0" aria-valuemax="100"><i></i></div><a class="knob" href="#" role="slider" aria-label="Seek" aria-valuenow="34"></a></div><span>1:00 of 2:58</span></div>' if prog else ''
    return f'<main class="screen"><div class="pwrap"><a class="rb back" href="#" aria-label="Back to shelf">{ic("back",36,4,"flip")}</a><h1 class="ttl ptitle" style="font-size:28px;line-height:36px">The number seven song</h1>{main}<div class="band">{chan()}{pg}{ctl}</div></div></main>'
playbtn=lambda ico,lab:f'<div class="ctl"><a class="lab" href="#" aria-label="{lab}"><span class="rb big-play">{ic(ico,56,4.5)}</span>{lab}</a></div>'
body=pb(f'<div class="yt" role="img" aria-label="Video: The number seven song">{art("blocks","5,6,7")}</div>',playbtn('pause','Pause'))
w('child-player',page('child-player',body,CSS_C+'.yt{border:3px solid #fff;border-radius:0;overflow:hidden}',"child",'en','ltr','','Player'))
body=pb(f'<div class="thumb">{art("blocks","5,6,7")}</div>',playbtn('play','Resume'),prog=False).replace('<span class="cl">2:58</span>','<span class="cl">Paused</span>')
w('child-paused',page('child-paused',body,CSS_C,'child','en','ltr','','Paused'))
# all done
def ch(cls,icn,lab): return f'<a class="ch {cls}" href="#"><span class="rb">{ic(icn,52,3)}</span>{lab}</a>'
chs=ch('again','replay','Again')+ch('pick','pictures','Pick another')+ch('rest','sleep','Rest')
def alldone(series=False):
    if series:
        top=f'<img class="tm" src="../assets/teemu/teemu-waving.png" alt="Teemu waves"><h1 class="t">All done</h1>'
        mid='<a class="nq big" href="#">Next episode</a>'
    else:
        top=f'<img class="tm" src="../assets/teemu/teemu-waving.png" alt="Teemu waves"><h1 class="t">All done</h1>'
        mid=f'<div class="vt"><div class="th">{art("blocks","5,6,7")}</div><span>The number seven song</span></div>'
    return f'<main class="screen ad"><div class="confetti" aria-hidden="true">'+'<i></i>'*8+f'</div><div class="center"><section class="card row" aria-label="All done">{top}<div class="right">{mid}<div class="choices">{chs}</div></div></section></div></main>'
w('child-all-done',page('child-all-done',alldone(),CSS_C,'child','en','ltr','','All done'))
w('child-all-done-next',page('child-all-done-next',alldone(True),CSS_C+'@media (orientation:landscape) and (min-width:900px){.card.row{max-width:760px}}','child','en','ltr','','All done with Next episode'))
body=f'<main class="screen big">{bar("Ali\'s shelf",hold=True)}<div class="stage"><div class="grid" role="list">{cells(CH)}</div></div>{pager(3,0)}</main>'
w('child-gate-hold',page('child-gate-hold',body,CSS_C,'child','en','ltr','','Parent gate: hold the lock'))
body=f'''<main class="screen">{bar("",av=False)}
<div class="center" style="align-items:center"><div class="restc"><div class="sky3"><img class="s2" src="../assets/teemu/star.png" alt=""><svg viewBox="0 0 24 24" aria-hidden="true" style="width:clamp(96px,14vh,160px);height:auto"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="#EFAF22"/></svg><img src="../assets/teemu/star.png" alt=""></div><img class="tm" src="../assets/teemu/teemu-waving.png" alt="Teemu waves goodbye">
<span class="zz" style="margin-left:150px;margin-top:-30px" aria-hidden="true">z</span><span class="zz b" style="margin-left:190px;margin-top:-70px" aria-hidden="true">z</span><h1 class="ttl disp">Time for a rest</h1><p class="f" style="font-size:24px;line-height:32px;font-weight:500">The screen is resting now</p></div></div></main>'''
w('child-rest',page('child-rest',body,CSS_C,'child','en','ltr','night','Time for a rest'))
body=f'''<main class="screen">{bar("")}
<div class="center" style="flex-direction:column;gap:32px;align-items:center;justify-content:center"><div class="bubble"><span style="display:grid;place-items:center;width:72px;height:72px;border-radius:50%;background:var(--turq);flex:none;color:var(--blue-d)">{ic("adult",44,2.5)}</span><span>Ask a grown-up to add videos</span></div>
<img src="../assets/teemu/teemu-pointing.png" alt="Teemu points at the sign" style="height:clamp(160px,36vh,360px);width:auto"></div></main>'''
w('child-empty',page('child-empty',body,CSS_C,'child','en','ltr','','Empty shelf'))
exec(open(HERE+'/gen_parent.py').read())

exec(open(HERE+'/gen_reel.py').read())
exec(open(HERE+'/gen_motion.py').read())
