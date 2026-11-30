# Motion demo pages (page turn and tile-to-player). Run through gen.py. Output: docs/design/motion/demos/
os.makedirs(D+'/motion/demos',exist_ok=True)
def wd(n,html): open(D+'/motion/demos/'+n+'.html','w').write(html.replace('../assets/','../../assets/'))
DEMO_CSS=CSS_C+'''
.pages{position:relative;width:100%;perspective:900px}
.pages .pb{position:absolute;left:0;top:0;width:100%;opacity:0;transform:translateX(60%) rotateY(-18deg) scale(.9);animation:pagein2 520ms var(--ease) 2600ms forwards}
.pages .pb>.cell{animation:none}
.pages .pa{animation:pageout2 520ms var(--ease) 2600ms forwards}
@keyframes pageout2{to{transform:translateX(-60%) rotateY(18deg) scale(.9);opacity:0}}
@keyframes pagein2{to{transform:none;opacity:1}}
.dots .d1{animation:d1off 300ms var(--ease) 2700ms forwards}.dots .d2{animation:d2on 300ms var(--ease) 2700ms forwards}
@keyframes d1off{to{width:16px;background:var(--blue-l)}}@keyframes d2on{to{width:48px;background:#fff}}
.layer{position:absolute;inset:0}
'''
dts='<div class="dots" role="img" aria-label="Page 1 of 3"><span class="dot on d1"></span><span class="dot d2"></span><span class="dot"></span></div>'
pg=f'<div class="pager"><span class="arrow pv off" aria-hidden="true">{ic("back",40,4.5,"flip")}</span>{dts}<a class="arrow nx" href="#" aria-label="Next page">{ic("next",40,4.5,"flip")}</a></div>'
body=f'<main class="screen big">{bar("Ali\'s shelf")}<div class="stage"><div class="pages"><div class="grid pa" role="list">{cells(CLIPS+CH[:5])}</div><div class="grid pb" role="list">{cells(CH[5:11])}</div></div></div>{pg}</main>'
wd('shelf-pageturn',page('shelf-pageturn',body,DEMO_CSS,'child','en','ltr','',"Motion demo: shelf and page turn"))
sh=f'<main class="screen big">{bar("Ali\'s shelf")}<div class="stage"><div class="grid" role="list">{cells(CLIPS+CH)}</div></div>{pager(3,0)}</main>'
pl=pb(f'<div class="yt" role="img" aria-label="Video">{art("blocks","1,2,3")}</div>',playbtn('pause','Pause')).replace('The number seven song','Counting to ten')
js="""<script>
const tile=document.querySelectorAll('#sh .cell')[1],pic=tile.querySelector('.pic'),tgt=document.querySelector('#pl .yt'),pl=document.getElementById('pl');
setTimeout(()=>tile.animate([{transform:'scale(1)'},{transform:'scale(.92)'},{transform:'scale(1)'}],{duration:240,easing:'ease-out'}),1000);
setTimeout(()=>{const a=pic.getBoundingClientRect(),b=tgt.getBoundingClientRect(),c=document.createElement('div');
c.innerHTML=pic.innerHTML;Object.assign(c.style,{position:'fixed',left:a.left+'px',top:a.top+'px',width:a.width+'px',height:a.height+'px',borderRadius:'12px',overflow:'hidden',zIndex:5});document.body.appendChild(c);
document.getElementById('sh').animate([{opacity:1},{opacity:0}],{duration:300,delay:150,fill:'forwards'});
pl.animate([{opacity:0},{opacity:1}],{duration:260,delay:420,fill:'both'});
c.animate([{left:a.left+'px',top:a.top+'px',width:a.width+'px',height:a.height+'px',borderRadius:'12px'},{left:b.left+'px',top:b.top+'px',width:b.width+'px',height:b.height+'px',borderRadius:'0px'}],{duration:520,easing:'cubic-bezier(.2,.8,.2,1)',fill:'forwards'}).onfinish=()=>setTimeout(()=>c.remove(),150);
},1300);</script>"""
body=f'<div class="layer" id="sh">{sh}</div><div class="layer" id="pl" style="opacity:0">{pl}</div>{js}'
wd('tile-to-player',page('tile-to-player',body,DEMO_CSS,'child','en','ltr','','Motion demo: tile to player'))
