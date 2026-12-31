---
id: article-jian-suo-zeng-qiang-sheng-cheng-rag
type: article
slug: jian-suo-zeng-qiang-sheng-cheng-rag
title: "检索增强生成（RAG）"
seo_title: "检索增强生成（RAG）"
description: "检索增强生成（RAG）是一种在生成模型处理问题时引入外部检索信息的技术方法。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/031_检索增强生成（RAG）.md"
source_ids:
- source-yane-archive-jian-suo-zeng-qiang-sheng-cheng-rag
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 检索增强生成（RAG）

检索增强生成（RAG）是一种在生成模型处理问题时引入外部检索信息的技术方法。它将知识检索与模型生成连接起来，使系统可以依据文档、数据库或其他信息源完成回答，而不必完全依赖模型训练阶段所获得的知识。RAG适用于需要及时更新知识、提供出处或使用企业内部资料的人工智能应用。

## 系统组成与处理过程
典型系统包含知识准备、检索和生成三个环节。知识准备阶段将原始文件解析为便于访问的内容，建立索引并保存来源信息。收到问题后，系统可以先识别查询条件，再从索引中获取候选资料。候选资料经过筛选和组织后，与问题共同进入模型上下文。最终回答可附上文档名称、章节或链接供用户查证。检索既可以使用关键词，也可以使用向量相似度或其他查询机制。

## 知识更新与模型微调
检索增强生成通常通过更新外部信息来改变模型能够访问的知识，不要求每次知识变化都重新训练模型。模型微调侧重通过训练调整模型行为，例如使其适应某种任务格式。两种方法可以组合使用。将企业制度放入知识库，并不意味着模型已经永久掌握制度内容；下一次请求仍需要获取相应资料。

## 应用示例
以售后政策助手为例，用户询问某型号商品的维修条件时，系统可以先根据型号和购买日期定位适用政策，再把有效条款交给模型生成说明。若只找到已经废止的政策，系统应指出缺少当前依据，而不应自行推断保修期限。这个说明性场景还需要区分不同地区和销售渠道的政策版本。

## 评测与局限
RAG的质量取决于知识覆盖、索引质量、检索结果和模型使用证据的能力。正确的段落可能没有被召回，错误或过期内容也可能进入上下文。测试时应分别记录检索是否命中、回答是否符合资料以及引用是否正确，不能仅依据回答读起来是否流畅判断质量。涉及内部知识时，还要在检索阶段执行访问控制，避免将无权访问的信息送入模型。检索增强生成不是消除幻觉的保证，也不是所有任务都需要采用的架构。

**相关词条：** AI知识库、文档切分、向量嵌入、混合检索、智能体检索增强生成。

## 参考资料

1. Microsoft Learn：检索增强生成（中文）
2. Microsoft Learn：RAG信息检索阶段（中文）
