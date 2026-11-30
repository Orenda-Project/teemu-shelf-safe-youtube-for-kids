# Shorts (vertical reel) screens, child and parent. Executed from gen.py after the other screens.
def reel_main(title,slides,first_use=False,count=(3,10),urdu=False,band=None):
    n,tot=count
    segs=''.join(f'<i class="{"d" if i<n-1 else ("c a1" if i==n-1 else ("n1" if i==n else ""))}"></i>' for i in range(tot))
    prog=(f'<div class="rprog" role="progressbar" aria-valuenow="{n}" aria-valuemin="1" aria-valuemax="{tot}" aria-label="Short {n} of {tot}"><div class="segs">{segs}</div>'
          f'<div class="rt"><span class="t1">{n} of {tot}</span><span class="t2">{n+1} of {tot}</span></div></div>')
    if first_use:
        prog=f'<div class="coach"><span class="hh">{ic("up",28,4)}{ic("hand",44,2.5)}</span>Swipe up here</div>'
    prev=f'<a class="rbtn" href="#" aria-label="Previous Short"><span class="rb">{ic("up",40,4)}</span><span class="lb">Previous</span></a>'
    nxt=f'<a class="rbtn" href="#" aria-label="Next Short"><span class="rb">{ic("down",40,4)}</span><span class="lb">Next</span></a>'
    return (f'<main class="screen reel"><div class="rwrap"><div class="rtop">{bar(title,back=True)}<img class="rtm" src="../assets/teemu/teemu-waving.png" alt=""></div>'
            f'<div class="rstage"><div class="rplayer" role="img" aria-label="Short: {title}">{slides}</div></div>'
            f'<div class="rband">{band if band else prev+prog+nxt}</div></div></main>')
sl=f'<div class="rs rs1">{artv("chick")}</div><div class="rs s2">{artv("fox")}</div>'
REEL_CSS=CSS_C
w('child-reel',page('child-reel',reel_main('Dancing chick',sl),REEL_CSS,'child','en','ltr','','Shorts'))
w('child-reel-first',page('child-reel-first',reel_main('Dancing chick',sl,first_use=True,count=(1,10)),REEL_CSS,'child','en','ltr','','Shorts, first use'))
# end, break, time up, empty share the All done card
def ch2(cls,icn,lab): return f'<a class="ch {cls}" href="#"><span class="rb">{ic(icn,52,3)}</span>{lab}</a>'
conf='<div class="confetti" aria-hidden="true">'+'<i></i>'*8+'</div>'
def cardscreen(top,mid,choices,extra=''):
    return f'<main class="screen ad">{extra}<div class="center"><section class="card row">{top}<div class="right">{mid}<div class="choices">{choices}</div></div></section></div></main>'
tm='<img class="tm" src="../assets/teemu/teemu-waving.png" alt="Teemu waves">'
body=cardscreen(tm+'<h1 class="t">That’s all</h1>',f'<div class="vt"><div class="th" style="aspect-ratio:4/3;width:96px">{art("clips")}</div><span>10 Shorts</span></div>',ch2('again','replay','Again')+ch2('pick','pictures','Back to shelf')+ch2('rest','sleep','Rest'),conf)
w('child-reel-end',page('child-reel-end',body,CSS_C,'child','en','ltr','','Shorts end'))
brthe=f'<div class="breath"><span class="ring r2"></span><span class="ring"></span><img src="../assets/teemu/teemu-standing-techbook.png" alt="Teemu breathes with you"></div><h1 class="t">Breathe</h1>'
body=cardscreen(brthe,'<p class="sub">Breathe in. Breathe out.</p>',ch2('again','play','Watch more')+ch2('pick','pictures','Back to shelf')+ch2('rest','sleep','Rest'))
w('child-reel-break',page('child-reel-break',body,CSS_C+'.card.row .breath{flex:1 1 0}@media (orientation:landscape) and (min-width:900px){.card.row .breath{height:100%;max-width:44%}.breath img{height:90%}}','child','en','ltr','','Break'))
body=cardscreen(tm+'<h1 class="t long">That’s all for Shorts today</h1>','<p class="sub">Your shelf videos are still here</p>',ch2('pick','pictures','Back to shelf')+ch2('rest','sleep','Rest'))
w('child-reel-timeup',page('child-reel-timeup',body,CSS_C,'child','en','ltr','','Shorts time finished'))
body=f'''<main class="screen">{bar("",back=True)}
<div class="center" style="flex-direction:column;gap:32px;align-items:center;justify-content:center"><div class="bubble"><span style="display:grid;place-items:center;width:72px;height:72px;border-radius:50%;background:var(--turq);flex:none;color:var(--blue-d)">{ic("clipsic",44,2.5)}</span><span>Ask a grown-up to add Shorts</span></div>
<img src="../assets/teemu/teemu-pointing.png" alt="Teemu points at the sign" style="height:clamp(160px,36vh,360px);width:auto"></div></main>'''
w('child-reel-empty',page('child-reel-empty',body,CSS_C,'child','en','ltr','','No clips yet'))
# ---------------- parent ----------------
def cliprow(i,t,meta,k,warn=None):
    return (f'<div class="row"><span class="pf" style="font-size:24px;line-height:32px;color:var(--blue-d);min-width:28px;text-align:center">{i}</span>'
            f'<div class="th" style="width:40px;height:72px;border-radius:8px">{artv(k)}</div><div class="tx"><div class="h3">{t}</div><div class="sm mut">{meta}</div></div><a class="ib" href="#" aria-label="Remove {t}">{ic("trash",24,1.75)}</a></div>')
