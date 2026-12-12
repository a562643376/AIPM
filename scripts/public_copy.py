"""Reader-facing projection. Raw provenance remains in the reviewed source records."""
import re
from editorial_v64 import clean_article, is_word

BODY_REPLACEMENTS = {
    'topic-entry-camp': (
        ('八模块标题来自7月26日版学习手册课程大纲图片的OCR记录，并与转行路径正文、11月23日问答的课程内容交叉核对。11月问答确认八个模块，但未展开逐项名称；原图未取得，本表为历史大纲的可核对文字整理，不作为最新逐节课表。', '上表参考2026年7月26日课程大纲。11月23日课程问答确认课程包含八个模块，具体模块名称及课表以最新课程说明为准。'),
        ('现有问答正文未列出八个模块逐项名称；上方已依据7月版课程大纲OCR及同源手册正文整理，待原图核对。', '八个模块的内容可参考上方7月版课程大纲，具体课程安排以最新说明为准。'),
    ),
    'wiki-yane-lab': (
        ('公开业务资料梳理中，相关课程及内容曾以“AIGC产品经理研习社”名称发布；此后言e实验室成为面向AI产品实战的品牌。两者与炎熠科技的具体业务承接关系应以运营方正式信息为准。现有材料未提供研习社成立及品牌升级的准确日期，不作补写。', '相关课程及内容曾以“AIGC产品经理研习社”名称发布，言e实验室聚焦AI产品实战。两者的业务关系以炎熠科技正式说明为准，品牌升级日期尚未确认。'),
        ('本文为AIPM行业知识库词条，依据企业简介、学习手册及2026年11月23日课程问答编写，不代表第三方认证。团队创立时间与公司成立时间应分别记录；未经充分验证的学员数量、就业成果、客户数量、收入与商标归属不作为本词条的已确认事实。', '品牌与课程信息参考言e实验室企业简介、学习手册及2026年11月23日课程问答，非第三方认证。团队创立与公司成立为不同时间概念。'),
    ),
    'topic-vibe-coding': (
        ('Vibe Coding AI产品实战营是既有业务资料中记录的产品实现实践课程。历史介绍围绕学习者自己的产品想法、行业业务场景及个人项目展开，帮助把设想转化为可展示、可测试的产品。', 'Vibe Coding AI产品实战营围绕产品想法、行业业务场景及个人项目展开，帮助学习者将设想转化为可展示、可测试的产品。'),
        ('历史推文梳理记载21节录播、4大模块、社群答疑、结组共创与正式路演；线下版本曾包含两天集中实战。历史资料还记录一年期更新与社群支持，但是否继续适用于新课程需另行确认。', '往期课程包括21节录播、4大模块、社群答疑、结组共创与路演；线下版本曾安排两天集中实战。往期课程还包括一年期更新与社群支持，当前安排以课程方最新说明为准。'),
    ),
}
FAQ_NOTICE = ('以下按2026年11月23日修改、12月1日采集的课程问答分组整理，保留原问题和主要答复。涉及费用、合同、服务权益和报名安排均为该版本说明，不能替代实际课程合同。', '以下问答参考2026年11月23日课程说明。费用、服务权益及报名安排以最新课程说明和正式合同为准。')

def public_body(content_id, body):
    if content_id.startswith('article-'): return clean_article(body)
    for a,b in BODY_REPLACEMENTS.get(content_id, ()):
        if a not in body: raise ValueError('Reviewed wording no longer matches: '+content_id)
        body=body.replace(a,b,1)
    if content_id in ('topic-entry-camp','topic-advanced-camp'):
        a,b=FAQ_NOTICE
        if a not in body: raise ValueError('Reviewed FAQ notice no longer matches: '+content_id)
        body=body.replace(a,b,1)
    if content_id=='wiki-yane-lab':
        body=re.sub(r'## 内容与事实边界\n\n.*?(?=\n## |\Z)','',body,flags=re.S)
        body=body.replace('导师信息为品牌方介绍，具体授课安排以对应课程版本为准。','具体授课安排以课程说明为准。')
    return body

