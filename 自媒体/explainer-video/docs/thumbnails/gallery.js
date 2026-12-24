// Loaded by the gallery only. Opening a JPG never starts the editor or loads project data.
function createCoverViewer() {
  const get = id => document.getElementById(id);
  const grid = get('grid');
  const viewer = get('cover-preview');
  const density = get('cover-density');
  const compact = get('cover-compact');
  const large = get('cover-large');
  let roomy = false;
  let list = [], index = 0, zh = true;
  let vertical = false;
  const panel = get('cover-brief'), use = get('cover-use'), copy = get('cover-copy');
  const local = createCoverTryout(get);
  function updateBrief() {
    const text = ThumbRecipes.brief(list[index].item,zh,get('cover-topic').value,get('cover-fact').value,vertical);
    get('cover-text').value = text;
    get('cover-result').textContent = '';
    copy.textContent = zh ? '复制制作指令' : 'Copy prompt';
    local.update(list[index].item,zh,vertical,!panel.hidden);
  }
  function reveal(on) {
    panel.hidden = !on;
    viewer.classList.toggle('using',on);
    use.setAttribute('aria-expanded',String(on));
    use.textContent = on ? (zh?'看大图':'Full preview') : (zh?'用到我的视频 →':'Use for my video →');
    if(list[index]) local.update(list[index].item,zh,vertical,on);
    viewer.scrollTop = 0;
  }
  use.onclick = () => {
    reveal(panel.hidden);
    if (!panel.hidden && !get('cover-task').hidden && innerWidth > 820) get('cover-topic').focus({preventScroll:true});
  };
  get('cover-topic').oninput = get('cover-fact').oninput = updateBrief;
  const sizesButtons = panel.querySelectorAll('.cover-size button');
  sizesButtons.forEach((b,i) => b.onclick = () => {
    vertical = i===1;
    sizesButtons.forEach(btn => btn.setAttribute('aria-pressed',String(btn===b)));
    updateBrief();
  });
  copy.onclick = async () => {
    const field=get('cover-text'), text=field.value;
    let ok=false;
    try { await navigator.clipboard.writeText(text); ok=true; }
    catch {
      const details=get('cover-instruction'), expanded=details.open;
      details.open=true;field.focus();field.select();
      try { ok=document.execCommand('copy'); } catch {}
      if(ok) {details.open=expanded;copy.focus();}
    }
    if(field.value!==text)return;
    get('cover-result').textContent=ok
      ? (zh?'已复制。粘贴到装有 explainer-video 的对话里，附上脚本或视频即可。':'Copied. Paste in a chat with explainer-video and attach your script or video.')
      : (zh?'指令已选中，请手动复制。':'Prompt selected. Copy the text manually.');
  };
  try { roomy = localStorage.getItem('ev.gallery.covers') === 'large'; } catch {}

  function label(node, text) {
    node.title = text;
    node.setAttribute('aria-label', text);
  }

  // Native responsive sources. Keep a fallback for WebKit versions without sizes=auto.
  function sizes() {
    return roomy
      ? 'auto, (max-width:670px) 96vw, (max-width:980px) 48vw, 470px'
      : 'auto, (max-width:670px) 48vw, (max-width:980px) 35vw, 306px';
  }
  function applyDensity() {
    grid.classList.toggle('roomy', roomy && !density.hidden);
    compact.setAttribute('aria-pressed',String(!roomy));
    large.setAttribute('aria-pressed',String(roomy));
    grid.querySelectorAll('.cover-tile img').forEach(img => {img.sizes = sizes()});
  }
  function changeDensity(value) {
    roomy = value;
    applyDensity();
    try { localStorage.setItem('ev.gallery.covers', roomy ? 'large' : 'compact'); } catch {}
  }
  compact.onclick = () => changeDensity(false);
  large.onclick = () => changeDensity(true);

  function configure(active, chinese) {
    zh = chinese;
    density.hidden = !active;
    density.setAttribute('aria-label',zh ? '封面大小' : 'Thumbnail size');
    label(compact,zh ? '紧凑排列' : 'Compact grid');
    label(large,zh ? '大图排列' : 'Large grid');
    label(get('cover-prev'),zh ? '上一张' : 'Previous thumbnail');
    label(get('cover-next'),zh ? '下一张' : 'Next thumbnail');
    label(get('cover-close'),zh ? '关闭预览' : 'Close preview');
    get('brief-title').textContent = zh?'用到我的视频':'Use for my video';
    get('brief-help').textContent = zh?'保留构图和画风，用你的视频内容重新设计。复制指令后交给 Explainer Video Skill 制作。':'Keep the style and composition. Copy the prompt to the Explainer Video Skill to create a new thumbnail.';
    get('brief-subject').textContent = zh?'我的视频主题':'My video topic';
    get('cover-topic').placeholder = zh?'留空则使用当前视频或脚本':'Defaults to your current video or script';
    get('brief-evidence').textContent = zh?'关键画面或结果（选填）':'Key scene or result (optional)';
    get('cover-fact').placeholder = zh?'片中最值得观众看到的那一刻':'Which moment should viewers see?';
    get('cover-instruction').querySelector('summary').textContent=zh?'查看完整指令':'Preview prompt';
    get('cover-text').setAttribute('aria-label',zh?'制作指令':'Prompt');
    get('cover-download').querySelector('span').textContent = zh ? '下载原图' : 'Download JPG';
    applyDensity();
  }

  function show(i) {
    index = (i + list.length) % list.length;
    const {item,title} = list[index];
    const path = './thumbnails/' + item.file;
    get('cover-name').dataset.example = title;
    get('cover-position').textContent = (index + 1) + ' / ' + list.length;
    for (const id of ['cover-prev','cover-position','cover-next']) get(id).hidden = list.length === 1;
    get('cover-image').alt = item.hooks[0];
    get('cover-image').src = path;
    get('cover-download').href = path;
    get('cover-download').download = item.file.split('/').pop();
    const r=ThumbRecipes.recipe(item,zh);
    get('cover-format').textContent = r.name+'  ·  '+(zh?'示例 #':'Example #')+item.no;
    get('cover-material').textContent = r.idea;
    get('cover-download').title=zh?'AI 示例 · 1280 × 720 JPG · 图文已合并':'AI example · 1280 × 720 JPG · Embedded text';
    updateBrief();
  }

  function open(event, entries, start) {
    if (event.metaKey || event.ctrlKey || event.altKey || event.shiftKey || event.button > 0) return;
    event.preventDefault();
    list = entries;
    reveal(false);
    get('cover-instruction').open=false;
    show(start);
    viewer.showModal();
  }
  get('cover-close').onclick = () => viewer.close();
  viewer.addEventListener('close', () => {if(!viewer.open) local.clear()});
  get('cover-next').onclick = () => show(index + 1);
  get('cover-prev').onclick = () => show(index - 1);
  viewer.addEventListener('click', event => {
    if (event.target !== viewer) return;
    const r = viewer.getBoundingClientRect();
    if (event.clientX < r.left || event.clientX > r.right || event.clientY < r.top || event.clientY > r.bottom) viewer.close();
  });
  viewer.addEventListener('keydown', event => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.target.matches('input,textarea,select')) return;
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault();
      show(index + (event.key === 'ArrowLeft' ? -1 : 1));
    }
  });

  function tile(entries, item, title) {
    const i = entries.push({item,title}) - 1;
    const link = document.createElement('a');
    link.className = 'bezel-card cover-tile';
    link.dataset.no = item.no;
    link.href = './thumbnails/' + item.file;
    link.setAttribute('aria-haspopup','dialog');
    label(link,(zh ? '查看原图 · ' : 'View original · ') + title);
    link.innerHTML = '<div class="thumb"><img loading="lazy" decoding="async" width="1280" height="720"></div><div class="card-info"><span class="card-name"></span><span class="edit-label"></span></div>';
    const img = link.querySelector('img');
    img.alt = item.hooks[0];
    img.sizes = sizes();
    img.srcset = './thumbnails/' + item.proof + ' 384w, ' + link.href + ' 1280w';
    img.src = link.href;
    link.querySelector('.card-name').textContent = title;
    link.querySelector('.edit-label').textContent = ThumbRecipes.recipe(item,zh).name;
    link.onclick = event => open(event, entries, i);
    return link;
  }
  return {configure, tile, open, isOpen: () => viewer.open};
}
