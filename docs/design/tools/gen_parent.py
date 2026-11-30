# ---------- parent ----------
def papp(active,content,sub='',packs=False):
    items=[('library','Library','library'),('add','Add link','link'),('clips','Shorts','clipsic'),('kids','Children','users')]+([('packs','Packs','pack')] if packs else [])
    nav=''.join(f'<a href="#" class="{"on" if k==active else ""}" aria-label="{l}"><span class="pill">{ic(i,24,1.75)}</span>{l}</a>' for k,l,i in items)
    return f'''<div class="app"><header class="appbar"><span class="pav hide-s" style="width:48px;height:48px;background-size:76px auto;background-position:-5px 5px" role="img" aria-label="Teemu"></span><span class="name" style="display:flex;gap:8px;align-items:center">{ic("lock",24,2)}Parent area</span><span class="sp"></span><a class="btn go" href="#"><span class="wide">Back to child mode</span><span class="narrow">Child mode</span></a></header>
<main class="content"><div class="col">{content}</div></main><nav class="nav" aria-label="Parent area">{nav}</nav></div>'''
def trow(kind,t,meta,extra='',warn=None,tag=None):
    wn=f'<div class="warn"><span class="badge">{ic("caution",16,2.5)}</span><span>{warn}</span></div>' if warn else ''
    tg=f' <span class="tag">{tag}</span>' if tag else ''
    return f'<div class="row"><div class="th">{art(kind)}</div><div class="tx"><div class="h3">{t}</div><div class="sm mut">{meta}{tg}</div>{wn}</div><a class="ib" href="#" aria-label="Remove {t}">{ic("trash",24,1.75)}</a></div>'
kids=''.join(f'<a class="chip{" sel" if i==0 else ""}" href="#">{ic("check",18,2.5) if i==0 else ""}{n}</a>' for i,n in enumerate(['Zara','Ali','Maryam','Hamza']))
lib=f'''<div class="hdr"><div><h1 class="h1">Library</h1><p class="mut">Zara has 3 channels, 1 playlist and 2 videos</p></div><a class="btn pri" href="#">Add link</a></div>
<div class="chips" role="group" aria-label="Child">{kids}</div>
<div class="card2">{trow('blocks','Number Pals','Channel, 48 videos, 12 Shorts',tag='All videos')}{trow('hills','Story Nest','Channel, 112 videos, 30 Shorts',tag='All videos')}{trow('rainbow','Counting songs','Playlist, 12 of 40 videos',tag='Picked videos')}{trow('critter','Tiny Scientists','Channel, 36 videos',tag='All videos')}{trow('night','The number seven song','Video, 2:58')}{trow('waves','Rainy day stories','Video, 5:10',warn='Cannot play. The owner turned off embedding. Remove it or add another link.')}</div>'''
w('parent-library',page('parent-library',papp('library',lib),CSS_P,'parent','en','ltr','','Library'))
add=f'''<div><h1 class="h1">Add a link</h1><p class="mut">Paste a YouTube channel, playlist or video link</p></div>
<div class="fld"><label for="u">Link</label><div class="inp foc" id="u"><span class="v">youtube.com/@story-nest</span><a class="btn lnk" href="#">Paste</a></div></div>
<section class="cardp" aria-label="What we found" style="display:flex;gap:16px;align-items:center"><div style="width:72px;height:72px;border-radius:50%;overflow:hidden;flex:none">{art('hills')}</div><div style="min-width:0"><span class="tag">{ic("check",14,3)}Channel found</span><div class="h2" style="margin-top:4px">Story Nest</div><div class="sm mut">112 videos. Latest video 3 days ago</div></div></section>
<div class="fld" role="radiogroup" aria-label="Which videos"><span class="h3">Which videos can Zara watch</span>
<div class="opt sel" role="radio" aria-checked="true" tabindex="0"><span class="tick">{ic("check",16,3.5)}</span><span><b class="h3">All videos</b><br><span class="sm mut">New videos from this channel appear on the shelf by themselves</span></span></div>
<div class="opt" role="radio" aria-checked="false" tabindex="0"><span class="tick"></span><span><b class="h3">Pick videos</b><br><span class="sm mut">Choose each video. New videos stay hidden until you approve them</span></span></div></div>
<div class="fld"><span class="h3">Which kind</span><p class="help" style="margin-top:-4px">This channel has 48 long videos and 12 Shorts. Shorts play only in the Shorts reel</p><div class="chips" role="radiogroup" aria-label="Which kind"><a class="chip sel" href="#" role="radio" aria-checked="true">{ic("check",18,2.5)}Both</a><a class="chip" href="#" role="radio" aria-checked="false">Long videos</a><a class="chip" href="#" role="radio" aria-checked="false">Shorts</a></div></div>
<div class="fld"><span class="h3">Add to</span><div class="chips"><a class="chip sel" href="#">{ic("check",18,2.5)}Zara</a><a class="chip" href="#">Ali</a><a class="chip" href="#">Maryam</a><a class="chip" href="#">Hamza</a></div></div>
<a class="btn pri block" href="#">Approve channel</a>'''
w('parent-add-link',page('parent-add-link',papp('add',add),CSS_P,'parent','en','ltr','','Add a link'))
# profile settings
ring='<div class="ring" role="img" aria-label="22 of 60 minutes used today"><svg viewBox="0 0 128 128"><circle cx="64" cy="64" r="54" fill="none" stroke="#A7C2FB" stroke-width="14"/><circle cx="64" cy="64" r="54" fill="none" stroke="#3860C1" stroke-width="14" stroke-linecap="round" stroke-dasharray="332 340" stroke-dashoffset="170"/></svg><div class="c"><b>22</b><span>of 60 min</span></div></div>'
avs=''.join(f'<span class="a{" sel" if i==0 else ""}" style="background:{b}">{face(b,f,k).replace("<svg","<svg width=40 height=40")}{ic("check",14,3.5,"ck") if i==0 else ""}</span>' for i,(n,b,f,k) in enumerate(P))
avs=avs.replace('class="ic ck"','class="ic"').replace('<svg class="ic" ','<svg class="ic" ')
avs=''.join(f'<a class="a{" sel" if i==0 else ""}" href="#" aria-label="Avatar {i+1}" style="background:{b};width:56px;height:56px">{face(b,f,k).replace("<svg","<svg width=40 height=40")}{"<span class=ck>"+ic("check",14,3.5)+"</span>" if i==0 else ""}</a>' for i,(n,b,f,k) in enumerate(P))
ages=''.join(f'<div class="opt{" sel" if i==0 else ""}" role="radio" aria-checked="{"true" if i==0 else "false"}" tabindex="0" style="padding:{14 if i==0 else 16}px;align-items:center"><span class="tick">{ic("check",16,3.5) if i==0 else ""}</span><span><b class="h3">{a}</b><br><span class="sm mut">{d}</span></span></div>' for i,(a,d) in enumerate([('Ages 3 to 5','Little shelf: 4 big pictures a page'),('Ages 6 to 12','Big shelf: 4 to 9 pictures a page')]))
def tg(on,label,help):
    return f'<div class="sw"><span><span class="h3">{label}</span><br><span class="sm mut">{help}</span></span><a class="tgl{"" if on else " off"}" href="#" role="switch" aria-checked="{"true" if on else "false"}" aria-label="{label}"><span class="tr"><i>{ic("check",14,3.5) if on else ""}</i></span><b>{"On" if on else "Off"}</b></a></div>'
