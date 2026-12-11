"""One-time importer. Converts supplied DOCX into Markdown and records provenance; no publication dates invented."""
from pathlib import Path
import sys, io, zipfile, re, json, hashlib, yaml, html
from docx import Document
from docx.text.paragraph import Paragraph
from docx.table import Table
from docx.oxml.ns import qn
from PIL import Image
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'content'/'articles'; OUT.mkdir(parents=True,exist_ok=True)
MEDIA=ROOT/'assets'/'images'/'articles';MEDIA.mkdir(parents=True,exist_ok=True)
# Exact source filename prefix -> stable slug, taxonomy domain, subdomain, independently written SEO description.
M=[
('001-','career-transition-blockers','career','transition','围绕AI产品经理转行中的求职受阻、项目证据、经验迁移、面试复盘及个人成长路径，分析如何将学习和实践转化为专业能力。'),
('002-','independent-ai-product-development','practice','implementation','从行业经验、产品选题、实现规格、RAG与Agent架构、AI Coding和评测迭代出发，探讨如何独立推进完整AI产品及沉淀可复用的专业资产。'),
('003-','choose-ai-pm-training','career','learning','从AI时代的产品人才需求、职业定位、个人项目实践、专业指导及持续成长出发，分析AI产品经理培训课程的选择条件和适用路径。'),
('AI产品实践：','ai-product-practice-professional-growth','practice','cases','讨论AI参与产品创造时个人贡献如何被识别，以及如何通过项目复盘、专业反馈与知识迁移，把产品成果转化为个人专业能力。'),
('AI产品经理和传统','ai-pm-vs-traditional-pm','industry','roles','通过企业售后服务等业务场景，比较AI产品经理与传统产品经理的职责、技术理解、系统决策和职业经验迁移，分析AI时代产品工作边界的变化。'),
('AI产品经理如何利用行业','industry-experience-product-innovation','product','discovery','围绕行业Know-how、需求洞察、产品机会和用户验证，探讨AI产品经理如何将已有业务经验转化为可供他人使用的产品和创新能力。'),
('AI产品经理如何提升技术','technical-understanding-decision','technology','applications','讨论AI产品经理如何理解技术适用条件、建立判断依据并参与技术决策，避免只依赖工具生成的方案而忽略业务问题与专业知识。'),
('AI产品经理如何提升项目','ai-pm-project-practice','practice','cases','分析AI产品经理从借助AI完成任务到独立掌控复杂项目的成长过程，探讨个人项目、技术理解、评测反馈和可复用实践如何积累专业能力。'),
('AI产品经理如何理解','ai-product-user-value','product','value','从产品被用户采用、功能取舍、结果可信度、完整任务成本与持续投入等问题出发，讨论AI产品经理如何理解并创造实际用户价值。'),
('AI产品经理实战：','workflow-agent-product-design','architecture','agent','通过业务规则与客户反馈分析场景，讨论Workflow和Agent的责任分配、工程认知、方案成本及效果评测，帮助理解AI产品系统设计。'),
('AI产品经理应该具备','ai-pm-technical-skills','technology','applications','围绕AI产品经理需要理解的模型、检索、Agent、工作流及技术边界，探讨怎样结合业务问题建立技术选型、验证方案和专业判断能力。'),
('AI产品经理的日常','ai-pm-daily-work','industry','duties','介绍AI产品经理的日常工作、需求研究、产品定义、技术验证、效果评测、项目交付与运营迭代，并分析AI生成结果背后的完整任务成本。'),
('AI产品经理的薪资','ai-pm-salary-factors','research','jobs','围绕AI产品经理薪酬水平、岗位需求、行业差异、专业能力与经验迁移展开分析，讨论企业评价人才的依据及职业发展中需要考虑的因素。'),
('AI产品经理职业发展','ai-pm-career-advantage','career','advancement','讨论如何识别职业发展限制、确定技术与业务机会、积累可复用的职业资本，并根据个人目标选择实践和学习资源，形成长期专业优势。'),
('AI产品经理职业转型','ai-pm-career-transition','career','transition','从过往经验迁移、个人项目、入职岗位判断及第一个任务交付出发，分析AI产品经理如何把求职准备与入职后的专业成长连接起来。'),
('AI产品经理需要具备','ai-pm-core-competencies','product','design','围绕产品决策、行业知识、技术判断、产品构建、用户价值和成果证据，系统探讨AI产品经理需要具备并持续深化的专业能力体系。'),
('AI时代下，产品经理','pm-professional-value-ai-era','industry','roles','分析AI能够辅助需求研究、PRD、原型和开发后，产品经理如何通过目标确定、需求取舍、专业判断及实际结果验证体现职业价值。'),
('AI时代，产品经理的','pm-professional-growth-ai-era','career','advancement','结合个人AI产品作品，探讨产品经理如何从产品想法、专业反馈、多视角判断和持续实践中积累专业能力，理解AI时代的成长价值。'),
('企业面试','ai-pm-interview-competencies','career','job-search','围绕AI产品经理面试中的业务理解、技术认知、项目判断及个人贡献证据，分析企业如何识别专业能力以及求职者如何展示成长过程。'),
('大厂与中小企业','ai-pm-large-vs-small-companies','industry','organization','比较大厂与中小企业AI产品经理面对的产品问题、技术条件、组织协作及成长机会，讨论如何结合行业经验和实际工作责任选择发展环境。'),
('没有产品经验','ai-pm-no-experience-transition','career','transition','分析缺少产品工作经验的人如何利用已有行业经历、主动创造产品实践、获得专业反馈并积累可验证的项目证据，推进AI产品经理职业转型。'),
('现在招AI产品经理','ai-pm-hiring-company-types','research','jobs','讨论哪些类型的公司需要AI产品经理、软件企业与传统产业的AI应用需求、城市机会及企业用工条件，帮助读者理解岗位需求与个人适配。'),
('零基础转型','ai-pm-zero-experience-learning','career','learning','从过往职业经验、技术学习价值、个人项目、产品基本功、AI系统理解及实践反馈出发，梳理零基础转型AI产品经理需要做的准备。'),
('2027年','ai-pm-career-outlook-2027','research','trends','以2026年末为观察视角，讨论2027年AI产品经理可能深入的行业应用、Agent、评测及智能系统方向，以及如何积累长期专业能力。'),
('AI产品经理怎么学','ai-pm-project-learning-path','career','learning','结合项目实践探讨AI产品经理的学习路径，从熟悉的业务需求、工程判断、产品评测到项目复用，说明怎样将AI知识转化为持续成长的专业能力。'),
('AI产品经理需求增长','ai-pm-demand-and-skills','research','jobs','结合AI人才需求与职业能力变化，分析为何学习AI工具并不自动形成岗位竞争力，以及如何通过已有经验、个人项目和专业反馈推进成长。'),
('AI时代，产品经理还','pm-career-company-choice','career','advancement','比较大厂、创业公司及其他行业AI应用带来的职业成长条件，围绕个人能力缺口、业务问题、产品责任和实践机会讨论公司选择。'),
('AI时代，如何突破','career-bottleneck-ai-era','career','transition','探讨AI降低产品实现门槛后，职场人如何识别成长瓶颈、迁移行业经验、积累AI产品实践及求职证据，扩大未来的职业选择空间。'),
('同样是AI产品经理','ai-pm-city-comparison','research','jobs','从北京、上海、深圳、杭州的AI产品工作场景出发，讨论不同城市的产业特点、岗位方向、职业背景适配及专业能力积累。')]

