---
id: article-yu-yi-jian-suo-semantic-search
type: article
slug: yu-yi-jian-suo-semantic-search
title: "语义检索（Semantic Search）"
seo_title: "语义检索（Semantic Search）"
description: "语义检索（Semantic Search）是根据查询与候选信息之间的含义相关性寻找内容的一类检索方法。"
keywords:
- "AI产品经理"
- "RAG"
category: product
subcategory: evaluation
author: AI产品经理说
author_kind: Organization
author_entity: null
published_at: '2026-12-31'
updated_at: null
status: published
revision: 1
entities:
- entity-ai-product-manager
about_entities:
- entity-ai-product-manager
mention_entities: []
related_ids: []
source_note: 转载自言e实验室。依据授权归档原稿整理；本站实际发布时间另行记录。
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/036_语义检索（Semantic Search）.md"
source_ids:
- source-yane-archive-yu-yi-jian-suo-semantic-search
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 语义检索（Semantic Search）

语义检索（Semantic Search）是根据查询与候选信息之间的含义相关性寻找内容的一类检索方法。与主要依赖词语字面重合的检索方式相比，语义检索可以考虑同义表达、上下文和概念联系，因此常用于自然语言问答、文档搜索与人工智能知识应用。

## 技术实现方式
一种常见实现是通过嵌入模型分别将查询和文档转换为向量，再依据向量相似度获取候选结果。另一种方式是使用能够同时理解查询与文档的模型，对初步召回的候选进行相关性评分。语义检索不等同于向量检索，前者描述检索目标，后者描述一种实现方式。系统也可以结合术语词典、知识图谱和业务规则改善相关性判断。

## 与关键词检索的差异
关键词检索对于准确的产品型号、合同编号、姓名及特定术语通常具有优势。语义检索则适合用户描述与文档表述不一致的情况。两类方法都可能返回无关内容，尤其是在查询过于模糊、词义存在歧义或专业知识不足时。混合检索可以利用二者的互补特点，但需要通过实际测试确认组合后的效果。

## 应用示例
用户在企业服务台输入“电脑开机后屏幕一直不亮”，资料标题可能写作“终端设备显示异常排查”。语义检索可以帮助发现相关文档，关键词搜索则可以辅助匹配用户补充的设备型号。若文档适用于不同操作系统，系统还需通过元数据或者追问确定正确范围。搜索结果应展示具体来源，以便人员确认。

## 评测与适用边界
评价语义检索时，可以预先确定每个测试问题对应的相关文档，检查它们是否出现在前若干条结果中，并分析排序位置。召回率关注相关资料是否被找到，精确率关注返回资料中有多少真正相关。不同业务还需要考虑检索时延及错误后果。语义相似不等于事实相同，例如“允许”和“不允许”可能出现在高度相似的语境中。对于制度、合同和数值信息，必须结合完整原文、适用条件与版本进行确认，不能仅凭相似分数生成结论。

**相关词条：** 向量嵌入、向量数据库、混合检索、重排序、召回率。

## 参考资料

1. Microsoft Learn：RAG信息检索阶段（中文）
2. Microsoft Learn：混合搜索概述（中文）
