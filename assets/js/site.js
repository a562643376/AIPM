/* Progressive enhancement. Every navigation and knowledge body is static HTML. */
(()=>{
  'use strict';
  const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
  const top=$('#top'), bar=$('#progress'), reading=$('#reading'), mobile=$('.mobile-nav');
  const reduce=()=>matchMedia('(prefers-reduced-motion: reduce)').matches;
  let queued=false,active='';
  const headings=reading?$$('.prose h2,.prose h3,.prose h4,.prose h5,.prose h6',reading).filter(h=>!h.hidden):[];
  const links=$$('.toc a,.mobile-toc a');
  function update(){
    queued=false;
    if(top)top.hidden=scrollY<500;
    if(!reading)return;
    const header=$('.site-header')?.offsetHeight||0, rect=reading.getBoundingClientRect();
    if(bar)bar.style.width=`${Math.max(0,Math.min(100,(header-rect.top)/Math.max(1,rect.height-innerHeight+header)*100))}%`;
    let current='';for(const h of headings){if(h.getBoundingClientRect().top<=header+100)current=h.id;else break;}
    if(current!==active){active=current;links.forEach(a=>{const yes=a.hash==='#'+active;a.classList.toggle('current',yes);if(yes)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');});}
  }
  function schedule(){if(!queued){queued=true;requestAnimationFrame(update)}}
  addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule);update();
  top?.addEventListener('click',()=>{window.scrollTo({top:0,behavior:reduce()?'instant':'smooth'});$('.site-header .brand')?.focus({preventScroll:true})});
  if(mobile){
    const summary=$('summary',mobile);
    document.addEventListener('click',e=>{if(mobile.open&&!mobile.contains(e.target))mobile.open=false});
    document.addEventListener('keydown',e=>{if(e.key==='Escape'&&mobile.open){mobile.open=false;summary.focus()}});
    mobile.addEventListener('click',e=>{if(e.target.closest('a'))mobile.open=false});
    matchMedia('(min-width:768px)').addEventListener('change',e=>{if(e.matches)mobile.open=false});
  }
  links.forEach(a=>a.addEventListener('click',e=>{
    const id=decodeURIComponent(a.hash.slice(1)),h=document.getElementById(id);if(!h)return;
    const details=a.closest('.mobile-toc');if(details){details.open=false;e.preventDefault();history.pushState(null,'','#'+id);h.scrollIntoView({behavior:reduce()?'instant':'smooth'});h.tabIndex=-1;h.focus({preventScroll:true});}
  }));
  async function copy(value){
    if(navigator.clipboard?.writeText){try{await navigator.clipboard.writeText(value);return true}catch{}}
    const field=document.createElement('textarea');field.value=value;field.setAttribute('readonly','');field.style.cssText='position:fixed;left:-9999px;top:0';document.body.append(field);field.select();let ok=false;try{ok=document.execCommand('copy')}catch{}field.remove();return ok;
  }
  function bindCopy(button,text,status){button.hidden=false;button.addEventListener('click',async()=>{const ok=await copy(text());button.focus({preventScroll:true});if(status)status.textContent=ok?'已复制到剪贴板':'无法自动复制，请手动选择所需内容。';else{const old=button.textContent;button.textContent=ok?'已复制':'请手动复制';setTimeout(()=>{button.textContent=old},1800)}})}
  $$('[data-copy]').forEach(b=>bindCopy(b,()=>b.dataset.copy,$('.copy-status',b.parentElement)));
  $$('.prose pre').forEach(pre=>{const b=document.createElement('button');b.type='button';b.className='code-copy';b.textContent='复制代码';pre.before(b);bindCopy(b,()=>pre.innerText,null)});
  const dialog=$('#image-dialog');
  if(dialog?.showModal){
    let opener=null;const image=$('img',dialog),caption=$('.dialog-caption',dialog),close=$('button',dialog);
    $$('.prose img').forEach(i=>{i.tabIndex=0;i.setAttribute('role','button');i.setAttribute('aria-label','放大图片：'+(i.alt||'正文配图'));i.dataset.zoom='true';const show=()=>{opener=i;image.src=i.src;image.alt=i.alt;caption.textContent=i.alt;dialog.showModal();close.focus()};i.addEventListener('click',show);i.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();show()}})});
    close.addEventListener('click',()=>dialog.close());dialog.addEventListener('click',e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close()}});
    dialog.addEventListener('close',()=>{image.removeAttribute('src');opener?.focus({preventScroll:true})});
  }
  const faq=$$('#reading .faq-item'),tools=$('.faq-tools'),toggle=$('#faq-toggle');
  if(faq.length&&tools&&toggle){tools.hidden=false;const sync=()=>{const all=faq.every(d=>d.open);toggle.setAttribute('aria-expanded',String(all));toggle.textContent=all?'收起全部问答':'展开全部问答';schedule()};toggle.addEventListener('click',()=>{const open=!faq.every(d=>d.open);faq.forEach(d=>d.open=open);sync()});faq.forEach(d=>d.addEventListener('toggle',sync));sync()}
  function openHash(){if(!location.hash)return;let id;try{id=decodeURIComponent(location.hash.slice(1))}catch{return}const el=document.getElementById(id);if(!el)return;const d=el.closest('details');if(d)d.open=true;schedule()}
  addEventListener('hashchange',openHash);openHash();
})();