def stp(label,help,val):
    return f'<div class="fld"><span class="h3">{label}</span><p class="help" style="margin-top:-4px">{help}</p><div class="stp"><a class="sb" href="#" aria-label="Less">{ic("plus",24,2).replace("M12 5v14M5 12h14","M5 12h14")}</a><span class="v">{val}</span><a class="sb" href="#" aria-label="More">{ic("plus",24,2)}</a></div></div>'
def chipset(label,help,opts,sel):
    return f'<div class="fld"><span class="h3">{label}</span><p class="help" style="margin-top:-4px">{help}</p><div class="chips" role="radiogroup" aria-label="{label}">'+''.join(f'<a class="chip{" sel" if o==sel else ""}" href="#" role="radio" aria-checked="{"true" if o==sel else "false"}">{ic("check",18,2.5) if o==sel else ""}{o}</a>' for o in opts)+'</div></div>'
st=f'''<div class="hdr"><div><h1 class="h1">Zara</h1><p class="mut">Child profile and time limit</p></div><a class="btn pri" href="#">Save settings</a></div>
<div class="two l"><div class="col" style="gap:24px"><div class="fld"><label for="n">Name</label><div class="inp" id="n"><span class="v">Zara</span></div></div><div class="fld"><span class="h3">Picture</span><div class="avs">{avs}</div></div><div class="fld" role="radiogroup" aria-label="Age band"><span class="h3">Age</span>{ages}</div></div>
<div class="col" style="gap:24px"><section class="cardp" style="display:flex;gap:16px;align-items:center" aria-label="Today">{ring}<div><h2 class="h2">Today</h2><p class="mut sm">Time counts only while a video plays</p></div></section>
<div class="fld"><span class="h3">Daily time limit</span><div class="stp"><a class="sb" href="#" aria-label="Less time">{ic("plus",24,2).replace("M12 5v14M5 12h14","M5 12h14")}</a><span class="v">60 min</span><a class="sb" href="#" aria-label="More time">{ic("plus",24,2)}</a></div></div>
{tg(True,'Show captions','Words appear under the picture when the video has them')}{tg(False,'Play in order','Adds a Next episode button on the All done card')}{tg(False,'Less motion','Teemu and the tiles keep still. Also follows the phone setting')}<h2 class="h2" style="margin-top:8px">Shorts</h2>{tg(True,'Shorts','Off until you turn it on. Zara sees a Shorts tile first on the shelf')}{stp('Shorts each session','Then a "That’s all" card','10 Shorts')}{stp('Shorts each day','Counts toward the daily limit too','15 min')}{stp('Rest between sessions','The Shorts tile sleeps for this long','30 min')}{chipset('Breathe break','A short pause after this many Shorts',['Off','3','5','10'],'Off')}{chipset('Order','Only your approved Shorts','My order|Shuffle'.split('|'),'My order')}{tg(False,'Watch the reel again','Adds Again on the last card')}<div class="cardp"><b class="h3">Today</b><p class="sm mut">4 Shorts, 6 minutes. See the last 7 days in the list below</p></div></div></div>'''
w('parent-profile-settings',page('parent-profile-settings',papp('kids',st),CSS_P,'parent','en','ltr','','Child profile'))
# packs
def pk(t,meta,kinds,tag):
    return f'<article class="card2 pack"><div class="packart">{"".join(f"<div>{art(k)}</div>" for k in kinds)}</div><div class="pb"><h2 class="h2">{t}</h2><p class="mut sm"><span class="tag">{tag}</span> {meta}</p><div class="prow" style="margin-top:auto"><a class="btn sec" href="#" style="flex:1">Preview pack</a><a class="btn pri" href="#" style="flex:1">Add pack</a></div></div></article>'