def esc_md(s):
    return s.replace('\\','\\\\').replace('*','\\*').replace('_','\\_').replace('`','\\`').replace('[','\\[').replace(']','\\]').replace('<','&lt;').replace('>','&gt;')

def para_md(p):
    # Preserve bold, italic and actual hyperlink targets. Include all visible text, even OOXML hyperlinks.
    chunks=[]
    for child in p._p:
        tag=child.tag.rsplit('}',1)[-1]
        if tag not in ('r','hyperlink'): continue
        rr=[child] if tag=='r' else child.xpath('./w:r')
        parts=[]
        for r in rr:
            t=''.join(r.xpath('.//w:t/text()'))
            if not t: continue
            t=esc_md(t)
            b=r.xpath('./w:rPr/w:b'); it=r.xpath('./w:rPr/w:i')
            left=t[:len(t)-len(t.lstrip())]; right=t[len(t.rstrip()):] if t.rstrip()!=t else ''; mid=t.strip()
            if mid:
                if b and b[0].get(qn('w:val'),'1') not in ('0','false'): mid='**'+mid+'**'
                if it and it[0].get(qn('w:val'),'1') not in ('0','false'): mid='*'+mid+'*'
            parts.append(left+mid+right if mid else t)
        txt=''.join(parts)
        if tag=='hyperlink' and txt:
            rid=child.get(qn('r:id'))
            url=p.part.rels[rid].target_ref if rid and rid in p.part.rels else ''
            if url.startswith(('https://','http://')):txt=f'[{txt}]({url})'
        chunks.append(txt)
    return ''.join(chunks).strip()