rows=''.join(cliprow(i+1,t,m,k) for i,(t,m,k) in enumerate([('Dancing chick','Number Pals, 0:32','chick'),('Fox reads a book','Story Nest, 0:41','fox'),('Whale says hello','Sea Friends, 0:28','whale'),('Sleepy cat','Bedtime Moon, 0:45','cat'),('Counting balloons','Number Pals, 0:36','chick'),('Fox and the moon','Story Nest, 0:52','fox')]))
mg=f'''<div class="hdr"><div><h1 class="h1">Shorts</h1><p class="mut">Zara has 10 Shorts, in the order they play</p></div><a class="btn pri" href="#">Add link</a></div>
<div class="chips" role="group" aria-label="Child">{kids}</div>
{chipset('Order','Only your approved Shorts. Shuffle mixes them once each session',['My order','Shuffle'],'My order')}
<p class="help">My order follows your library: sources in order, then each source’s Shorts. The list is finite: after the last Short the child sees "That’s all".</p>
<div class="card2">{rows}</div>'''
w('parent-reel-manager',page('parent-reel-manager',papp('clips',mg),CSS_P,'parent','en','ltr','','Shorts manager'))
sh=f'''<div><h1 class="h1">Add a link</h1><p class="mut">Paste a YouTube channel, playlist, video or Short link</p></div>
<div class="fld"><label for="u">Link</label><div class="inp foc" id="u"><span class="v">youtube.com/shorts/dancing-chick</span><a class="btn lnk" href="#">Paste</a></div></div>
<section class="cardp" aria-label="What we found" style="display:flex;gap:16px;align-items:center"><div style="width:72px;height:128px;border-radius:12px;overflow:hidden;flex:none">{artv("chick")}</div><div style="min-width:0"><span class="tag">{ic("check",14,3)}Short found</span><div class="h2" style="margin-top:4px">Dancing chick</div><div class="sm mut">Number Pals. 0:32</div></div></section>
<div class="banner">{ic("info",24,2)}<span class="sm">A Short plays in Shorts only, one after another, in the order you set. It never appears on the shelf.</span></div>
<div class="fld"><span class="h3">Add to</span><div class="chips"><a class="chip sel" href="#">{ic("check",18,2.5)}Zara</a><a class="chip" href="#">Ali</a><a class="chip" href="#">Maryam</a><a class="chip" href="#">Hamza</a></div></div>
<a class="btn pri block" href="#">Approve Short</a>'''
w('parent-add-short',page('parent-add-short',papp('add',sh),CSS_P,'parent','en','ltr','','Add a Short'))

# Short ended: player removed, our thumbnail, Watch again, swipe hint
se=f'<div class="rs">{artv("chick")}<div class="shortend"><a class="rb" href="#" aria-label="Watch again">{ic("replay",52,4)}</a><b>Watch again</b><span class="h">Swipe for the next one</span></div></div>'
w('child-reel-short-end',page('child-reel-short-end',reel_main('Dancing chick',se),CSS_C,'child','en','ltr','','Short ended'))
# loading: our thumbnail in the player box, Teemu thinking in the band
ld=f'<div class="rs">{artv("chick")}</div>'
think='<div class="thinking"><img src="../assets/teemu/teemu-standing-techbook.png" alt="Teemu is thinking"><i></i><i></i><i></i></div>'
w('child-reel-loading',page('child-reel-loading',reel_main('Dancing chick',ld,band=think),CSS_C,'child','en','ltr','','Short loading'))
# shelf with the Shorts tile resting between sessions
body=f'<main class="screen big">{bar("Ali\'s shelf")}<div class="stage"><div class="grid" role="list">{cells(CLIPSREST+CH,False)}</div></div>{pager(3,0)}</main>'
w('child-shelf-shorts-rest',page('child-shelf-shorts-rest',body,CSS_C,'child','en','ltr','','Shorts resting'))