packs=f'''<div><h1 class="h1">Starter packs</h1><p class="mut">Add a set of channels in one tap. You can remove any channel later</p></div>
<div class="banner">{ic("info",24,2)}<span class="sm">These names are placeholders. Real packs will list channels the Taleemabad team has checked.</span></div>
<div class="chips"><a class="chip sel" href="#">{ic("check",18,2.5)}All</a><a class="chip" href="#">Urdu</a><a class="chip" href="#">English</a></div>
<div class="grid2">{pk('Urdu stories pack','8 channels. Ages 3 to 8',['hills','night','flower','critter'],'Urdu')}{pk('Counting and numbers pack','6 channels. Ages 3 to 6',['blocks','rainbow','letters','train'],'English')}{pk('Science at home pack','7 channels. Ages 6 to 12',['critter','waves','hills','blocks'],'English')}{pk('Nursery songs pack','9 channels. Ages 3 to 5',['waves','rainbow','night','flower'],'Urdu and English')}</div>'''
w('parent-starter-packs',page('parent-starter-packs',papp('packs',packs,packs=True),CSS_P,'parent','en','ltr','','Starter packs'))
# pin gate
def padh(n=2,title='Enter your PIN',sub='This area is for grown-ups'):
    d=''.join(f'<span class="pd{" f" if i<n else ""}"></span>' for i in range(4))
    keys=''.join(f'<a class="key" href="#" aria-label="{k}">{k}</a>' for k in '123456789')+f'<span></span><a class="key" href="#" aria-label="0">0</a><a class="key n" href="#" aria-label="Delete digit">{ic("backspace",28,2)}</a>'
    return d,keys
