// Local typesetting only. A user file lives for the lifetime of this dialog.
function createCoverTryout(get) {
  const el = name => get('cover-'+name);
  const mock=el('mock'), file=el('upload'), hook=el('hook'), place=el('place'), save=el('export');
  const choice=el('choose'), sample=el('try'), compare=el('compare'), status=el('result');
  const plate=el('plate'), plates=el('plates'), presets=el('hooks');
  let item,zh,vertical,open,local=false,showingSource=false,media=null,url='',revision=0;
  const say=(cn,en)=>zh?cn:en;
  function release(){
    if(url) URL.revokeObjectURL(url);
    url='';mock.removeAttribute('src');
  }
  function visibility(){
    const loaded=local&&!!media;
    el('image').hidden=loaded&&!showingSource;
    mock.hidden=!el('image').hidden;
    compare.hidden=!loaded;
    el('name').textContent=el('image').hidden
      ? (media.plan?say('示例底图 · ','Sample artwork · ')+item.no:media.sample?say('换题示例 · 误删文件','New topic · Deleted files'):say('我的封面','My thumbnail'))
      : el('name').dataset.example;
    if(loaded&&!open)el('use').textContent=say('继续排字','Continue editing');
    compare.textContent=showingSource?say('回到试排','Show draft'):say('对照原图','See reference');
    el('download').hidden=el('image').hidden;
  }
  function paint(){
    release();showingSource=false;visibility();
    save.disabled=true;
    if(!local||!media)return;
    const p=media.plan||ThumbEngine.plan({reference:item.no,topic:'Local preview'},[],media.src);
    const c={...p.candidates[0]};
    // One upload cannot substantiate a before/after comparison.
    c.layout=(!vertical&&Number(place.value))||(c.layout===3?10:c.layout);
    if(!media.plan||(!vertical&&Number(place.value)))c.fullComic=c.layout===6;
    c.hook=hook.value.trim();
    const draft={...p,vertical,candidates:[c],artRatio:media.ratio};
    url=URL.createObjectURL(new Blob([ThumbEngine.svg(draft)],{type:'image/svg+xml;charset=utf-8'}));
    mock.classList.toggle('portrait',vertical);
    mock.alt=hook.value||say('我的底图','My artwork');
    mock.src=url;
  }
  mock.onload=()=>{if(mock.src===url)save.disabled=false};
  mock.onerror=()=>{if(url)status.textContent=say('无法预览，请更换图片。','Could not preview. Try another image.')};
  function showPlates(){
    const plan=media?.plan;
    plates.hidden=!plan?.bases;
    presets.hidden=!plan;
    if(!plan){plates.replaceChildren();presets.replaceChildren();return}
    const label=say('试试其他文案','Try another headline');
    presets.setAttribute('aria-label',label);
    presets.replaceChildren(new Option(label,''),...item.hooks.map(text=>new Option(text,text)));
    if(!plan.bases)return;
    const choices=ThumbEngine.options(plan);
    const names=zh?item.plates:item.no==='004'
      ? ['Key press','Five paths','Inside the keys','Comic','Control room','Command gate']
      : ['Red switch','Stopped fan','Fingertip'];
    plates.replaceChildren(...choices.map((layout,i)=>{
      const button=document.createElement('button'), img=new Image();
      img.src=plan.bases[i];img.alt=button.title=names[i];
      button.type='button';button.append(img);
      button.setAttribute('aria-pressed',String(i===plan.candidates[0].plate));
      button.onclick=()=>{
        const next=ThumbEngine.arranged(plan,plan.candidates[0],layout);
        plan.candidates[0]=next;
        if(!media.edited)hook.value=next.hook;
        [...plates.children].forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
        paint();
      };
      return button;
    }));
  }
  function render(){
    for(const name of ['task','instruction','copy'])el(name).hidden=local;
    for(const name of ['typeset','export'])el(name).hidden=!local;
    el('skill').setAttribute('aria-pressed',String(!local));
    el('local').setAttribute('aria-pressed',String(local));
    el('skill').textContent=say('交给 Skill 设计','Design with Skill');
    el('local').textContent=say('用图片排字','Add text to an image');
    el('hint').textContent=media?.plan
      ? say('在配套无字底图上改字，原图保持不变。','Edit the headline on clean artwork. The original stays intact.')
      : say('用自己的无字图试排。只在本机处理，关闭预览后清除图片。','Try a text-free JPG, PNG or WebP. Your image stays on this device until you close the preview.');
    choice.textContent=media?say('换成本机图片','Replace with my image'):say('＋ 选择本机图片','＋ Choose an image');
    plate.hidden=!!media||!item.art;
    plate.textContent=say('用示例底图试排','Try sample artwork');
    showPlates();
    sample.hidden=!!media||item.no!=='014';
    sample.textContent=say('试用换题示例 · 误删文件 →','Try a new topic · Deleted files →');
    el('caption').textContent=say('封面大字','Headline');
    hook.placeholder=say('写一句短文案','Write a short hook');
    el('anchor').hidden=vertical;
    el('anchor').querySelector('span').textContent=say('大字位置','Text placement');
    [...place.options].forEach((o,i)=>o.textContent=(zh?['跟随示例','左侧','顶部','底部']:['Suggested','Left','Top','Bottom'])[i]);
    save.textContent=say('下载试排 JPG','Download draft JPG')+' · '+(vertical?'1080 × 1920':'1280 × 720');
    status.textContent='';
    paint();
  }
  function select(useLocal){
    local=useLocal;
    render();
  }
  el('local').onclick=()=>select(true);
  el('skill').onclick=()=>select(false);
  choice.onclick=()=>file.click();
  compare.onclick=()=>{showingSource=!showingSource;visibility()};
  hook.oninput=()=>{if(media?.plan)media.edited=true;paint()};
  place.onchange=paint;
  presets.onchange=()=>{
    if(!presets.value)return;
    hook.value=presets.value;presets.value='';hook.oninput();
  };
  // The gallery imports only clean illustrations, never a fallback frame or project.
  plate.onclick=async()=>{
    if(!item.art||media)return;
    const token=++revision, no=item.no, key=no+'-art';
    window.ThumbFrames??={};
    try{
      if(!window.ThumbFrames[key])await new Promise((resolve,reject)=>{
        const script=document.createElement('script');
        script.src='./thumbnails/art/'+no+'.js';
        script.onload=resolve;script.onerror=reject;document.head.append(script);
      });
      if(token!==revision)return;
      const art=window.ThumbFrames[key]?.[0];
      if(!ThumbEngine.validImage(art))throw Error('Missing artwork');
      const plan=ThumbEngine.plan({case:no},[],art);
      media={plan,edited:!!hook.value};
      if(!media.edited){
        const params=new URLSearchParams(location.search);
        const index=params.get('cover')===no?Number(params.get('hook'))-1:-1;
        hook.value=item.hooks[index]||plan.candidates[0].hook;
        media.edited=index>=0&&index<item.hooks.length;
      }
      render();
    }catch{
      if(token===revision)status.textContent=say('示例底图未加载，请选择本机图片。','Artwork unavailable. Choose a local image.');
    }
  };
  async function load(read,sampling){
    const token=++revision;
    try{
      const src=await read();
      if(!ThumbEngine.validImage(src))throw Error('Unsupported');
      const image=new Image();image.src=src;await image.decode();
      if(token!==revision)return;
      if(sampling&&!hook.value)hook.value='GONE FOR GOOD?';
      if(!sampling&&media?.sample&&hook.value==='GONE FOR GOOD?')hook.value='';
      if(media?.plan&&item.hooks.includes(hook.value))hook.value='';
      media={src,ratio:image.naturalWidth/image.naturalHeight,sample:sampling};
      render();
    }catch{
      if(token===revision)status.textContent=say('无法读取，请用 JPG、PNG 或 WebP。','Use a readable JPG, PNG or WebP.');
    }
  }
  file.onchange=()=>{
    const f=file.files[0];file.value='';if(!f)return;
    load(()=>new Promise((resolve,reject)=>{
      const reader=new FileReader();
      reader.onload=()=>resolve(reader.result);reader.onerror=reject;reader.readAsDataURL(f);
    }),false);
  };
  // Lazy bundled illustration also works from file:// without fetching a local file.
  sample.onclick=()=>load(()=>new Promise((resolve,reject)=>{
    if(window.ThumbTryout014)return resolve(window.ThumbTryout014);
    const script=document.createElement('script');
    script.src='./thumbnails/deletion-demo.js';
    script.onload=()=>resolve(window.ThumbTryout014);
    script.onerror=reject;document.head.append(script);
  }),true);
  save.onclick=async()=>{
    const v=vertical,shot=url;
    if(!shot)return;
    try{
      await mock.decode();
      if(shot!==url)return;
      const canvas=document.createElement('canvas');
      canvas.width=v?1080:1280;canvas.height=v?1920:720;
      canvas.getContext('2d').drawImage(mock,0,0,canvas.width,canvas.height);
      const jpg=await new Promise(done=>canvas.toBlob(done,'image/jpeg',.95));
      if(!jpg)throw Error('JPG');
      if(shot!==url)return;
      const a=document.createElement('a');
      a.href=URL.createObjectURL(jpg);a.download='cover-'+item.no+'-'+(v?'9x16':'16x9')+'.jpg';
      a.click();setTimeout(()=>URL.revokeObjectURL(a.href),60000);
    }catch{if(shot===url)status.textContent=say('导出失败，请重新选择图片。','Export failed. Please try another image.')}
  };
  return {
    update(next,isZh,isVertical,expanded){
      if(item!==next){
        revision++;
        if(media?.plan){
          if(item.hooks.includes(hook.value))hook.value='';
          media=null;place.value='0';
        }
      }
      item=next;zh=isZh;vertical=isVertical;open=expanded;render();
    },
    clear(){
      revision++;release();media=null;local=false;hook.value='';place.value='0';file.value='';
      plates.replaceChildren();presets.replaceChildren();
      mock.removeAttribute('alt');
    }
  };
}
