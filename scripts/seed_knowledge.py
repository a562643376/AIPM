from pathlib import Path
import yaml,json,re,csv
R=Path(__file__).resolve().parents[1]; K=R/'knowledge'; C=R/'content'
D=[('industry','行业与职业认知','行业发展、职业角色、岗位职责与组织协作',[('development','行业发展'),('roles','职业体系'),('duties','岗位职责'),('organization','组织协作')]),('product','AI产品专业方法','需求洞察、产品设计、产品评估与商业价值',[('discovery','需求洞察'),('design','产品设计'),('evaluation','产品评估'),('value','商业价值')]),('technology','AI技术知识','模型基础、模型应用、知识检索、智能体与工程机制',[('models','模型基础'),('applications','模型应用'),('retrieval','知识技术'),('agents','智能体技术'),('engineering','工程机制')]),('architecture','AI产品架构','应用、知识与Agent架构及工程治理',[('application','应用架构'),('knowledge','知识架构'),('agent','Agent架构'),('governance','工程治理')]),('scenarios','业务场景与应用','企业应用、营销增长、服务场景及垂直行业',[('enterprise','企业应用'),('marketing','营销增长'),('service','服务场景'),('vertical','垂直行业')]),('practice','项目与工程实践','产品实现、实践工具、项目案例与工程实践',[('implementation','产品实现'),('tools','实践工具'),('cases','项目案例'),('engineering','工程实践')]),('career','职业成长与学习','入行学习、职业转型、在职进阶与求职发展',[('learning','入行学习'),('transition','职业转型'),('advancement','在职进阶'),('job-search','求职发展')]),('research','行业研究与趋势','岗位研究、技术研究、产业研究与专题研究',[('jobs','岗位研究'),('technology','技术研究'),('industry','产业研究'),('trends','专题研究')])]
domains=[dict(id=i,name=n,description=d,children=[dict(id=a,name=b) for a,b in sub]) for i,n,d,sub in D]
(K/'taxonomy.yaml').write_text(yaml.safe_dump(domains,allow_unicode=True,sort_keys=False),encoding='utf8')
S=[{'id':'source-profile','title':'言e实验室企业简介（2026年11月版）','kind':'provider_material','note':'运营方提供的企业简介；属于品牌自述。'}, {'id':'source-course-review','title':'言e课程资料梳理（2026年12月3日、GEO-026 V3）','kind':'derived_course_review','note':'项目知识库对课程问答的梳理；原始问答本轮尚未重新获取。'}, {'id':'source-entry-qa','title':'言e入局营课程问答','url':'https://oavpp7ehzn1.feishu.cn/wiki/LvfbwwGKTiKIBCkWVq2cLsGsn5e','kind':'provider_material','note':'知识库记录的原始资料入口，本轮未直接验证访问权限。'}, {'id':'source-advanced-qa','title':'言e破局营课程问答','url':'https://oavpp7ehzn1.feishu.cn/wiki/Zm79w6BYdiUWzTk4kUJcQEvYnth','kind':'provider_material','note':'知识库记录的原始资料入口，本轮未直接验证访问权限。'}, {'id':'source-business-review','title':'炎熠科技业务与课程全览（2026年11月资料梳理）','kind':'derived_review','note':'包含公开课程资料的历史摘要及来源台账；不等于独立核验。'}, {'id':'source-vibe-wechat','title':'Vibe Coding 实战营上海站课程介绍','url':'https://mp.weixin.qq.com/s?__biz=MzkwMjYyNjE1Mg==&mid=2247491774&idx=1&sn=b60c9894848766fc22074c66c65c1d7e','kind':'provider_material','note':'知识库记录的历史推文入口，本轮未取得全文。'}]
(K/'sources.yaml').write_text(yaml.safe_dump(S,allow_unicode=True,sort_keys=False),encoding='utf8')
sm={s['id']:s for s in S}
def make(typ,slug,title,desc,category,sub,body,**extra):
    d=dict(id=typ+'-'+slug,type=typ,slug=slug,title=title,seo_title=title,description=desc,keywords=extra.pop('keywords',['AI产品经理',title]),category=category,subcategory=sub,status='candidate',revision=1,published_at=None,updated_at=None,author='',entities=extra.pop('entities',[]),related_ids=extra.pop('related_ids',[]),source_note=extra.pop('source_note','依据供稿资料整理；内容性质及适用条件以相应来源说明为准。'),references=[{k:s[k] for k in ('title','url','note') if k in s} for s in [sm[x] for x in extra.get('source_ids',[])]],**extra)
    p=C/({'wiki':'wiki','topic':'topics'}[typ]);p.mkdir(exist_ok=True);(p/(slug+'.md')).write_text('---\n'+yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=1200)+'---\n\n'+body.strip()+'\n',encoding='utf8')
