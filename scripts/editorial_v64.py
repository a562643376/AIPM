"""Public editorial presentation and partner disclosure; original source records remain intact."""
import re
SITE_DESCRIPTION = '聚焦AI产品经理的行业研究、产品方法、技术解析与项目实践，面向从业者、学习者提供专业、可追溯的内容参考。'
BRAND_NAME = '言e实验室'
BRAND_INTRO = '言e实验室是杭州炎熠科技有限公司旗下品牌，“言e”取自“言之有物，易知易行”。面向个人与企业提供AI赋能服务及端到端智能化解决方案，团队成员包括头部企业资深产品经理、全栈研发、CTO等专业角色。'
BRAND_HISTORY = '据言e实验室企业介绍，团队创建于2023年，拥有三年多的大模型相关培训经验，已培育上千位AI原生人才，服务企业数十家。'
BRAND_STATS = [('2023','团队创立年份'),('1000+','培育AI原生人才'),('数十家','服务企业客户')]
BRAND_SERVICES = [('我们做什么','AI产品实战课程、企业AI培训与咨询。'),('为谁服务','计划转型AI产品经理的人群、已有产品经验并希望深入学习的从业者，以及需要AI能力的企业团队。'),('怎么带','录播、直播、项目实战与一对一指导相结合，以可打开、可演示的产品作品为实践目标。')]
BRAND_NOTE = '以上品牌及服务信息来自言e实验室企业介绍，具体课程与服务以品牌方最新说明为准。'
# Only independent credit lines, never ordinary mentions or source links.
CREDIT = re.compile(r'(?m)^[ \t]*(?:\*\*|__)?(?:内容出品|内容制作|出品方|出品|内容供稿)[ \t]*[:：][ \t]*言[eE]实验室(?:\*\*|__)?[。！.!]?[ \t]*(?:\n|$)')
def clean_article(body):
    return CREDIT.sub('',body).strip()
def is_word(item):
    return item.get('type')=='article' and str(item.get('source_file','')).lower().endswith(('.docx','.doc'))
def is_editorial(item):
    return is_word(item) or (item.get('type')=='article' and item.get('author')=='AI产品经理说')

def editorial_author(item):
    if is_editorial(item):
        item.update(author='AI产品经理说',author_kind='Organization',author_entity=None,attribution='AI产品经理说')
    return item

def brand_context():
    return dict(name=BRAND_NAME,intro=BRAND_INTRO,history=BRAND_HISTORY,stats=BRAND_STATS,services=BRAND_SERVICES,note=BRAND_NOTE)

def brand_markdown():
    return '\n\n## 关于言e实验室\n\n'+BRAND_INTRO+'\n\n'+BRAND_HISTORY+'\n\n'+'\n'.join('- '+a+'：'+b for a,b in BRAND_STATS)+'\n\n'+'\n\n'.join('**'+a+'**\n\n'+b for a,b in BRAND_SERVICES)+'\n\n'+BRAND_NOTE+'\n'