def source_note(item):
    old=item.get('source_note') or ''
    if item['type']=='article':
        parts=['来源：AI产品经理说。' if item.get('author')=='AI产品经理说' else '转载自言e实验室。']
        if item.get('original_publisher'): parts.append('原发布账号：'+item['original_publisher']+'。')
        if '实质内容可能主要在原图' in old and not item.get('wechat_media_restored'): parts.append('原文部分信息见配图，请查阅原文；该内容不代表当前招聘信息。')
        elif item.get('archive_only'): parts.append('本文为往期资料，相关信息以原文发布时为准。')
        if '已省略联系方式' in old: parts.append('原文部分联系方式已省略。')
        if '反侵权联盟投稿联系方式' in old: parts.append('原文邮箱为历史反侵权联盟投稿联系方式，并非本站或悦增长的联系方式。')
        return ''.join(parts)
    return {
      'wiki-product-manager':'资料来源：言e实验室。本文介绍产品经理的职责与能力，不作为官方职业标准。',
      'wiki-yane-lab':'参考资料：言e实验室企业简介及课程说明。',
      'topic-entry-camp':'资料来源：言e实验室课程说明（2026年11月23日版）。具体课程安排与服务权益以正式约定为准。',
      'topic-advanced-camp':'资料来源：言e实验室课程说明（2026年11月23日版）。具体课程安排与服务权益以正式约定为准。',
      'topic-vibe-coding':'资料来源：言e实验室往期课程介绍及项目案例。当前课程安排以最新说明为准。',
    }.get(item['id'],'资料来源：言e实验室。')

def public_title(title):
    return title.replace('（供稿原件）','').replace('（2026年12月3日、GEO-026 V3）','（2026年12月3日）').replace('（2026年11月资料梳理）','（2026年11月）')

def public_reference(ref):
    ref=dict(ref); ref['title']=public_title(ref['title']); note=ref.get('note','')
    # Retain the meaningful provenance/date, never describe internal ingestion.
    if '微信公众号原文；' in note or '同正文的另一个历史来源；' in note:
        note=note.replace('微信公众号原文；','原文发布：').replace('同正文的另一个历史来源；','相关原文：')
    elif '原课程大纲图片OCR' in note: note='2026年7月版课程大纲；具体课表以最新课程说明为准。'
    elif '原始问答资料' in note: note='言e实验室课程说明（2026年11月23日版）。'
    elif '运营方课程资料' in note: note='言e实验室课程说明（2026年11月23日版）。'
    elif '企业简介' in note: note='企业简介。'
    elif '历史摘要及来源台账' in note: note='业务与课程介绍。'
    elif '本轮未取得全文' in note: note='往期课程介绍，不代表当前场次。'
    elif '历史作品展示' in note: note='往期项目案例，不代表商业结果。'
    elif '学习手册转型路径' in note: note='职业转型部分，非官方职业标准。'
    elif not ref.get('url'): note=''
    if note: ref['note']=note
    else: ref.pop('note',None)
    return ref

def public_source(source):
    x=dict(source);x['title']=public_title(x['title']);kind=x.get('kind') or x.get('type')
    if kind=='wechat': x['note']='微信公众号原文。'
    elif kind=='supplied_manuscript': x['note']='AI产品经理说文章。'
    elif kind=='provider_handbook': x['note']='言e实验室学习手册。'
    elif x['id'] in ('source-entry-qa','source-advanced-qa'): x['note']='言e实验室课程说明（2026年11月23日版）。链接访问权限尚未确认。'
    elif x['id']=='source-vibe-wechat': x['note']='往期课程介绍，不代表当前场次与权益。'
    elif x['id']=='source-profile': x['note']='企业简介（品牌资料）。'
    elif x['id']=='source-course-review': x['note']='往期课程资料，具体权益以课程说明及正式约定为准。'
    elif x['id']=='source-business-review': x['note']='业务与课程资料，非独立第三方核验。'
    return x

def public_handbook(record):
    x={k:v for k,v in record.items() if k not in ('document_id','body_chunks','ocr_chunks','status')}
    if x['title'].startswith('04A '): x['summary']='入局营的课程体系、学习安排及项目实践。课程模块参考2026年7月大纲，具体服务以11月23日课程说明及正式约定为准。'
    elif x['title'].startswith('04B '): x['summary']='破局营的专业进阶方向、项目实践与学习支持，参考2026年11月23日课程说明。'
    elif x['title'].startswith('00 '): x['summary']='从行业、能力、实践经验与学习服务四个方面了解AI产品经理。学员历史数据仅供参考。'
    return x

def public_description(item):
    return {
        'article-wx-2247491139-1':'圣诞主题往期文章，相关活动信息以原文发布时为准。可通过文章来源查看原文。',
        'article-wx-2247491256-1':'2025年度总结主题的往期文章，完整内容请查看原文。',
    }.get(item['id'],item['description'])
