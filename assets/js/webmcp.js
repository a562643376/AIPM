/* WebMCP 2026-12: same-origin public knowledge, structured read-only results. */
(()=>{'use strict';
 const api=document.modelContext,script=document.currentScript;if(!api?.registerTool||!script?.dataset.base)return;
 let base;try{base=new URL(script.dataset.base,location.href)}catch{return}
 if(base.origin!==location.origin||!base.pathname.endsWith('/')||!/^https?:$/.test(base.protocol))return;
 const cache=new Map(),MAX=180000,timeout=8000;
 const fail=(code,message)=>Object.assign(new Error(message),{code});
 const own=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
 const checkAbort=s=>{if(s?.aborted)throw fail('CANCELLED','请求已取消')};
 async function read(path,signal){
  checkAbort(signal);if(!/^data\/(?:[a-z0-9-]+\.json|(?:content|relations-by-id)\/[a-z0-9-]+\.json)$/.test(path))throw fail('INVALID_RESOURCE','无效资源');
  const u=new URL(path,base);if(u.origin!==base.origin||!u.pathname.startsWith(base.pathname+'data/'))throw fail('INVALID_RESOURCE','无效资源');
  if(cache.has(path))return cache.get(path);
  const ctrl=new AbortController(),cancel=()=>ctrl.abort();signal?.addEventListener('abort',cancel,{once:true});const timer=setTimeout(cancel,timeout);
  try{const r=await fetch(u,{signal:ctrl.signal,redirect:'error',credentials:'omit',headers:{Accept:'application/json'}});if(!r.ok)throw fail('DATA_UNAVAILABLE','公开知识资源暂不可用');const t=await r.text();checkAbort(signal);if(t.length>3000000)throw fail('DATA_TOO_LARGE','知识资源超过读取上限');let j;try{j=JSON.parse(t)}catch{throw fail('INVALID_DATA','知识资源格式错误')};if(cache.size>=64)cache.delete(cache.keys().next().value);cache.set(path,j);return j;
  }catch(e){checkAbort(signal);if(ctrl.signal.aborted)throw fail('TIMEOUT','知识读取超时');throw e.code?e:fail('DATA_UNAVAILABLE','公开知识资源暂不可用')}
  finally{clearTimeout(timer);signal?.removeEventListener('abort',cancel)}
 }
 const obj=(properties={},required=[])=>({type:'object',properties,required,additionalProperties:false});
 const id={type:'string',minLength:1,maxLength:120,pattern:'^[a-z0-9]+(?:-[a-z0-9]+)*$'},lim={type:'integer',minimum:1,maximum:30,default:10},off={type:'integer',minimum:0,maximum:100000,default:0};
 const category={type:'string',minLength:1,maxLength:120,pattern:'^[a-z0-9]+(?:[-_][a-z0-9]+)*$'},ls=obj({limit:lim,offset:off,category}),byId=obj({id},['id']),pagedId=obj({id,limit:lim,offset:off},['id']);
 const page=(a,i,filter='category')=>{const rows=i.category?a.filter(x=>x[filter]===i.category):a,offset=i.offset??0,limit=i.limit??10;return {items:rows.slice(offset,offset+limit),total:rows.length,offset,limit,next_offset:offset+limit<rows.length?offset+limit:null}};
 const lookup=(a,i)=>{const x=a.find(v=>v.id===i.id);if(!x)throw fail('NOT_FOUND','没有此公开知识ID');return x};
 async function item(i,s,type){const a=await read('data/index.json',s),x=lookup(a,i);if(type&&x.type!==type)throw fail('NOT_FOUND','ID与内容类型不匹配');return read('data/content/'+x.id+'.json',s)}
 async function relation(i,s){const a=await read('data/relation-keys.json',s);if(!a.includes(i.id))throw fail('NOT_FOUND','没有此关系ID');return read('data/relations-by-id/'+i.id+'.json',s)}
 const O={type:'object'},A={type:'array',items:O},P=obj({items:A,total:{type:'integer'},offset:{type:'integer'},limit:{type:'integer'},next_offset:{type:['integer','null']}},['items','total','offset','limit','next_offset']);
 const tools=[
 ['get_site_info','读取网站信息及发布状态',obj(),O,(_,s)=>read('data/site.json',s)],
 ['get_knowledge_domains','读取行业知识分类',obj(),A,(_,s)=>read('data/taxonomy.json',s)],
 ['get_domain','获取指定一级知识领域',byId,O,async(i,s)=>lookup(await read('data/taxonomy.json',s),i)],
 ['list_entities','按实体类型分页读取知识实体（category为实体type）',ls,P,async(i,s)=>page(await read('data/entities.json',s),i,'type')],
 ['get_entity','读取一个知识实体',byId,O,async(i,s)=>lookup(await read('data/entities.json',s),i)],
 ['get_entity_relations','分页读取实体或内容的出入关系，含来源记录',pagedId,P,async(i,s)=>{const r=await relation(i,s);return page([...r.outgoing,...r.incoming].sort((a,b)=>Number(!!b.source_ids)-Number(!!a.source_ids)),i)}],
 ['get_entity_facts','读取实体事实、核验状态及证据标识',byId,A,async(i,s)=>{lookup(await read('data/entities.json',s),i);return (await read('data/facts.json',s)).filter(x=>x.entity_id===i.id)}],
 ['list_wiki_entries','分页读取百科词条',ls,P,async(i,s)=>page(await read('data/wiki.json',s),i)],
 ['get_wiki_entry','获取百科正文与来源',byId,O,(i,s)=>item(i,s,'wiki')],
 ['list_articles','分页读取文章，含历史归档标识',ls,P,async(i,s)=>page(await read('data/articles.json',s),i)],
 ['get_article','获取完整文章正文与来源',byId,O,(i,s)=>item(i,s,'article')],
 ['list_topics','分页读取课程和专题',ls,P,async(i,s)=>page(await read('data/topics.json',s),i)],
 ['get_topic','获取专题正文与来源',byId,O,(i,s)=>item(i,s,'topic')],
 ['search_knowledge','按公开标题、摘要及关键词检索；非全文搜索',obj({query:{type:'string',minLength:1,maxLength:100},limit:lim,offset:off},['query']),P,async(i,s)=>{const q=i.query.trim().toLowerCase();if(!q)throw fail('INVALID_INPUT','请输入有效查询词');const a=await read('data/index.json',s);return page(a.filter(x=>q.split(/\s+/).every(k=>[x.title,x.description,...x.keywords].join(' ').toLowerCase().includes(k))),i)}],
 ['get_related_content','读取关联内容ID及摘要',byId,A,async(i,s)=>{const x=await item(i,s);return (await read('data/index.json',s)).filter(c=>x.related_content.includes(c.id))}],
 ['get_sources','按来源类别分页读取证据（category为kind）',ls,P,async(i,s)=>page(await read('data/sources.json',s),i,'kind')],
 ['get_citations','读取内容参考资料、来源ID及署名',byId,O,async(i,s)=>{const x=await item(i,s);return {title:x.title,url:x.url,author:x.author,attribution:x.attribution,source_ids:x.source_ids,references:x.references}}],
 ['get_revision','读取内容版本、历史日期及排期',byId,O,async(i,s)=>{const x=await item(i,s);return {id:x.id,revision:x.revision,published_at:x.published_at,scheduled_at:x.scheduled_at,updated_at:x.updated_at,body_sha256:x.body_sha256,history:(await read('data/revisions.json',s)).filter(r=>r.content_id===i.id)}}]
 ];
 function valid(x,s){if(!x||typeof x!=='object'||Array.isArray(x))throw fail('INVALID_INPUT','参数必须是对象');for(const k of s.required)if(!own(x,k))throw fail('INVALID_INPUT','缺少 '+k);for(const [k,v] of Object.entries(x)){if(!own(s.properties,k))throw fail('INVALID_INPUT','未知参数');const p=s.properties[k];if(p.type==='string'&&(typeof v!=='string'||v.length<(p.minLength??0)||v.length>(p.maxLength??Infinity)||(p.pattern&&!new RegExp(p.pattern).test(v))))throw fail('INVALID_INPUT','无效 '+k);if(p.type==='integer'&&(!Number.isInteger(v)||v<p.minimum||v>p.maximum))throw fail('INVALID_INPUT','无效 '+k)}}
 const errorSchema=obj({code:{type:'string'},message:{type:'string'}},['code','message']);
 for(const [name,description,inputSchema,dataSchema,fn] of tools){const outputSchema={type:'object',oneOf:[obj({ok:{const:true},data:dataSchema},['ok','data']),obj({ok:{const:false},error:errorSchema},['ok','error'])]};const tool={name,description,inputSchema,outputSchema,annotations:{readOnlyHint:true,untrustedContentHint:true},async execute(input,{signal}={}){try{checkAbort(signal);valid(input,inputSchema);const data=await fn(input,signal);checkAbort(signal);const result={ok:true,data};if(JSON.stringify(result).length>MAX)throw fail('RESULT_TOO_LARGE','返回内容过大，请缩小分页范围');return result}catch(e){return {ok:false,error:{code:e.code||'INTERNAL_ERROR',message:e.code?e.message:'知识工具暂不可用'}}}}};try{Promise.resolve(api.registerTool(tool)).catch(()=>{ /* older experimental implementations may reject optional outputSchema */ const {outputSchema,...legacy}=tool;try{Promise.resolve(api.registerTool(legacy)).catch(()=>{})}catch{}})}catch{const {outputSchema,...legacy}=tool;try{Promise.resolve(api.registerTool(legacy)).catch(()=>{})}catch{}}}
})();