def write_doc(zip_path, z, name):
    matches=[x for x in M if name.startswith(x[0])]
    assert len(matches)==1, (name,matches)
    _,slug,domain,sub,desc=matches[0]
    d=Document(io.BytesIO(z.read(name))); pars=[p for p in d.paragraphs if p.text.strip()]; title=pars[0].text.strip(); shift=1 if pars[0].style.name=='Title' else 0
    md=[]; images=[]; tablecount=0; headings=0; seen_title=False; alltext=[]
    for child in d.element.body:
        tag=child.tag.rsplit('}',1)[-1]
        if tag=='p':
            p=Paragraph(child,d); t=para_md(p); plain=p.text.strip(); style=p.style.name
            if plain and not seen_title:
                seen_title=True; continue
            if t:
                if style.startswith('Heading '):
                    level=max(2,min(6,int(style.split()[-1])+shift)); t='#'*level+' '+esc_md(plain); headings+=1
                elif style.startswith('List Bullet'): t='- '+t
                elif style.startswith('List Number'): t='1. '+t
                md.append(t); alltext.append(plain)
            for dr in p._p.xpath('.//w:drawing'):
                props=dr.xpath('.//wp:docPr'); alt=props[0].get('descr','') if props else ''
                for b in dr.xpath('.//a:blip'):
                    rid=b.get(qn('r:embed'))
                    if not rid:continue
                    im=Image.open(io.BytesIO(d.part.related_parts[rid].blob)).convert('RGB'); imgname=f'{slug}-{len(images)+1:02d}'
                    path=f'assets/images/articles/{imgname}.webp'; im.save(ROOT/path,'WEBP',quality=88,method=4)
                    sm=im.copy();sm.thumbnail((760,760)); sm.save(ROOT/f'assets/images/articles/{imgname}-760.webp','WEBP',quality=85,method=4)
                    images.append({'path':path,'alt':alt or f'{title}配图（原文未提供替代文本，待人工核对）','width':im.width,'height':im.height,'small_path':f'assets/images/articles/{imgname}-760.webp','small_width':sm.width})
                    md.append(f'![{esc_md(images[-1]["alt"])}](../../{path})')
        elif tag=='tbl':
            tbl=Table(child,d); rows=[]
            for row in tbl.rows:
                vals=[]
                for cell in row.cells:
                    s=' / '.join(p.text.strip() for p in cell.paragraphs if p.text.strip()); vals.append(esc_md(s).replace('|','\\|'))
                rows.append(vals)
            if rows:
                n=max(map(len,rows)); rows=[r+['']*(n-len(r)) for r in rows]; md.append('\n'.join(['| '+' | '.join(rows[0])+' |','| '+' | '.join(['---']*n)+' |']+['| '+' | '.join(r)+' |' for r in rows[1:]])); tablecount+=1
    # Preserve supplied terminology and author line; avoid inferring the author for unsigned copies.
    authors=re.findall(r'内容出品[：:]\s*([^\n]+)', '\n'.join(alltext))
    author=authors[-1].strip() if authors else ''
    refs=[]
    for u in re.findall(r'https?://[^\s<>)，。；]+','\n'.join(md)):
        if u not in [r['url'] for r in refs]: refs.append({'title':u,'url':u,'note':'原文链接，尚未独立核验'})
    topics=[]
    if '入局营' in '\n'.join(alltext) or domain=='career':topics.append('topic-entry-camp')
    if '破局营' in '\n'.join(alltext) or domain in ('practice','technology','architecture'):topics.append('topic-advanced-camp')
    if 'Vibe Coding' in title or 'Vibe Coding' in '\n'.join(alltext) and domain=='practice':topics.append('topic-vibe-coding')
    entities=['entity-product-manager']
    if re.search(r'言[eEＥｅ]实验室|言[eE]入局营|言[eE]破局营', '\n'.join(alltext)): entities.append('entity-yane-lab')
    keywords=['AI产品经理', {'career':'职业成长','industry':'岗位职责','technology':'AI技术','product':'产品方法','practice':'项目实践','architecture':'Agent架构','research':'行业研究'}[domain]]
    if 'RAG' in title:keywords.append('RAG')
    if 'Agent' in title:keywords.append('Agent')
    meta={'id':'article-'+slug,'type':'article','slug':slug,'title':title,'seo_title':title,'description':desc,'keywords':keywords,'category':domain,'subcategory':sub,'author':author,'published_at':None,'updated_at':None,'status':'candidate','revision':1,'entities':entities,'related_ids':topics,'source_note':'来自用户提供的文章文档。正文按原稿导入，未将文档修改时间当作发布日期；署名及转载授权需在公开发布前确认。','source_file':f'{zip_path.name}/{name}','references':refs,'images':images}
    out='---\n'+yaml.safe_dump(meta,allow_unicode=True,sort_keys=False,width=1200)+'---\n\n'+'\n\n'.join(md)+'\n'; (OUT/f'{slug}.md').write_text(out,encoding='utf-8')
    return {'id':meta['id'],'title':title,'source':meta['source_file'],'author':author or '未明确','paragraphs':len(alltext),'heading_count':headings,'table_count':tablecount,'image_count':len(images),'body_characters':sum(map(len,alltext)),'sha256':hashlib.sha256(z.read(name)).hexdigest(),'original_publication':'待确认','status':'candidate'}

def main(paths):
    rows=[]
    for path in paths:
        p=Path(path)
        with zipfile.ZipFile(p) as z:
            for name in z.namelist():
                if name.endswith('.docx'):rows.append(write_doc(p,z,name))
    assert len(rows)==len(M),(len(rows),len(M))
    (ROOT/'reports'/'article-import.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
    print('Imported',len(rows),'documents',sum(x['image_count'] for x in rows),'image placements',sum(x['table_count'] for x in rows),'tables')
if __name__=='__main__':main(sys.argv[1:])
