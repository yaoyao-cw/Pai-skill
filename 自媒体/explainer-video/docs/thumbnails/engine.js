// Browser and Node share the same builder. No network, no dynamic HTML from brief fields.
;(function(root){
'use strict'
const layouts=[
 ['电影悬疑','Cinematic tension','#ffda26',10,7],
 ['数字冲击','Big number','#c7fa31',3,4],
 ['前后对照','Split contrast','#ffd42b',2,7],
 ['巨物反差','Scale shift','#ffda36',9,12],
 ['拆解透视','Blueprint','#62eeff',7,9],
 ['漫画冲突','Comic clash','#ffe121',10,1],
 ['极简大字','Type first','#ea3026',5,1],
 ['地图追踪','Map trail','#ffad48',9,3],
 ['微缩沙盘','Miniature','#ffda31',4,5],
 ['情绪特写','Close-up','#ffde32',1,6],
 ['手绘白板','Whiteboard','#fe4227',7,6],
 ['超现实','Surreal','#5dffdf',4,1]
].map(([name,en,color,b,c],i)=>({id:i+1,name,en,color,b,c}))
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&apos;'}[c]))
const clamp=(n,a,b,d)=>Number.isFinite(+n)?Math.max(a,Math.min(b,+n)):d
const theme=(n)=>layouts[Number(n)-1]||layouts[0]
const find=s=>(root.ThumbCases||[]).find(x=>x.slug===s||x.no===s||x.id===Number(s))
const clean=s=>String(s??'').trim().replace(/[\u0000-\u001f]/g,' ').replace(/\s+/g,' ')
function suggest(topic,evidence=''){
 const key=clean(topic),zh=/[\u3400-\u9fff]/.test(key)
 if(!key)throw Error('请输入主题 / Supply a topic')
 const h=key.toUpperCase().replace(/[?!.。！？]+$/,'')
 const subject=h.replace(/^(WHY|HOW|WHAT|WHEN|WHERE|IS|CAN|DO|DID|THE|A|AN|DOES|TO|ARE|WAS|WERE|IT|YOUR|OUR|I|WE|MY|YOU)(\s+(WHY|HOW|WHAT|WHEN|WHERE|IS|CAN|DO|DID|THE|A|AN|DOES|TO|ARE|WAS|WERE|IT|YOUR|OUR|I|WE|MY|YOU))*\s+/,'')
 const focus=zh?h.replace(/^(为什么|如何|怎样|揭秘)/,'').split(/[，。：？]/)[0]:subject.split(/\s+(?:FROM|USING|WITH|VS\.?|INTO|FOR|WITHOUT|THROUGH|BY|IN|AT)\s+/)[0]
 const nouns=zh?focus:focus.replace(/\s+(JUMP|RISE|FALL|MOVE|GROW|TURN|CHANGE|WORK|GO|WENT|GET|MAKE|BECOME|COST|CAST|DOUBLED|ROSE|DROPPED|JUMPED|TURNS|WORKS|MAKES)(\s.*)?$/,'')
 const s=nouns||focus||h
 const range=(key+' '+evidence).match(/(?:from\s+|从)([$€£]?\d[\d,.]*\s*(?:hours?|minutes?|days?|seconds?|%|kg|km|小时|分钟|天|秒)?)(?:\s*to\s*|到|至)([$€£]?\d[\d,.]*\s*(?:hours?|minutes?|days?|seconds?|%|kg|km|小时|分钟|天|秒)?)/i)
 const specific=[
 [/BLACK HOLE|黑洞/,['LIGHT BENDS HERE','BEHIND THE BLACK HOLE','WHY THAT RING?','FOLLOW THE LIGHT','THE HIDDEN SIDE'],12],
 [/SOLAR ECLIPSE|日食/,['INSIDE THE SHADOW','WHO BLOCKED THE SUN?','THE MOON MOVES IN','WHERE DAY GOES DARK','SUN. MOON. SHADOW.'],12],
 [/TIDAL (POWER|ENERGY)|潮汐发电/,['POWER FROM TIDES?','THE OCEAN BATTERY?','TIDES TO ELECTRICITY','WHAT DRIVES IT?','WHEN THE TIDE TURNS'],5],
 [/BATTERY LIFE|电池续航/,['WHAT CHANGED?','THE BATTERY TEST','HOW LONG NOW?','MORE TIME UNPLUGGED?','BATTERY LIFE?'],2]
 ].find(x=>x[0].test(h))
 // Keep phrases intact. Use open questions for drafts when a title is too long to fit.
 const generic=zh?[s+'？',s+'的秘密','看懂'+s,s+'怎么回事','揭秘'+s]:[s+'?', 'INSIDE '+s,'WHY '+s+'?',s+' EXPLAINED','BEYOND '+s]
 const questions=zh?['哪里变了？','看出区别了吗？','接下来呢？','为什么？','你发现了吗？']:['WHAT CHANGED?','SPOT THE DIFFERENCE?','WHAT HAPPENS NEXT?','BUT WHY?','DID YOU NOTICE?']
 const hooks=[...new Set([...(range?[(range[1].trim()+' → '+range[2].trim()).toUpperCase()]:[]),...(!zh&&specific?specific[1]:[]),...generic,h+'?',...questions])].filter(t=>t.length<=100).slice(0,5)
 let layout=range?3:specific?.[2]||(/VS\b|BEFORE|AFTER|对比/.test(h)?3:/\d/.test(h)?2:/MAP|BORDER|ROUTE|地图/.test(h)?8:/ENGINE|INSIDE|CHIP|CIRCUIT|结构/.test(h)?5:/CODE|APP|CLI|开发/.test(h)?7:/SPACE|STAR|PLANET|宇宙/.test(h)?12:1)
 return {topic:key,evidence:clean(evidence)||key,title:key,hooks,layout}
}
// Match the palette of each illustrated plate. Projects store user overrides separately.
function accent(p,id){
 if(p.no==='014'&&+id===6)return '#ff311b'
 if(p.no==='004')return ({1:'#ffcf19',10:'#24faff',7:'#1045e2',6:'#ff3925',9:'#ffbe41',12:'#ffcd79'})[id]||theme(id).color
 const palette={'001':[7,'#104bef'],'005':[9,'#9bff38'],'024':[7,'#e3440b'],'085':[12,'#ffc344'],'089':[4,'#ffcf18'],'118':[4,'#ffe924']}
 const pair=palette[p.no]
 return pair&&pair[0]===+id?pair[1]:theme(id).color
}
// Match each composition to a particular negative space, independently of its copy.
const directions={
 '004':{styles:[1,10,7,6,9,12],hooks:[0,3,1,2,0,4],extra:{2:0,3:1,4:5,5:2,8:4,11:2}},
 '014':{styles:[6,10,1],hooks:[0,1,2],extra:{2:2,3:1,4:0,5:2,7:2,8:2,9:2,11:2,12:2}}
}
function plateFor(p,id){
 const d=directions[p.no],preferred=d.styles.indexOf(id)
 return preferred>=0?preferred:d.extra[id]
}
function options(p){
 if(p.bases)return directions[p.no].styles
 const ref=find(p.no), lead=ref?.layout||p.candidates[0].layout
 if(p.art)return [lead]
 const styles=[lead,theme(lead).b,theme(lead).c]
 const shots=ref?.shots||[1,0,2]
 return styles.slice(0,Math.max(1,Math.min(shots.length,p.frames.length)))
}
function arranged(p,c,id){
 if(id===c.layout&&(c.fixed||!p.bases||plateFor(p,id)===c.plate))return c
 const out={...c,layout:id,color:accent(p,id)}
 if(c.fixed||!p.no)return out
 if(p.bases){
  const plate=plateFor(p,id),d=directions[p.no]
  if(c.followHook&&d.styles.includes(id))out.hook=p.hooks[d.hooks[plate]]
  return {...out,art:true,plate,zoom:1,pan:50,focus:50,fullComic:id===6}
 }
 if(p.times||p.art)return out
 const ref=find(p.no), preferred=options(p), rank=preferred.indexOf(id)
 if(!ref||!p.frames.length)return out
 const shots=ref.shots||[1,0,2]
 const frame=shots[(rank<0?id:rank)%shots.length]
 if(!p.frames[frame])return out
 return {...out,frame,art:false,pan:50,focus:18,zoom:[1,4,10,12].includes(id)?1.05:1.24}
}
function plan(brief={},frames=[],art=''){
 const ref=find(brief.case||brief.no||brief.slug)
 if(brief.case&&!ref)throw Error('Unknown case')
 const style=brief.reference?find(brief.reference):null
 if(brief.reference&&(!style||ref||!clean(brief.topic)))throw Error('Choose a reference and a new topic without a demo case')
 const source={...(ref||suggest(brief.topic,brief.evidence)),...brief}
 if(style&&!brief.layout)source.layout=directions[style.no]?.styles[0]||style.layout
 const hooks=Array.isArray(source.hooks)?source.hooks.map(clean):[]
 if(hooks.length!==5||new Set(hooks).size!==5||hooks.some(h=>!h||h.length>100))throw Error('Provide five distinct short hooks')
 const bases=art&&ref?.plates&&root.ThumbFrames?.[ref.no+'-art']?.[0]===art?root.ThumbFrames[ref.no+'-art']:null
 const a=theme(source.layout), ids=source.layouts||(bases?directions[ref.no].styles.slice(0,3):[a.id,a.b,a.c])
 if(ids.length!==3||ids.some(i=>!layouts[i-1])||new Set(ids.map(Number)).size<3)throw Error('Choose three distinct layouts (1–12)')
 const candidates=ids.map((id,i)=>({
  layout:+id,hook:hooks[i],color:accent(ref||style||{},id),frame:[1,0,2][i]%Math.max(1,frames.length),
  zoom:1,pan:50,focus:50,art:!!art
 }))
 if(bases)candidates.forEach(c=>{
  c.plate=plateFor(ref,c.layout)
  if(!brief.layouts&&!brief.hooks){c.followHook=true;c.hook=hooks[directions[ref.no].hooks[c.plate]]}
 })
 // One clean illustration supports copy tests. Never pad it with captioned demo frames.
 if(!bases&&art&&ref&&art===root.ThumbFrames?.[ref.no+'-art']?.[0]&&!brief.layouts&&!brief.variants){
  const {layout,color}=candidates[0]
  candidates.forEach(c=>Object.assign(c,{fixed:true,layout,color}))
 }
 // Crop typical caption strips from bundled preview frames only. All crops are reversible.
 if(ref&&!art&&frames===root.ThumbFrames?.[ref.no]){
  for(const c of candidates){
   c.zoom=[1,4,10,12].includes(c.layout)?1.05:1.24
   c.focus=18
  }
  // Select the switch, cup and receipt rather than secondary labels in these previews.
  const crops={'014':[6,0,1.83,76,86],'015':[10,0,1.25,39,97],'016':[2,1,1.32,86,29]}
  const crop=crops[ref.no]
  if(crop&&candidates[0].layout===crop[0]){
   const [,frame,zoom,pan,focus]=crop
   Object.assign(candidates[0],{frame,zoom,pan,focus})
  }
 }
 if(style)for(const c of candidates)if(c.layout===6)c.fullComic=true
 return {version:1,time:source.time||'2:10',no:ref?.no||'',...(style?{reference:style.no}:{}),topic:clean(source.topic),title:clean(source.title),evidence:clean(source.evidence),hooks,frames,art,...(bases?{bases}:{}),candidates,selected:0,vertical:false}
}
function prompt(p,c=p.candidates[p.selected]){
 const style=find(p.reference||p.no),recipe=style&&root.ThumbRecipes?.recipe(style,false)
 const wide=c.layout===6&&(c.fullComic||style?.no==='014')
 const space=wide?'Compose the action and reaction below a clean top 30 percent. Use expressive ink strokes and a textured halftone background.':c.layout===10?'Keep the bottom quarter clear.':c.layout===4?'Keep the top third clear.':'Keep the subject to the right. Leave the left 42 percent clear.'
 return ['Create one polished, text-free editorial YouTube thumbnail base plate, '+(p.vertical?'portrait 9:16.':'landscape 16:9.'),
 'Subject: '+clean(p.topic)+'. Scene evidence: '+clean(c.evidence||p.evidence)+'.',
 recipe&&c===p.candidates[0]?recipe.name+'. '+recipe.idea.replace(' Emphasize a verb at the top.',''):'',
 theme(c.layout).en+' composition. Freeze one decisive visible moment. Use one striking silhouette, careful perspective, strong edge lighting, sculpted shadows and color contrast readable at 168px. '+(p.vertical?'Keep subjects together in the upper middle. Leave the lower middle clear.':space),
 'No text, lettering, labels, captions, numbers, watermarks, interface, logos, border or split mockups. Do not add facts or outcomes absent from the supplied scene.'].join('\n')
}
const repeat=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('')
const validImage=s=>typeof s==='string'&&/^data:image\/(?:jpeg|png|webp);base64,[a-zA-Z0-9+/=]+$/.test(s)
const color=v=>/^#[\da-f]{6}$/i.test(v)?v:'#ffdd30'
const path=(d,f,s='none',w=0,a='')=>'<path d="'+d+'" fill="'+f+'" stroke="'+s+'" stroke-width="'+w+'" '+a+'/>'
const circle=(x,y,r,f,s='none',w=0)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+f+'" stroke="'+s+'" stroke-width="'+w+'"/>'
const rect=(x,y,w,h,f,rx=0)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+rx+'" fill="'+f+'"/>'
function vector(p,accent){
 const text=(p.topic+' '+p.evidence).toUpperCase(),c=accent
 const grid=repeat(14,i=>path('M'+(i*64-120)+' -80v900 M-120 '+(i*64-80)+'h900','none','#164865',1))
 let body=''
 if(/BLACK HOLE|\bSPACE\b|ECLIPSE|\bSTAR\b|宇宙|黑洞|日食/.test(text)){
 body=repeat(126,i=>circle(i*277%864-110,i*i*43%752,1+(i%4)*0.4,'#b4e3ff'))+'<g transform="rotate(-19 320 350)">'+circle(320,350,310,'url(#orb)')+circle(320,350,180,'#03030b','#fff6cc',9)+repeat(23,i=>'<ellipse cx="320" cy="355" rx="'+(245+i*11)+'" ry="'+(20+i*3)+'" stroke="'+(i%2?c:'#fffbe9')+'" stroke-width="3" fill="none" opacity="'+(1-i/25)+'"/>')+path('M143 325A178 178 0 0 1 497 325L495 363Q334 312 145 363Z','#02030a')+'</g>'
 }else if(/BATTERY|POWER BANK|电池/.test(text)){
 body='<g transform="rotate(16 330 350)">'+rect(268,78,124,74,'url(#steel)',19)+rect(166,124,328,507,'url(#steel)',57)+rect(192,150,276,454,'#061219',38)+repeat(6,i=>rect(205,528-i*71,250,57,i<4?'url(#bright)':'#293844',12))+path('M370 165L202 412H311L271 567L452 322H337Z','#fff','#0f242e',9)+'</g>'
 }else if(/VAULT|金库/.test(text)){
 body=circle(320,360,284,'url(#steel)')+circle(320,360,251,'#0d1c2b','#04070c',12)+repeat(20,i=>'<g transform="rotate('+i*18+' 320 360)">'+circle(320,134,11,'url(#steel)')+'</g>')+circle(320,360,168,'none','url(#steel)',26)+repeat(6,i=>rect(307,160,26,200,'url(#steel)',10).replace('/>',' transform="rotate('+i*60+' 320 360)"/>'))+circle(320,360,62,'url(#steel)')+rect(-150,468,1000,10,'#fa2030')+rect(-150,470,1000,3,'white')
 }else if(/\bCLI\b|TERMINAL|COMMAND|代码|终端/.test(text)){
 body=rect(18,154,608,412,'#0a1621',28)+rect(18,154,608,64,'#24425b',18)+repeat(3,i=>circle(58+i*37,187,11,['#ff6157','#fcca41','#36dc68'][i]))+path('M95 280L189 372L95 464M230 470H405','none',c,39)
 }else{
 const cube=(x,y,z,width,i)=>'<g transform="translate('+x+' '+y+') scale('+width/220+')">'+path('M0 0l220 -110 220 110 -220 110Z',i?'url(#bright)':'#80d4ff')+path('M0 0l220 110v'+z+'L0 '+z+'Z',i?'#367fa5':'#1b577b')+path('M440 0l-220 110v'+z+'l220 -110Z',i?'#104464':'#082c4d')+path('M0 0l220 110 220 -110M220 110v'+z,'none','#bafaff',3)+'</g>'
 body=path('M90 205V513M320 310V640M553 220V524','none',c,3,'stroke-dasharray="7 11"')+cube(35,506,40,285,0)+cube(35,352,42,285,0)+cube(35,190,47,285,1)+cube(185,155,65,135,0)
 }
 return '<g id="vector-art">'+rect(-180,-100,1080,1000,'url(#back)')+grid+body+'</g>'
}
function lines(h,wide){
 const s=clean(h)
 if(!s)return []
 if(wide&&s==='TRACE THE SIGNAL')return [s]
 if(!wide&&s==='ONE KEY DOWN')return ['ONE','KEY','DOWN']
 if(!wide&&s==='WHERE DOES IT GO?')return ['WHERE','DOES','IT GO?']
 if(s==='TWO KEYS. FIVE PATHS.')return wide?[s]:['TWO KEYS.','FIVE','PATHS.']
 if(!wide&&s==='ONE STEP TOO FAR')return ['ONE','STEP','TOO FAR']
 const phrases=new Map([
  ['CODE TO PRODUCT FILM',['CODE TO','PRODUCT','FILM']],
  ['JUST HIT ENTER',['JUST HIT','ENTER']],
  ['$400 TO $908?!',['$400','TO $908?!']],
  ['THE MIDNIGHT WIRE',['THE','MIDNIGHT','WIRE']],
  ['YOUR APP IN 3D',['YOUR APP','IN 3D']],
  ['COMMITS BUILT THIS',['COMMITS','BUILT THIS']],
  ["THAT'S THE BACK?!",["THAT'S","THE BACK?!"]],
  ['THIS CUBE IS $1M',['THIS CUBE IS','$1M']],
  ['5 cm TOPPLES THIS?',['5 cm','TOPPLES THIS?']]
 ])
 if(!wide&&phrases.has(s))return phrases.get(s)
 if(!wide&&s==='A WAR OVER THIS?!')return ['A WAR','OVER THIS?!']
 const zh=/[\u3400-\u9fff]/.test(s)
 const words=zh?Array.from(s):s.split(' ')
 if(words.length===1||s.length<=(zh?5:wide?15:7))return [s]
 const join=zh?'':' ',n=words.length
 const max=Math.min(n,wide?2:3)
 let best=[s],score=Infinity
 function split(from,arr){
  if(arr.length===max)return
  for(let i=from+1;i<=n;i++){
   const next=[...arr,words.slice(from,i).join(join)]
   if(i!==n){if(next.length<max)split(i,next);continue}
   const lens=next.map(x=>x.length),long=Math.max(...lens)
   const weight=long*2+next.length*(wide?8:zh?2:4)+Math.max(0,long-Math.min(...lens))*.45+next.filter(x=>/^(A|AN|OF|THE|TO|IN|VS|OR|→)$/.test(x)).length*12
   if(weight<score){best=next;score=weight}
  }
 }
 split(0,[])
 return best
}
function lettering(h,box,style,accent,light){
 const [x,y,w,H]=box,portrait=y>1000,wide=w>H*1.8&&!portrait
 const split=clean(h).split(' ')
 if(style===6&&wide&&split.length===3&&split.every(t=>/^[A-Z'!?-]{2,9}$/.test(t))){
  const weights=split.map(s=>Math.max(1.7,s.length-.3)),width=w-68,total=weights.reduce((a,b)=>a+b)
  const stress=/^(FOR|IN|TO|ON|AT|BY|THE|OF|A|AN|AND|IS|IT|MY|YOUR|OR|WITH)$/.test(split[1])?0:1
  let left=x+5,underline=''
  const texts=split.map((word,i)=>{
   const span=weights[i]*width/total,ink=i===stress?accent:'#fffdf5'
   const tx=left,ty=y+H*.85+12
   if(i===stress)underline=path('M'+(tx-8)+' '+(ty+16)+'q'+span*.52+' -23 '+span+' -9q-'+span*.5+' 0 -'+span+' 26Z',accent)
   left+=span+25
   return '<text transform="translate('+tx+' '+ty+') skewX(-11)" font-family="Impact, Haettenschweiler, Arial Black, sans-serif" font-weight="900" font-size="'+H+'" textLength="'+span+'" lengthAdjust="spacingAndGlyphs" fill="'+ink+'" stroke="#0a0806" stroke-width="8" paint-order="stroke">'+esc(word)+'</text>'
  }).join('')
  return '<g id="type" stroke-linejoin="round" transform="rotate(-1.3 640 105)">'+texts+underline+'</g>'
 }
 const parts=(portrait||style===6&&!wide)&&split.length===2&&split.every(t=>t.length>1)?split:lines(h,wide)
 if(!parts.length)return ''
 const font=style===11?'Marker Felt, Chalkboard SE, Comic Sans MS, cursive':'Impact, Haettenschweiler, Arial Black, DejaVu Sans, sans-serif'
 const zh=/[\u3400-\u9fff]/.test(h)
 const factor=zh?1:.507
 const heights=parts.map(s=>Math.min(w/Math.max(s.length*factor,2.6),wide?H*1.14:w*.53))
 const sum=heights.reduce((a,b)=>a+b,0),ratio=Math.min(1,H/(sum*(zh?1.07:.94)))
 let cursor=y+(H-sum*ratio*(zh?1.07:.94))/2
 const numeric=parts.findIndex(s=>/[0-9]/.test(s))
 const mark=parts.length===2&&parts.every(t=>/[0-9]/.test(t))?1:numeric>=0?numeric:parts.length===1||style===2||style===9?0:1
 const stroke=light?'#fffdf6':'#03050b'
 const title=parts.map((str,i)=>{
  const size=heights[i]*ratio
  let length=Math.min(w,str.length*size*factor*1.24)
  if(zh)length=Math.min(length,w)
  const cx=wide||style===10||style===6?x+(w-length)/2:x
  const cy=cursor+size*(zh?.89:.8)
  const ink=i===mark?accent:light?'#101216':'#fffdf9'
  const outline=Math.max(2,size*.075)
  const t='<text x="'+cx+'" y="'+cy+'" font-family="'+font+'" font-size="'+size+'" font-weight="900" letter-spacing="-0.025em" textLength="'+length+'" lengthAdjust="spacingAndGlyphs" '
  cursor+=size*(zh?1.07:.94)
  return t+'fill="'+stroke+'" stroke="'+stroke+'" stroke-width="'+outline+'" transform="translate(3 7)">'+esc(str)+'</text>'+t+'stroke="'+stroke+'" stroke-width="'+outline+'" paint-order="stroke" fill="'+ink+'">'+esc(str)+'</text>'
 }).join('')
 const rotate=style===6?(wide?-1:-6):style===11?-3:style===1||style===4?-2:0
 return '<g id="type" stroke-linejoin="round" transform="rotate('+rotate+' '+(x+w/2)+' '+(y+H/2)+')">'+title+
 ([1,11,7].includes(style)?path('M'+(x+4)+' '+(cursor+4)+'q'+w*.38+' -28 '+w*.82+' -4q-'+w*.43+' -2 -'+w*.78+' 24Z',style===1?'#fc3033':accent):'')+'</g>'
}
function svg(p,i=p.selected){
 const c=p.candidates[i],id=theme(c.layout).id,v=!!p.vertical,W=v?1080:1280,H=v?1920:720
 const accent=color(c.color),hasText=!!clean(c.hook),light=[7,11].includes(id)
 const plate=c.art&&Number.isInteger(c.plate)?p.bases?.[c.plate]:null
 const comicTop=!!(plate&&p.no==='014'&&c.plate===0)
 const isArt=!!(c.art&&(plate||p.art)),fullComic=isArt&&(c.fullComic??(p.no==='084'||c.plate===3||comicTop)),img=isArt?plate||p.art:p.frames[c.frame],z=clamp(c.zoom,1,3,1)
 const pan=clamp(c.pan,0,100,50)/100,focus=clamp(c.focus,0,100,50)/100
 let defs='<linearGradient id="steel" x2="1" y2="1"><stop stop-color="#405773"/><stop offset=".36" stop-color="#e5feff"/><stop offset=".52" stop-color="#5e7683"/><stop offset="1" stop-color="#162336"/></linearGradient><linearGradient id="bright" x2="1" y2="1"><stop stop-color="#fcffeb"/><stop offset=".54" stop-color="'+accent+'"/><stop offset="1" stop-color="#178eb8"/></linearGradient><radialGradient id="back"><stop stop-color="#17527a"/><stop offset="1" stop-color="#05101e"/></radialGradient><radialGradient id="orb"><stop stop-color="#ff6500"/><stop offset=".58" stop-color="#ffbc21"/><stop offset="1" stop-color="#ff6310" stop-opacity="0"/></radialGradient>'
 const grad=(name,col,axis='x',a=.99,b=.88)=>{
  defs+='<linearGradient id="'+name+'" x2="'+(axis==='x'?1:0)+'" y2="'+(axis==='y'?1:0)+'"><stop stop-color="'+col+'" stop-opacity="'+a+'"/><stop offset=".57" stop-color="'+col+'" stop-opacity="'+b+'"/><stop offset="1" stop-color="'+col+'" stop-opacity="0"/></linearGradient>'
 }
 grad('shade','#030711');grad('top','#060917','y');grad('blue','#062750')
 grad('night','#02070f','x',.88,.59)
 grad('abyss','#0b0827','x',1,.87)
 const grid=(width,step)=>repeat(Math.ceil(width/step),k=>path('M0 '+k*step+'h'+width+'M'+k*step+' 0v720','none','#cee9ff',1,'opacity=".11"'))
 let count=0
 const panel=(x,y,w,h,frame=img,shape='',radius=0,zoom=z)=>{
  const clip='slot'+(++count)
  defs+='<clipPath id="'+clip+'">'+(shape||rect(x,y,w,h,'white',radius))+'</clipPath>'
  let art
  if(validImage(frame)){
   const a=plate?16/9:isArt&&p.artRatio?clamp(p.artRatio,.2,5,16/9):p.frameRatio?clamp(p.frameRatio,.2,5,16/9):16/9
   const iw=Math.max(w,h*a)*zoom,ih=iw/a
   const px=pan===.5&&isArt&&w/h<1.3&&!p.artRatio?(plate?(p.no==='014'?[.5,.59,.88]:[.77,.5,.87,.87,.89,.96])[c.plate]??.73:.73):pan
   art='<image x="'+(x-(iw-w)*px)+'" y="'+(y-(ih-h)*focus)+'" width="'+iw+'" height="'+ih+'" xlink:href="'+frame+'" preserveAspectRatio="xMidYMid slice"/>'
  }else{
   const scale=Math.min(w/600,h/690)*zoom
   art='<g transform="translate('+(x+w/2-(pan-.5)*w*zoom)+' '+(y+h/2-(focus-.5)*h*zoom)+') scale('+scale+') translate(-320 -360)">'+vector(p,accent)+'</g>'
  }
  return '<g clip-path="url(#'+clip+')">'+art+'</g>'
 }
 const rays=(x,y)=>repeat(34,k=>path('M'+x+' '+y+'l-82 -1600h155Z','#ed3728','none',0,'opacity=".25" transform="rotate('+k*360/34+' '+x+' '+y+')"'))
 const bottom=(y,h,w=W)=>'<g transform="translate(0 '+(y+h)+') scale(1 -1)">'+rect(0,0,w,h,'url(#top)')+'</g>'
 let layer=rect(0,0,W,H,light?'#fffcf1':'#071329'),box=[58,76,520,505]
 const main=()=>img?panel(0,0,W,H):panel(490,0,790,720)
 if(v){
  const tones=['#061320','#10263e','#0d151e','#100c28','#063059','#ffbe16','#fffbe7','#08272c','#073349','#260f17','#fffdf5','#110724']
  layer=rect(0,0,W,H,tones[id-1])
  if(id===6)layer+=rays(500,1000)
  if(id===5)layer+=repeat(33,k=>path('M0 '+k*60+'h1080M'+k*60+' 0v1920','none','#d2efff',1.8,'opacity=".16"'))
  if(id===11)layer+=repeat(37,k=>rect(0,55*k,1080,2,'#e7dfd3'))
  if(id===12)layer+=circle(400,1270,490,'none',accent,6)+circle(79,1770,24,accent)
  if(id===2)layer+=path('M1080 950L670 1920H780L1080 1190Z',accent,'none',0,'opacity=".23"')
  if(plate&&p.no==='004'&&c.plate===1&&id===10&&hasText){
   layer=rect(0,0,W,H,'#050919')+grid(W,72)+panel(0,335,W,674,img,'',0,z)+bottom(825,185)
   layer+=path('M72 265H443L530 178H992','none',accent,7)+circle(72,265,13,accent)+circle(992,178,13,accent)
  }else if(id===3){
   layer+=panel(0,0,W,555,isArt||c.frame===-1?img:p.frames[0])+panel(0,560,W,536,isArt||c.frame===-1?img:p.frames.at(-1),'',0,Math.max(z,1.25))+rect(0,552,W,9,accent)
  }else{
   const pad=[5,7,9,11].includes(id)?50:0
   layer+=panel(pad,pad,W-pad*2,hasText?1080-pad:H-2*pad,img,'',pad?40:0)
  }
  if(hasText){
   if(!light&&id!==6)layer+=bottom(830,260)
   if(id===5)layer+=path('M58 1110H493L661 972','none',accent,7)+circle(661,972,18,'none',accent,7)
   else if(id===6)layer+=path('M0 993L329 1082L302 1028L624 1118L600 1064L1080 990V1134L607 1101L642 1161L356 1074L385 1130L0 1060Z','#100f16')
   else if(id===8)layer+=path('M70 1605Q307 1865 766 1593','none',accent,10,'stroke-dasharray="18 16"')+circle(766,1593,25,accent)
   else layer+=rect(70,1072,160,13,accent,6)
   box=plate&&p.no==='004'&&c.plate===1&&id===10?[76,1094,914,500]:[76,1150,854,442]
  }
 }else if(!hasText){layer+=panel(0,0,W,H)}
 else if(p.no&&img&&!isArt&&!p.times&&c.keepCaptions!==false){
  // Bundled video stills can have baked-in text anywhere. Reserve a separate headline band.
  const top=[4,6,7,11].includes(id),y=top?191:0
  layer+=rect(0,0,W,H,light?'#fffdf5':'#0b0c12')
  if(id===3&&p.frames.length>1){
   layer+=panel(0,y,636,529,p.frames[0])+panel(644,y,636,529,p.frames.at(-1))
  }else{
   layer+=rect(0,y,W,529,'url(#back)')+panel(170,y,940,529)
  }
  layer+=rect(0,top?186:529,W,5,accent)
  box=[62,top?19:545,1156,147]
 }
 else if(id===6&&fullComic&&p.reference){
  layer+=main();box=[62,16,1156,162]
 }
 else if(plate&&p.no==='014'&&directions[p.no].styles[c.plate]===id&&(id!==6||fullComic)){
  layer+=main()
  box=[[62,16,1156,162],[46,551,1188,135],[49,92,465,412]][c.plate]
 }
 else if(plate&&p.no==='004'&&directions[p.no].styles[c.plate]===id&&(id!==6||fullComic)){
  layer+=main()
  box=[[53,49,423,531],[61,482,1158,183],[58,52,568,462],[41,55,462,431],[48,55,433,494],[52,51,479,495]][c.plate]
  if(id===10)layer+=bottom(441,279)
  if(id===7&&z===1)layer+=path('M335 586Q514 674 701 426L642 449L639 434L754 378L730 507L711 504L719 456Q558 707 335 602Z','#122039')
 }
 else switch(id){
 case 1: layer+=main()+rect(0,0,790,H,'url(#shade)');box=[65,70,475,503];break
 case 2: layer+=panel(448,0,832,H)+path('M0 0H627L464 720H0Z','#081321')+
  path('M599 0L436 720','none',accent,2)+path('M628 0L465 720','none',accent,14)+
  path('M553 0L525 124L438 124Z',accent,'none',0,'opacity=".13"')
  box=[42,52,428,562];break
 case 3: layer+=panel(0,0,710,H,isArt||c.frame===-1?img:p.frames[0])+panel(565,0,715,H,isArt||c.frame===-1?img:p.frames.at(-1),path('M710 0H1280V720H556Z','white'),0,Math.max(z,1.24))+path('M710 0L556 720','none','#fff',14)+bottom(320,400)+rect(245,674,790,8,accent);box=[94,438,1060,205];break
 case 4: if(isArt){
   layer+=main()+(p.no==='118'&&!p.artRatio?'':rect(0,0,694,H,'url(#night)'))
   box=p.no==='089'?[53,37,519,449]:[52,35,540,376]
  }else{
   layer+=main()+rect(0,0,W,339,'url(#top)')
   box=[48,26,1164,196]
  };break
 case 5: layer+=panel(405,0,875,H)+rect(0,0,795,H,'url(#blue)')+grid(502,42)+
  path('M56 610H515L656 473H724','none',accent,5)+circle(724,473,17,'none',accent,5)+circle(724,473,5,accent)
  box=[52,110,467,447];break
 case 6: layer+=rect(0,0,W,H,'#ffc713')+rays(750,265)+(fullComic?main():panel(435,0,845,H,img,path('M516 0H1280V720H300L520 438L437 421L610 210L512 214Z','white')));box=fullComic?[42,33,488,240]:[57,112,437,326];break
 case 7: layer+=isArt?main():panel(453,0,827,H,img,path('M582 0H1280V720H450Z','white'))+path('M553 0L421 720','none',accent,9)
  box=isArt?[50,38,469,455]:[44,73,405,441];break
 case 8: layer+=main()+rect(0,0,910,H,'url(#shade)')+path('M94 563Q214 634 363 566T667 542','none',accent,9,'stroke-dasharray="22 18"')+
  circle(94,563,12,accent)+circle(677,546,22,'none',accent,4)+circle(677,546,9,accent);box=[61,58,481,414];break
 case 9: layer+=rect(0,0,W,H,'url(#back)')+(isArt?main():panel(367,0,913,H))+rect(0,0,738,H,'url(#night)')
  box=[46,55,495,437];break
 case 10: layer+=panel(0,0,W,H,img,'',0,Math.max(z,1.25))+bottom(293,427);box=[66,412,1098,217];break
 case 11: layer+=repeat(16,j=>path('M0 '+(j*46)+'h1280','none','#eee5d8',2))+'<g transform="rotate(4 878 331)">'+rect(549,48,673,618,'#dad1be',9)+rect(541,39,673,618,'#fff',9)+panel(557,55,641,565,img)+
  path('M762 15l215 7 -6 54 -213 -8Z','#ebd5a6','none',0,'opacity=".79"')+'</g>'+
  path('M282 594Q410 705 591 549L532 562L536 545L627 505L591 604L576 599L584 578Q393 726 282 594Z','#141420');box=[48,87,438,438];break
 case 12: layer+=main()+rect(0,0,728,H,'url(#abyss)')
  box=[53,34,513,441];break
 }
 // Annotations apply only to matching, uncropped landscape illustrations.
 if(!v&&hasText&&isArt&&!p.artRatio&&!p.capture&&z===1&&pan===.5&&focus===.5){
  const pointers={'005':[9,'M102 390Q204 554 411 466L388 441L484 449L425 528L421 491Q192 581 102 390Z'],
   '089':[4,'M254 497Q385 627 554 561L509 551L605 530L546 613L554 580Q372 655 254 497Z'],
   '118':[4,'M467 455Q249 418 152 547L195 537L116 596L116 502L136 535Q239 392 467 455Z'],
   '085':[12,'M341 538Q576 614 686 351L646 376L708 282L731 389L701 360Q600 637 341 538Z']}
  const pointer=pointers[p.no]
  if(pointer&&id===pointer[0])layer+=path(pointer[1],p.no==='005'?accent:'#fff','#080918',4,'stroke-linejoin="round"')
 }
 const type=lettering(c.hook,box,id,accent,light)
 return '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 '+W+' '+H+'" width="'+W+'" height="'+H+'"><defs>'+defs+'</defs><g id="scene">'+layer+'</g>'+type+'</svg>'
}
root.ThumbEngine={layouts,accent,theme,esc,find,suggest,plan,prompt,validImage,svg,lines,options,arranged}
})(globalThis)
