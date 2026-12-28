'use strict'
const E=ThumbEngine, $=id=>document.getElementById(id), buttons=(id,cb)=>$(id).onclick=e=>{const b=e.target.closest('button');if(b)cb([...$(id).children].indexOf(b))}
const active=(id,...indices)=>Array.from($(id).children).forEach((el,j)=>{const on=indices.includes(j);el.classList.toggle('active',on);el.setAttribute('aria-pressed',String(on))})
const e=E.esc,letters='ABC'
let layoutURLs=[],layoutTick=0,panelIndex=0,expanded=false
let p,mode=0,toastTimer,version=0,videoUrl,previewUrls=[],saveTimer
const current=()=>p.candidates[p.selected]
function notify(text){$('toast').textContent=text;$('toast').hidden=false;clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('toast').hidden=true,3800)}
const key='ev.thumbnail.v1.'
function persist(){
 if(!p)return
 try{
  const id=p.no||'custom'
  const body=p.no?{...p,frames:p.frames===ThumbFrames[p.no]?undefined:p.frames,art:p.art===ThumbFrames[p.no+'-art']?.[0]?undefined:p.art}:p
  if(p.no&&p.bases===ThumbFrames[p.no+'-art'])delete body.bases
  localStorage.setItem(key+id,JSON.stringify(body))
  localStorage.setItem(key+'last',id)
  $('saved').textContent='已在本机暂存'
 }catch{$('saved').textContent='未暂存，请保存工程'}
}
function restore(id){
 try{return JSON.parse(localStorage.getItem(key+id))}catch{return null}
}
function check(b){
 if(!b||typeof b.topic!=='string'||typeof b.title!=='string'||typeof b.evidence!=='string'||typeof b.vertical!=='boolean'||b.version!==1||!Array.isArray(b.frames)||!b.frames.every(E.validImage)||(b.art&&!E.validImage(b.art))||!Array.isArray(b.hooks)||b.hooks.length!==5||b.hooks.some(h=>typeof h!=='string'||h.length>100)||!Array.isArray(b.candidates)||b.candidates.length!==3||b.candidates.some(c=>!Number.isInteger(c.layout)||c.layout<1||c.layout>12||typeof c.hook!=='string'||c.hook.length>100||!/^#[a-f0-9]{6}$/i.test(c.color))||![0,1,2].includes(b.selected)||(b.no&&!E.find(b.no)))throw Error('工程格式不完整')
 if(b.bases!==undefined&&(!Array.isArray(b.bases)||b.bases.length!==E.find(b.no)?.plates?.length||!b.bases.every(E.validImage)||!b.art))throw Error('无字底图不完整')
 if(b.reference&&(!E.find(b.reference)||b.no))throw Error('参考构图无效')
 if(b.candidates.some(c=>c.plate!==undefined&&(!Number.isInteger(c.plate)||!b.bases?.[c.plate])))throw Error('找不到选中的底图')
 return b
}
function setProject(b){
 check(b);if(p)persist();version++;p=b;expanded=false
 if(videoUrl){URL.revokeObjectURL(videoUrl);videoUrl=null;$('video').removeAttribute('src')}
 $('videoPanel').hidden=true;$('brief').close()
 $('startProject').hidden=true;$('studio').hidden=false
 $('time').value=p.time||'2:10'
 $('feedTitle').value=p.title
 $('heading').textContent=p.topic;$('serial').textContent=p.no?'CASE '+p.no+'   /   '+E.find(p.no).category:'CUSTOM   /   新主题'
 $('source').textContent=(p.no?'片中依据　':'文案草案 · 请核对　')+p.evidence
 $('original').hidden=!p.no
 $('reference').hidden=!p.no
 if(p.no){
  const info=E.find(p.no)
  $('original').href=info.file
  const ref=$('reference').querySelector('img')
  ref.srcset=info.proof+' 384w, '+info.file+' 1280w'
  ref.sizes='(max-width:810px) 24vw, 230px'
  ref.src=info.file
  $('refHeading').textContent='原图 · '+info.no+'　'+info.topic
 }
 if($('compare').open)$('compare').close()
 inspector(!p.no&&!p.art&&!p.frames.length?2:0)
 $('hooks').innerHTML=p.hooks.map((s,i)=>'<button><i>0'+(i+1)+'</i>'+e(s)+'</button>').join('')
 render();window.scrollTo(0,0)
}
function data(no,art=false){
 const id=no+(art?'-art':'')
 if(ThumbFrames[id])return Promise.resolve(ThumbFrames[id])
 return new Promise((yes,nope)=>{
  const js=document.createElement('script')
  js.src=(art?'art/':'frames/')+no+'.js'
  js.onload=()=>yes(ThumbFrames[id]);js.onerror=()=>nope(Error('无法读取 '+id+' 的本地素材'))
  document.head.append(js)
 })
}
async function loadCase(id){
 const item=E.find(id)
 if(!item)throw Error('找不到这个案例')
 const nonce=++version,frames=await data(item.no),art=item.art?(await data(item.no,true))[0]:''
 if(nonce!==version)return
 const saved=restore(item.no)
 const draft=E.plan({case:item.no},frames,art)
 if(saved){
  // Old versions also autosaved untouched previews. Upgrade only an exact factory draft.
  const legacy=E.plan({case:item.no},frames).candidates.map(c=>({...c,color:E.theme(c.layout).color}))
  const previous=legacy.map(c=>({...c,zoom:1,focus:50}))
  const oldArt=previous.map(c=>({...c,art:true,color:E.accent(draft,c.layout)}))
  const defaults=saved.art===''?[previous,legacy]:art&&!draft.bases&&saved.art===undefined?[oldArt]:[]
  if(item.no==='014'&&saved.art===''){
   for(const base of [previous,legacy]){
    defaults.push(base.map((c,i)=>i?c:{...c,frame:-1,zoom:1,pan:50,focus:18,fixed:true}))
   }
  }
  const untouched=!saved.frames&&!saved.vertical&&!saved.artSource&&!saved.artRatio&&!saved.times&&[0,1,2].includes(saved.selected)&&
   saved.title===draft.title&&saved.topic===draft.topic&&saved.time===draft.time&&
   saved.evidence===draft.evidence&&JSON.stringify(saved.hooks)===JSON.stringify(draft.hooks)&&
   defaults.some(cs=>JSON.stringify(saved.candidates)===JSON.stringify(cs))
  if(untouched)draft.selected=saved.selected
  if(!untouched){
   if(art&&!saved.art)delete saved.art
   try{setProject(check({frames,art,...(draft.bases?{bases:draft.bases}:{}),...saved}));return}catch{}
  }
 }
 setProject(draft)
}
function saveAs(name,blob){
 const a=document.createElement('a'),url=URL.createObjectURL(blob)
 a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),60000)
}
function urlFor(s){return URL.createObjectURL(new Blob([s],{type:'image/svg+xml;charset=utf-8'}))}
async function jpeg(project=p,i=project.selected){
 const url=urlFor(E.svg(project,i))
 try{
  const art=new Image();art.src=url;await art.decode()
  const canvas=document.createElement('canvas')
  canvas.width=project.vertical?1080:1280;canvas.height=project.vertical?1920:720
  canvas.getContext('2d').drawImage(art,0,0,canvas.width,canvas.height)
  return await new Promise((res,rej)=>canvas.toBlob(blob=>blob?res(blob):rej(Error('JPG 编码失败')),'image/jpeg',.94))
 }finally{URL.revokeObjectURL(url)}
}
function previewMode(){
 $('stage').className=['canvas','feed','phone','small'][mode]+(p.vertical?' tall':'')
 $('duration').textContent=p.time||'2:10';$('title').textContent=p.title
 active('mode',mode);active('format',+p.vertical)
}
function inspector(i){
 panelIndex=i
 active('inspector',i)
 ;['stylePanel','wordPanel','mediaPanel'].forEach((id,k)=>$(id).hidden=k!==i)
 if(p&&i===0)layoutPreviews()
}
function direction(c){
 return c.art&&Number.isInteger(c.plate)?E.find(p.no).plates[c.plate]:E.theme(c.layout).name
}
function layoutPreviews(){
 clearTimeout(layoutTick)
 if(panelIndex!==0||$('studio').hidden||!p.no&&!p.art&&!p.frames.length)return
 const c=current(),grid=$('layouts'),options=E.options(p)
 const single=c.fixed||options.length===1||!p.no||p.times
 const recommended=single?[...new Set([c.layout,10,7,6,1])].slice(0,3):options.slice()
 if(!recommended.includes(c.layout)&&!p.bases)recommended.unshift(c.layout)
 const rows=!expanded&&recommended.length<=3
 $('layoutTitle').textContent=expanded?'全部排版':single?'同图排版':p.bases?'选择画面':'推荐构图'
 $('pin').checked=!!c.fixed
 $('pin').parentElement.hidden=!!(!p.no||p.times||options.length===1)
 $('allLayouts').textContent=expanded?'收起':'全部 12 款'
 $('allLayouts').setAttribute('aria-expanded',String(expanded))
 grid.classList.toggle('featured',!expanded)
 grid.classList.toggle('rows',rows)
 grid.classList.toggle('tall',p.vertical)
 const samples=E.layouts.map((t,i)=>{
  const b=grid.children[i],rank=recommended.indexOf(t.id)
  b.hidden=!expanded&&rank<0
  b.style.order=expanded?'':String(rank)
  const sample=single?E.arranged(p,{...c,fixed:true},t.id):E.arranged(p,c,t.id)
  const label=b.querySelector('span')
  label.textContent=expanded||single?t.name:direction(sample)
  if(rows&&!single){
   const tip=document.createElement('small')
   tip.textContent=sample.art?(p.artSource?'导入素材':'无字底图'):sample.layout===3&&p.frames.length>1?'首尾对比':'截图 '+(sample.frame+1)
   label.append(tip)
  }
  return sample
 })
 // Debounce typing, keep the selected variant and uploaded file entirely unchanged.
 layoutTick=setTimeout(()=>{
  const urls=samples.map(sample=>{
   const svg=E.svg({...p,selected:0,candidates:[sample]},0)
   return urlFor(svg)
  })
  urls.forEach((url,i)=>$('layouts').children[i].querySelector('img').src=url)
  layoutURLs.forEach(url=>URL.revokeObjectURL(url))
  layoutURLs=urls
 },130)
}
function compare(){
 if(!p?.no)return
 $('fullRef').src=E.find(p.no).file
 $('compare').showModal()
}
$('reference').onclick=compare
$('return').onclick=()=>$('compare').close()
$('compare').onclick=ev=>{if(ev.target===$('compare'))$('compare').close()}
$('moreHooks').onclick=()=>inspector(1)
buttons('inspector',inspector)
function draw(only=false){
 const c=current()
 previewMode()
 const waiting=!p.no&&!p.frames.length&&!p.art
 $('studio').classList.toggle('waiting',waiting)
 $('noMedia').hidden=!waiting
 $('jpg').disabled=$('svg').disabled=waiting
 if(waiting){
  $('prompt').value=E.prompt(p)
  active('hooks',p.hooks.indexOf(c.hook))
  persist()
  return
 }
 $('candidates').className=p.vertical?'vertical':''
 p.candidates.forEach((v,i)=>{
  if(only&&p.selected!==i&&previewUrls[i])return
  if(previewUrls[i])URL.revokeObjectURL(previewUrls[i])
  const url=previewUrls[i]=urlFor(E.svg(p,i))
  $('candidates').children[i].innerHTML='<img alt="方案 '+letters[i]+'" src="'+url+'"><span>'+'<b>'+letters[i]+'</b>'+e(direction(v))+'</span>'
 })
 $('preview').src=previewUrls[p.selected]
 active('candidates',p.selected);active('hooks',p.hooks.indexOf(c.hook));active('layouts',c.layout-1)
 $('comic').hidden=!(c.layout===6&&p.art&&c.art&&!p.vertical)
 active('comic',+(c.fullComic??(p.no==='084'||c.plate===3||p.no==='014'&&c.plate===0)))
 $('prompt').value=E.prompt(p)
 $('jpg').textContent='导出 JPG ↓'
 $('jpg').title=p.vertical?'1080×1920':'1280×720'
 layoutPreviews()
 persist()
}
function render(){
 const c=current()
 $('source').textContent=(p.no?'片中依据　':'文案草案 · 请核对　')+(c.evidence||p.evidence)
 $('hook').value=c.hook;$('tint').value=c.color
 for(const k of ['zoom','pan','focus'])$(k).value=c[k]
 const bundled=p.no && p.frames===ThumbFrames[p.no]
 const plate=p.no && p.art && p.art===ThumbFrames[p.no+'-art']?.[0]
 const still=p.artSource || (p.capture&&!p.times?'video':'image')
 const origins=p.frames.map((s,i)=>(bundled?'演示视频截图 ':p.times?'导入视频截图 ':'工程截图 ')+(i+1))
 let mats=p.frames.map((s,i)=>'<button><img src="'+s+'" alt="">截图 '+(i+1)+'</button>')
 // Preserve the old project index without offering unrelated fallback graphics as assets.
 mats.push('<button hidden disabled>旧版插图</button>')
 origins.push('旧版示意图，请换成自己的画面')
 if(p.bases)p.bases.forEach((src,i)=>{
  const label=E.find(p.no).plates[i]
  mats.push('<button style="order:-1"><img src="'+src+'" alt="">'+e(label)+'</button>')
  origins.push('内置的 AI 无字底图 · '+label)
 })
 if(p.art&&(!p.bases||p.art!==p.bases[0])){
  const label=plate?'无字底图':still==='video'?'视频截帧':'导入图片'
  mats.push('<button><img src="'+p.art+'" alt="">'+label+'</button>')
  origins.push(plate?'内置的 AI 无字底图':still==='video'?'从本机视频截取的画面':'导入的图片')
 }
 const artIndex=p.bases?(c.plate??(p.art===p.bases[0]?0:p.bases.length)):0
 const sourceIndex=c.art&&p.art?p.frames.length+1+artIndex:p.frames[c.frame]?c.frame:p.frames.length
 $('materialInfo').textContent=bundled
  ? '本例自带 '+p.frames.length+' 张演示视频截图'+(p.bases?'和 '+p.bases.length+' 张 AI 无字底图':plate?'和 1 张无字底图':'')+'。选图后切换排版会保留这张图。'
  : p.frames.length?'使用工程截图，或导入自己的画面。':'导入自己的图片或视频，也可以复制下方的无字底图提示词。'
 const split=c.layout===3&&sourceIndex<p.frames.length&&p.frames.length>1
 $('materialOrigin').textContent=!p.art&&!p.frames.length?'':'当前画面 · '+(split?origins[0]+' 和 '+p.frames.length+'（对比版式）':origins[sourceIndex])
 $('protect').parentElement.hidden=!(p.no&&!c.art&&!p.times&&p.frames[c.frame])
 $('protect').checked=c.keepCaptions!==false
 $('materials').innerHTML=mats.join('')
 if(split)active('materials',0,p.frames.length-1)
 else active('materials',sourceIndex)
 draw()
}
function attach(src,w,h,video=false){
 if(!E.validImage(src))throw Error('仅支持 JPG、PNG 或 WebP')
 p.art=src;p.artRatio=w/h;p.capture=video;p.artSource=video?'video':'image'
 p.candidates.forEach(c=>Object.assign(c,{art:true,plate:undefined,fixed:true,fullComic:!!p.reference&&c.layout===6,zoom:1,pan:50,focus:50}))
 render()
}
function readAsURL(file){
 return new Promise((res,rej)=>{const reader=new FileReader();reader.onload=()=>res(reader.result);reader.onerror=rej;reader.readAsDataURL(file)})
}
$('layouts').innerHTML=E.layouts.map(t=>'<button title="'+t.en+'"><img alt=""><span>'+t.name+'</span></button>').join('')
$('candidates').innerHTML='<button></button>'.repeat(3)
$('new').onclick=()=>{$('reuse').closest('label').hidden=!p;$('reuse').checked=false;$('brief').showModal()}
$('cancel').onclick=()=>$('brief').close()
$('start').onsubmit=ev=>{
 ev.preventDefault()
 try{
  const b={topic:$('topic').value.trim(),evidence:$('evidence').value.trim()||$('topic').value.trim()}
  const reuse=$('reuse').checked&&p
  if(reuse){b.layout=current().layout;b.reference=p.no||p.reference}
  const draft=E.plan(b)
  if(reuse)draft.candidates[0].color=current().color
  setProject(draft)
 }catch(err){notify(err.message)}
}
$('protect').onchange=()=>{current().keepCaptions=$('protect').checked;draw(true)}
$('addMedia').onclick=()=>{inspector(2);$('file').click()}
$('getPrompt').onclick=()=>{inspector(2);$('ai').open=true;$('prompt').focus()}
$('pin').onchange=()=>{current().fixed=$('pin').checked;render()}
$('allLayouts').onclick=()=>{expanded=!expanded;layoutPreviews()}
buttons('layouts',i=>{
 const c=current()
 if(E.options(p).length===1||!p.no||p.times)Object.assign(c,{layout:i+1,color:E.accent(p,i+1)})
 else p.candidates[p.selected]=E.arranged(p,c,i+1)
 render()
})
buttons('candidates',i=>{p.selected=i;render()})
buttons('format',i=>{p.vertical=!!i;draw()})
buttons('mode',i=>{mode=i;previewMode()})
buttons('hooks',i=>{current().followHook=false;current().hook=p.hooks[i];$('hook').value=current().hook;draw(true)})
buttons('comic',i=>{current().fullComic=!!i;draw(true)})
buttons('materials',i=>{
 const n=i-p.frames.length-1,plate=p.bases?.[n]?n:undefined
 Object.assign(current(),{fixed:true,art:n>=0,plate,fullComic:undefined,frame:i<p.frames.length?i:-1,pan:50,focus:n>=0?50:18,zoom:1})
 render()
})
$('hook').oninput=()=>{current().followHook=false;current().hook=$('hook').value;draw(true)}
$('silent').onclick=()=>{current().followHook=false;current().hook='';render()}
$('tint').oninput=()=>{current().color=$('tint').value;draw(true)}
for(const k of ['zoom','pan','focus'])$(k).oninput=()=>{current().fixed=true;current()[k]=+$(k).value;draw(true)}
$('feedTitle').oninput=()=>{p.title=$('feedTitle').value;previewMode();persist()}
$('time').oninput=()=>{p.time=$('time').value;previewMode();persist()}
$('upload').onclick=()=>$('file').click()
$('file').onchange=async ev=>{
 const f=ev.target.files[0];ev.target.value='';if(!f)return
 try{
  if(videoUrl)URL.revokeObjectURL(videoUrl)
  $('videoPanel').hidden=!f.type.startsWith('video/')
  if(!$('videoPanel').hidden){
   const video=$('video');videoUrl=URL.createObjectURL(f);video.onloadedmetadata=()=>{const secs=Math.round(video.duration);p.time=Math.floor(secs/60)+':'+String(secs%60).padStart(2,'0');$('time').value=p.time;previewMode()};video.src=videoUrl
   video.onerror=()=>notify('浏览器无法解码这段视频，请换成 H.264 MP4 或导入截图')
   return
  }
  const src=await readAsURL(f),im=new Image()
  if(!E.validImage(src))throw Error('请选择 JPG、PNG、WebP 或视频')
  im.src=src;await im.decode();attach(src,im.naturalWidth,im.naturalHeight)
 }catch(err){notify(err.message)}
}
$('capture').onclick=()=>{
 const v=$('video');if(v.readyState<2)return notify('请等画面加载后再取帧')
 v.pause();const canvas=document.createElement('canvas')
 canvas.width=v.videoWidth;canvas.height=v.videoHeight
 canvas.getContext('2d').drawImage(v,0,0);attach(canvas.toDataURL('image/jpeg',.96),canvas.width,canvas.height,true)
}
const name=()=> 'EV-'+(p.no||'custom')+'-'+letters[p.selected]+(p.vertical?'-vertical':'')
$('jpg').onclick=async()=>{try{const n=name();saveAs(n+'.jpg',await jpeg())}catch(err){notify('图片导出失败，可先保存 SVG。'+err.message)}}
$('svg').onclick=()=>saveAs(name()+'.svg',new Blob([E.svg(p)],{type:'image/svg+xml'}))
$('save').onclick=()=>saveAs(name()+'.json',new Blob([JSON.stringify(p)],{type:'application/json'}))
$('open').onclick=()=>$('projectFile').click()
$('projectFile').onchange=async ev=>{
 const file=ev.target.files[0];ev.target.value='';if(!file)return
 try{setProject(check(JSON.parse(await file.text())))}catch(err){notify(err.message)}
}
$('copy').onclick=async()=>{
 try{await navigator.clipboard.writeText($('prompt').value);notify('提示词已复制')}
 catch{$('prompt').select();notify(document.execCommand('copy')?'提示词已复制':'已选中提示词，请复制')}
}
// Project files and old autosaves are opened by explicit choice only.
$('importProject').onclick=()=>$('projectFile').click()
const resume=$('resume')
try{
 for(const id of ['custom',...ThumbCases.map(item=>item.no)]){
  if(localStorage.getItem(key+id))resume.add(new Option(id==='custom'?'我的主题':id+' · '+E.find(id).topic,id))
 }
 resume.hidden=resume.options.length<2
}catch{}
resume.onchange=async()=>{
 const id=resume.value;resume.value=''
 if(!id)return
 try{
  if(id==='custom')setProject(check(restore(id)))
  else await loadCase(id)
 }catch(err){notify(err.message)}
}
if(globalThis.ThumbProject)setProject(ThumbProject)