d,keys=padh()
g=f'''<main class="gate"><div class="lk">{ic("lock",32,2)}</div><div class="tc"><h1 class="h1">Enter your PIN</h1><p class="mut">This area is for grown-ups</p></div><div class="pinrow" role="img" aria-label="2 of 4 digits entered">{d}</div><div class="pad">{keys}</div>
<div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:center"><a class="btn sec" href="#">Use fingerprint</a><a class="btn lnk" href="#">Reset PIN</a><a class="btn out" href="#">Back to child mode</a></div></main>'''
w('parent-pin-gate',page('parent-pin-gate',g,CSS_P,'parent','en','ltr','','PIN gate'))
g=f'''<main class="gate"><div class="lk">{ic("lock",32,2)}</div><div class="tc"><h1 class="h1">Reset your PIN</h1><p class="mut">Type the recovery code you saved when you made your PIN</p></div>
<div class="fld" style="width:100%;max-width:420px"><label for="rc">Recovery code</label><div class="inp foc" id="rc" style="font:600 20px Poppins,sans-serif;letter-spacing:.08em"><span class="v">K7QM-4XWD-9P</span></div><p class="help">12 letters and numbers</p></div>
<a class="btn pri block" href="#" style="max-width:420px">Check code</a><a class="btn sec block" href="#" style="max-width:420px">Use phone lock screen</a><a class="btn out" href="#">Back to PIN</a></main>'''
w('parent-pin-reset',page('parent-pin-reset',g,CSS_P,'parent','en','ltr','','Reset PIN'))
# onboarding
def onb(n,content,primary):
    return f'''<main class="gate" style="justify-content:flex-start"><div style="width:100%;max-width:560px;display:flex;flex-direction:column;gap:24px"><div style="display:flex;align-items:center;gap:12px"><span class="pav" style="width:48px;height:48px;background-size:76px auto;background-position:-5px 5px" role="img" aria-label="Teemu"></span><span class="sm mut">Step {n} of 3</span></div><div class="steps" role="img" aria-label="Step {n} of 3">{"".join(f'<i class="{"on" if i<n else ""}"></i>' for i in range(3))}</div>{content}<a class="btn pri block" href="#">{primary}</a></div></main>'''
tgl_onb='<div class="sw"><span><span class="h3">Use fingerprint or face</span><br><span class="sm mut">Optional. Off by default</span></span><a class="tgl off" href="#" role="switch" aria-checked="false" aria-label="Use fingerprint or face"><span class="tr"><i></i></span><b>Off</b></a></div>'
def boxes(n):
    return '<div class="pinrow" style="justify-content:flex-start">'+''.join(f'<span class="inp{" foc" if i==n else ""}" style="width:56px;height:56px;justify-content:center;font:600 28px Fredoka,sans-serif">{"•" if i<n else ""}</span>' for i in range(4))+'</div>'
s1=f'''<div><h1 class="h1">Make a PIN</h1><p class="mut">Choose 4 to 6 digits. You need them to open the parent area</p></div><div class="fld"><span class="h3">PIN</span>{boxes(4)}</div><div class="fld"><span class="h3">Repeat PIN</span>{boxes(2)}</div>{tgl_onb}<div class="banner">{ic("info",24,2)}<span class="sm">You get a recovery code next. Keep it somewhere safe.</span></div>'''
w('parent-onboarding-1',page('parent-onboarding-1',onb(1,s1,'Save PIN'),CSS_P,'parent','en','ltr','','Onboarding 1'))
s2=f'''<div><h1 class="h1">Add a child</h1><p class="mut">The age sets how big the pictures are</p></div><div class="fld"><label for="n">Name</label><div class="inp foc" id="n"><span class="v">Zara</span></div></div><div class="fld" role="radiogroup" aria-label="Age band"><span class="h3">Age</span>{ages}</div>'''
w('parent-onboarding-2',page('parent-onboarding-2',onb(2,s2,'Save child'),CSS_P,'parent','en','ltr','','Onboarding 2'))
s3=f'''<div><h1 class="h1">Add first videos</h1><p class="mut">Zara sees only what you approve</p></div><div class="fld"><label for="u">Paste a link</label><div class="inp" id="u"><span class="v mut">youtube.com/@channel</span><a class="btn lnk" href="#">Paste</a></div><p class="help">A channel, playlist or video link. You can also share a link from the YouTube app.</p></div><a class="btn lnk" href="#" style="align-self:flex-start">Skip for now</a>'''
w('parent-onboarding-3',page('parent-onboarding-3',onb(3,s3,'Finish setup'),CSS_P,'parent','en','ltr','','Onboarding 3'))
print(len(os.listdir(OUT)))

pp=f'''<main class="gate" style="justify-content:center"><div style="width:100%;max-width:520px;display:flex;flex-direction:column;align-items:center;gap:24px;text-align:center"><img src="../assets/teemu/teemu-presenting.png" alt="" style="height:140px;width:auto"><h1 class="h1">Pin Teemu Shelf to help your child stay here</h1><p class="mut">Android will ask you to confirm. While the app is pinned, other apps do not open. Pinning can be undone by holding Back and Overview, so it helps but does not guarantee.</p>
<div class="banner" style="text-align:start;width:100%">{ic("caution",24,2)}<span class="sm">Without pinning, links inside the YouTube player can open the YouTube app.</span></div>
<a class="btn pri block" href="#">Pin and start</a><a class="btn sec block" href="#">Start without pinning</a></div></main>'''
w('parent-pin-prompt',page('parent-pin-prompt',pp,CSS_P,'parent','en','ltr','','Pin kid mode'))
