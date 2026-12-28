// The example is visual reference only. A recipe describes roles that a NEW subject can fill.
;(function(root){
'use strict'
const groups=[
 ['1 3 24 115 130','产品亮相','把最能说明用途的东西放大，让使用结果从它身上延伸出来。','Product reveal','Light a single hero object like a studio shot. Let a visible result emerge from it.'],
 ['2 6 26 38 39 86 93 100 101 104 106 108 109 114','内部揭秘','剖开主体的一小块，用强光标出真正起作用的部件。','Inside the object','Cut away one section of a recognizable object. Light the part that explains how it works.'],
 ['4 32 34 57','一变多','从一个动作出发，让几条清晰的路径通向不同结果。','One to many','Start with one visible trigger. Branch into distinct outcomes connected by a single visual motif.'],
 ['5 10 17 56 61 63 64 118','累积效应','把第一步和最终规模放进同一画面，用重复的物体表现增长。','Compounding','Show a tiny first step and the resulting scale in one perspective. Repeat a tangible unit to show growth.'],
 ['7 29 30 35 70 76 125','胜负悬念','把领先者与挑战者并排，定格在决定结果的那一刻。','Close contest','Place two leading contenders together. Freeze the deciding moment and leave the result in question.'],
 ['8 21 23 33 36 59 79 95','前后变化','固定视角和参照物，只突出最值得比较的变化。数字必须有出处。','Before and after','Hold framing and scale steady. Isolate one meaningful change. Use only documented numbers.'],
 ['9 37 58','两难选择','从同一个起点分出两种选择，用可见的代价或结果做对照。','Two choices','Branch from one starting point. Contrast the visible cost or consequence of each choice.'],
 ['11 128 129','大字海报','让一个关键词成为画面主体，用一处错位、缺口或形变解释它。','Type as image','Make a keyword the subject. One gap, shift or distortion should illustrate its meaning.'],
 ['12 22 54 124 127','隐藏联系','把信息收成一张关系网，只点亮最值得追踪的一条线。','Hidden connections','Build a network of details, then light just one connection worth following.'],
 ['13 16 44','数字冲击','提取一个让人意外的真实数字，再放一件能解释它的实物。','The telling number','Pair a surprising verified number with one physical object that explains it.'],
 ['14 20 84 99 120 122','漫画反转','左下放大一个小动作，右边画出意外反应。顶部用短句突出动作词。','Comic reversal','Enlarge a small action at lower left. Show the surprising reaction on the right. Emphasize a verb at the top.'],
 ['15 25 27 50 75 91 132','找线索','把答案藏在几个相似选项里，给一条看得见的线索，留给观众判断。','Spot the clue','Present a small set of plausible choices. Include one visible clue without revealing the answer.'],
 ['18 42 51 78 123 126','证据特写','让一份物证占据前景，圈出会改变判断的细节，其余信息退到背景。','Evidence close-up','Place a tangible clue in front. Mark one detail that changes the interpretation and mute the rest.'],
 ['19 31 43 45 46 48 53 92 98 121','临界一刻','定格在结果发生前一瞬，用光线或视线把两个将要碰面的元素连起来。','On the brink','Freeze just before the outcome. Use light or eye direction to connect two elements about to meet.'],
 ['28 85 87 97 117','看见隐形过程','用一道光、一条轨迹或一次形变，显出平常看不见的变化。','Make it visible','Reveal a normally invisible event through a light ray, a trace or a physical distortion.'],
 ['40 47 52 62 73 77 82 83','局势翻转','把转折点放在画面中心，靠方向和色彩讲清局势为何逆转。','Turning point','Center the pivotal moment. Opposing motion and color should reveal what changed.'],
 ['41 55 60 67 71 72 74','边界之谜','拉近一个反常的边界或狭窄通道，保留周围轮廓交代位置。','An unusual boundary','Zoom in on a surprising boundary or narrow passage. Preserve the surrounding silhouette for context.'],
 ['65 68 69 81 96','路线追踪','简化沿途信息，突出起点、目的地和中间最关键的拐点。','Trace the route','Simplify the terrain. Keep the start, destination and one decisive bend.'],
 ['49 66 80 89 102 113 116','尺度反差','把陌生的尺度和熟悉的参照物放在同一视角，保留真实比例。','Scale contrast','Set the unfamiliar next to a familiar reference in one perspective. Keep relative scales accurate.'],
 ['88 90 94 103 105 107 110 111 112','机制追踪','只追踪一个物体、受力点或信号，突出它发生作用的位置。','Follow the mechanism','Follow one object, force or signal and emphasize the precise point where it acts.'],
 ['119','以小胜大','并排摆出两个看似实力悬殊的对象，留下决定胜负的细节。','An uneven match','Stage a lopsided contest and include the small detail that decides it.'],
 ['131','故事瞬间','用近景角色的视线引向远处的目标，留一处空白给观众想象。','Story moment','Use the gaze of a foreground character to lead to a distant goal. Leave room for imagination.']
]
const map=new Map()
for(const [ids,...row] of groups)for(const n of ids.split(' '))map.set(Number(n),row)
function recipe(item,zh=true){
 const row=map.get(+item.no)
 const offset=zh?0:2
 return {name:row[offset],idea:row[offset+1]}
}
function brief(item,zh,topic='',evidence='',vertical=false){
 const {name,idea}=recipe(item,zh)
 const source='docs/thumbnails/'+item.file
 const subject=topic.trim()||(zh?'使用当前视频或脚本的主题':'Use my current video or script')
 const fact=evidence.trim()
 const size=vertical?'9:16 · 1080×1920':'16:9 · 1280×720'
 return (zh?[
  '请用 explainer-video Skill 为我的视频做缩略图（'+size+'）。',
  '我的主题：'+subject,fact&&'片中关键画面或事实：'+fact,
  '构图参考 #'+item.no+'「'+name+'」：'+idea,
  vertical&&'为竖屏重新安排主次关系和文字留白，保留关键动作，不要直接裁切横图。',
  '如能读取 '+source+'，参考它的视角、笔触、光影、配色和文字层级。请替换示例主体和大字，内容完全来自我的视频。',
  '先看我的脚本或素材。缺少关键事实先问我，别编数字。围绕一个真实看点写 5 句短文案，跟随视频语言，与标题互补。',
  '给我 3 张方案。A 沿用参考构图，B 换成结果，C 放大一处线索。每张用不同的关键画面。用干净底图，文字独立可改，避开右下角时长。若缺画面，先给我对应的无字生图提示词，不用无关占位图。',
  '按 168 像素宽检查可读性，交付对比预览、JPG 和可编辑源文件。不改标题或视频，不上传。'
 ]:[
  'Use the explainer-video Skill to make thumbnails for my video ('+size+').',
  'My topic: '+subject,fact&&'Key scene or fact: '+fact,
  'Composition #'+item.no+' · '+name+'. '+idea,
  vertical&&'Recompose for portrait. Preserve the key action and reserve space for type. Avoid cropping a wide image.',
  'If available, study '+source+' for perspective, finish, lighting, palette and type hierarchy. Replace its objects and words with material from my video.',
  'Read my script or footage first. Ask for missing evidence. Never invent numbers. Write five short hooks in the video language that complement the title.',
  'Show three distinct shots. A follows the reference composition, B shows the consequence, C zooms into a clue. Use clean artwork with editable type and keep the lower right clear. If imagery is missing, give me text-free art prompts first. No unrelated placeholders.',
  'Check at 168 px wide. Deliver a comparison, JPGs and editable sources. Leave the title and video intact. Do not upload.'
 ]).filter(Boolean).join('\n')
}
root.ThumbRecipes={recipe,brief}
})(globalThis)