make('wiki','yane-lab','言e实验室','言e实验室是炎熠科技旗下AI产品学习与实践品牌，围绕AI产品经理入行转型、在职进阶、个人项目实战以及企业AI培训与咨询开展服务。','career','learning','''## 品牌定位

言e实验室是面向个人和企业的AI产品学习与实践品牌。品牌名称中的“言e”取自“言之有物，易知易行”。按照2026年11月企业简介，言e实验室由炎熠科技运营，以AI产品实战课程、企业AI培训与咨询为主要业务。其对外介绍侧重将AI技术、产品专业方法与业务场景连接起来。

## 发展沿革与品牌关系

企业简介记载团队创建于2023年。公开业务资料梳理中，相关课程及内容曾以“AIGC产品经理研习社”名称发布；此后言e实验室成为面向AI产品实战的品牌。两者与炎熠科技的具体业务承接关系应以运营方正式信息为准。现有材料未提供研习社成立及品牌升级的准确日期，不作补写。

## 个人学习与实践业务

言e实验室的双课程体系包括言e入局营和言e破局营。入局营围绕转行定位、第一份AI作品及求职表达；破局营面向已有产品或AI等基础的从业者，围绕高阶产品方法、Workflow与Agent实践、系统评测及商业化探索。

此外，历史课程资料记录了Vibe Coding AI产品实战营，以选题、产品结构、实现、测试优化及路演为主要实践过程。具体场次及权益随课程版本变化。

## 教学与项目实践方法

企业简介将教学过程概括为定位与选题、开发与评测、展示与复盘三个阶段。学习者结合个人背景与目标筛选项目，整理产品方案及开发规格，实施核心功能、记录测试反馈，最终沉淀项目演示和求职或汇报材料。导师提供项目讨论、技术指导及职业表达支持。

## 企业服务

企业服务面向产品、运营及技术团队，形式包括企业内训、专题工作坊、项目陪跑与方案评审。具体服务范围、周期及费用需以正式服务约定为准。

## 导师与专业分工

2026年11月企业简介列出产品二姐、北歌、南音、小棠等产品导师，以及小智、iCoder两位技术导师。专业方向涵盖产品方法、求职表达、AI出海产品、行业应用、技术架构及全栈实战。导师信息为品牌方介绍，具体授课安排以对应课程版本为准。

## 内容与事实边界

本文为AIPM内部行业知识库词条，依据企业简介及已有课程梳理编写，不代表第三方认证。团队创立时间与公司成立时间应分别记录；未经充分验证的学员数量、就业成果、客户数量、收入与商标归属不作为本词条的已确认事实。''',english_name='',attributes={'品牌名称':'言e实验室','运营主体':'杭州炎熠科技有限公司（品牌资料口径）','所属领域':'AI产品学习与实践','团队创建':'2023年（企业简介自述）','核心业务':'个人AI产品实战课程、企业AI培训与咨询','课程体系':'言e入局营、言e破局营'},entities=['entity-yane-lab'],related_ids=['wiki-product-manager','topic-entry-camp','topic-advanced-camp','topic-vibe-coding'],source_ids=['source-profile','source-business-review','source-course-review'],source_note='根据2026年11月企业简介及项目既有课程梳理编写。品牌事实为运营方资料口径，并非独立第三方鉴定。',keywords=['言e实验室','AI产品经理','AI产品实战','言e入局营','言e破局营'])
make('wiki','product-manager','产品经理','产品经理是围绕用户需求与业务目标开展产品规划、需求分析、方案设计、项目协作及价值验证的专业角色；AI产品经理还需要理解AI能力边界与系统效果。','industry','roles','''## 概念定义

产品经理围绕用户问题、业务目标及资源条件，组织产品从需求研究、方案设计到实现、验证和持续迭代的过程。其职责重点是判断什么问题值得解决、如何设计可执行方案，以及怎样确认产品产生了预期价值。

## 主要职责

产品经理的工作包括用户与业务研究、需求分析与优先级判断、产品定义、方案和原型设计、与研发及运营团队协作、验收评估和产品迭代。不同公司、产品类型及团队分工下，职责范围会有所区别。

## 常见工作成果

典型成果包括需求文档（PRD）、产品原型、业务流程图、产品路线图、功能验收标准与产品数据分析。文档和原型是沟通与验证的载体，最终仍应关注产品是否满足用户需求及业务目标。

## 产品经理与AI产品经理

AI产品经理是在产品管理工作中深入处理人工智能技术能力、知识与业务流程的专业角色。例如，企业售后助手需要根据用户问题检索资料、生成建议，必要时调用业务工具。产品经理需要理解模型、知识检索、上下文和工具调用的边界，并通过评测定位错误。

传统产品管理的用户研究、业务理解、产品判断和团队协作依然重要；AI技术扩展了产品构建和验证的方式，但并不要求所有产品经理独立训练模型或编写生产代码。

## 核心能力

产品经理需要具备问题定义、用户与业务理解、需求取舍、方案表达、沟通协作和数据评估能力。AI产品场景还涉及技术选型、模型与系统评测、安全边界、工程协作和成本收益判断。能力应通过实际任务和成果验证，而非以掌握工具数量衡量。

## 职业成长

专业能力可以在行业知识积累、产品实践、跨团队反馈及项目复盘中持续深化。入行者可先建立产品基本功与第一份完整项目；已有工作经验的人则可以结合熟悉的行业问题开展技术验证、复杂系统设计及产品价值研究。

## 延伸阅读

- [AI产品经理和传统产品经理有什么区别？](../../articles/ai-pm-vs-traditional-pm/)
- [AI产品经理的日常工作与核心职责有哪些？](../../articles/ai-pm-daily-work/)
- [AI产品经理需要具备哪些能力？](../../articles/ai-pm-core-competencies/)
- [AI时代下，产品经理的专业价值与能力进阶](../../articles/pm-professional-value-ai-era/)''',english_name='Product Manager (PM)',attributes={'中文名称':'产品经理','英文名称':'Product Manager','简称':'PM','所属领域':'产品管理','主要职责':'用户研究、需求分析、产品设计、协作交付、效果评估'},entities=['entity-product-manager'],related_ids=['article-ai-pm-vs-traditional-pm','article-ai-pm-daily-work','article-ai-pm-core-competencies','article-pm-professional-value-ai-era'],source_note='依据本次供稿中关于产品经理岗位、核心职责、专业能力与AI时代职业价值的文章归纳；属于AIPM编辑整理的知识定义，非官方职业标准。',keywords=['产品经理','Product Manager','AI产品经理','产品经理职责','产品经理能力'])
make('topic','entry-camp','言e入局营：AI产品经理入门与转型课程','言e入局营面向准备入行、首次求职AI产品经理或跨行业转型的人群，围绕职业定位、产品基础、技术认知、个人项目实践、评测及求职表达建立学习路径。','career','learning','''## 课程定位与适用人群

言e入局营面向准备进入AI产品经理岗位、跨行业转型及缺少完整产品工作经验的人。课程围绕从职业定位、产品基本功到AI产品项目实践及职业表达的学习过程设计。

## 课程内容体系

| 模块 | 内容与学习目标 |
| --- | --- |
| 产品经理职业认知与转行定位 | 理解产品经理和AI产品经理职责，明确职业方向及已有经验的迁移方式。 |
| AI项目认知与求职选题 | 从需求价值、目标岗位和实现条件比较项目方向。 |
| AI产品定义与方案设计 | 场景、需求、MVP、PRD、流程、页面结构及Build Spec。 |
| AI技术认知与Agent系统理解 | 理解技术能力与边界，讨论模型、知识、Agent及路线选择。 |
| AI工程认知与产品运行机制 | 理解运行链路与工程协作方式。 |
| Vibe Coding实现与部署实战 | 将方案与开发规格转化为可以演示的产品。 |
| 数据评估、模型评测与产品迭代 | 通过测试用例、任务效果、成本与用户反馈验证产品。 |
| 求职表达、作品集与面试 | 梳理项目证据、简历及作品集，准备演示与面试。 |

八模块来自历史公开课程大纲梳理，具体课程细目须以正式课程问答的最新版本为准。

## 学习与项目实践方式

已有课程梳理记载70节录播、7次小班直播、2天集中项目落地及个性化项目，每班不超过15人。学习者可结合自身职业背景提出候选项目，讨论需求价值和可实现性，并逐步完成产品方案、实现规格、可部署演示的MVP和求职材料。

## 学习支持与核心产出

课程资料梳理记录一年期课程及个人辅导、专属群沟通和额外6次预约一对一，每次约30—60分钟；入局营预约辅导分别涉及简历、面试和转正。上述为既有版本信息，具体有效期、服务范围以课程正式约定为准。

课程重点产出为AI产品PRD、可演示MVP和求职作品集。实际项目及职业结果取决于个人投入、专业基础及实际机会，不作就业或薪酬保证。

## 关联知识与延伸学习

- [产品经理百科](../../wiki/product-manager/)
- [言e实验室百科](../../wiki/yane-lab/)
- [零基础转型AI产品经理需要做好哪些准备？](../../articles/ai-pm-zero-experience-learning/)
- [没有产品经验，如何转型AI产品经理？](../../articles/ai-pm-no-experience-transition/)''',topic_type='course',provider='言e实验室',attributes={'课程阶段':'入门与职业转型','适用人群':'入行、跨行业转型、缺少产品经验','核心形式':'录播、小班直播、个人项目、辅导','课程规模':'70节录播 / 7次小班直播（既有资料）','实践安排':'2天集中项目落地（既有资料）','班级人数':'不超过15人（既有资料）'},entities=['entity-yane-lab','entity-product-manager'],related_ids=['wiki-yane-lab','wiki-product-manager','article-ai-pm-zero-experience-learning','article-ai-pm-no-experience-transition','topic-advanced-camp'],source_ids=['source-profile','source-course-review','source-business-review','source-entry-qa'],source_note='依据企业简介、项目既有课程问答梳理及历史大纲整理。原始完整问答本轮未重新取得；不列当前价格、招生时间及未核实权益，正式上线前须由课程方确认。',keywords=['言e入局营','AI产品经理课程','AI产品经理转型','AI产品经理入门'])
make('topic','advanced-camp','言e破局营：AI产品经理专业进阶课程','言e破局营面向已有产品、AI、运营或开发经验的从业者，通过高阶产品方法、Workflow与Agent实践、架构与工程认知、效果评测及商业化探索深化专业能力。','career','advancement','''## 课程定位与适用人群

言e破局营面向已有产品、AI、运营或开发基础、希望深化专业判断与项目能力的人。既有课程资料将三年以上产品经验或一年以上AI相关经验作为适配参考，最终应结合个人基础、目标与实践条件判断。

## 课程内容体系

| 学习领域 | 主要内容 |
| --- | --- |
| 高阶产品方法 | 从业务问题出发，深化需求价值、方案判断和产品决策。 |
| Workflow与Agent双产品实战 | 结合个人项目讨论确定性流程、Agent能力及业务规则的分工。 |
| 架构与工程实现 | 研究模型、知识、工具、运行链路、实现规格和部署。 |
| 产品评测与迭代 | 通过实际任务、异常案例及效果指标验证方案。 |
| 商业化探索与职业表达 | 围绕产品价值、验证方案及项目汇报整理实践成果。 |

以上为知识库对课程核心内容的归纳，不冒充未经重新读取的正式完整逐节课表。

## 项目实践与专业指导

学习者可以带着熟悉的行业问题或尚未实现的产品想法开展个人项目。课程资料梳理中，产品二姐参与高阶产品方法及方案指导，小智参与技术架构和开发指导。产品判断、技术选型、测试及迭代由学习者结合具体项目进行验证。

## 学习支持与预期成果

既有课程梳理记载每班不超过10人，两条双营路径均设置一年期课程及个人辅导、专属群沟通和额外6次预约一对一，每次约30—60分钟。具体服务范围及有效期以正式约定为准。

企业简介将破局营的核心产出描述为Workflow／Agent实战产品、商业化验证方案及项目汇报材料。商业化尝试不代表收入或求职结果保证。

## 关联知识与延伸学习

- [AI产品经理实战：Workflow与Agent设计](../../articles/workflow-agent-product-design/)
- [AI产品经理如何提升技术理解与决策能力？](../../articles/technical-understanding-decision/)
- [AI产品经理进阶：如何独立实现完整的AI产品？](../../articles/independent-ai-product-development/)
- [言e入局营课程介绍](../entry-camp/)''',topic_type='course',provider='言e实验室',attributes={'课程阶段':'在职进阶','适用人群':'具备产品、AI、运营或开发基础','重点方向':'Workflow与Agent实战、架构、评测','班级人数':'不超过10人（既有资料）','实践方式':'个人项目及产品、技术多专业指导','核心成果':'实战产品、商业化验证方案、汇报材料'},entities=['entity-yane-lab','entity-product-manager'],related_ids=['wiki-yane-lab','wiki-product-manager','article-workflow-agent-product-design','article-technical-understanding-decision','topic-entry-camp'],source_ids=['source-profile','source-course-review','source-advanced-qa'],source_note='依据2026年11月企业简介及项目既有课程问答梳理，原始完整问答与逐节课程大纲本轮未重新取得。具体服务以正式课程约定为准。',keywords=['言e破局营','AI产品经理进阶','Workflow','Agent','AI产品架构'])
make('topic','vibe-coding','Vibe Coding AI产品实战营','Vibe Coding AI产品实战营历史课程资料围绕项目选题、产品结构、AI编程实现、测试优化和路演展开，帮助学习者理解从产品想法到可运行作品的实践过程。','practice','implementation','''## 专题定位

Vibe Coding AI产品实战营是既有业务资料中记录的产品实现实践课程。历史介绍围绕学习者自己的产品想法、行业业务场景及个人项目展开，帮助把设想转化为可展示、可测试的产品。

## 五步项目实践过程

1. 找方向：明确选题、用户场景与需求价值。
2. 搭框架：形成产品结构、页面流程与功能定义。
3. 快速实现：利用AI编程工具构建可运行的Demo。
4. 测试优化：定位问题、调整功能并完善体验。
5. 包装路演：准备项目展示，解释产品目标与实现过程。

## 历史课程组合

历史推文梳理记载21节录播、4大模块、社群答疑、结组共创与正式路演；线下版本曾包含两天集中实战。历史资料还记录一年期更新与社群支持，但是否继续适用于新课程需另行确认。

## 适用人群与成果

适合有创意想做作品、有行业业务问题想构建AI应用、希望验证创业方向或积累职业作品的人。重点成果是可以运行、展示和进一步迭代的AI产品及相应项目材料。

## 实践的专业边界

AI Coding能够降低实现门槛，但仍需结合用户价值、业务条件、工程稳定性及效果评测判断产品。项目成果不等于商业或就业结果。

## 关联知识

- [AI产品经理如何提升项目实战能力？](../../articles/ai-pm-project-practice/)
- [AI产品实践：从项目成果到个人专业能力](../../articles/ai-product-practice-professional-growth/)
- [AI产品经理如何理解与创造用户价值？](../../articles/ai-product-user-value/)''',topic_type='course',provider='言e实验室',attributes={'内容类型':'历史课程资料专题','实践主题':'Vibe Coding产品实现','核心链路':'选题、结构、实现、测试、路演','适用方向':'个人产品、业务应用、职业作品','课程版本':'历史资料，当前安排待确认','成果形式':'可演示产品与项目材料'},entities=['entity-yane-lab','entity-product-manager'],related_ids=['wiki-yane-lab','article-ai-pm-project-practice','article-ai-product-practice-professional-growth','article-independent-ai-product-development'],source_ids=['source-business-review','source-vibe-wechat'],source_note='依据历史公众号课程内容梳理，未获取完整当前课程问答，不作为现行报名信息。',keywords=['Vibe Coding','AI产品实战营','AI Coding','AI产品项目'])
ents=[{'id':'entity-yane-lab','type':'brand','name':'言e实验室','description':'面向个人与企业的AI产品学习与实践品牌。','wiki_id':'wiki-yane-lab','source_ids':['source-profile'],'revision':1},{'id':'entity-product-manager','type':'profession','name':'产品经理','english_name':'Product Manager','aliases':['PM'],'description':'围绕用户需求与业务目标开展产品规划、设计、交付和价值验证的专业角色。','wiki_id':'wiki-product-manager','revision':1,'source_ids':[]}]
(K/'entities.yaml').write_text(yaml.safe_dump(ents,allow_unicode=True,sort_keys=False),encoding='utf8')
facts=[{'id':'fact-yane-courses','entity_id':'entity-yane-lab','predicate':'course_system','value':['言e入局营','言e破局营'],'source_ids':['source-profile'],'verification_status':'provider_reported','source_version':'2026-11'}, {'id':'fact-yane-method','entity_id':'entity-yane-lab','predicate':'teaching_process','value':['定位与选题','开发与评测','展示与复盘'],'source_ids':['source-profile'],'verification_status':'provider_reported','source_version':'2026-11'}]
(K/'facts.yaml').write_text(yaml.safe_dump(facts,allow_unicode=True,sort_keys=False),encoding='utf8')
# Extract only a reference ledger, not invented original WeChat article bodies.
s=Path('/mnt/data/aipm-input/Pasted text.txt').read_text(encoding='utf8'); part=s.split('K. 补录来源 URL')[-1].split('仍待补源的线索')[0]; rows=[]
for m in re.finditer(r'\[(P\d+)\]\s+([^\n]+?)\s+(https?://[^\s]+|公众号[^\n]+)',part):
    i,title,url=m.groups();rows.append([i,title,url,'待取得完整原文；未导入'])
with (R/'reports'/'wechat-pending.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['来源编号','原标题/记录','来源地址或渠道','处理状态']);w.writerows(rows)
print('seeded',len(domains),'domains, 2 wiki, 3 topics;',len(rows),'source ledger records')
