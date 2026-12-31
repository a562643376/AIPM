---
id: article-xiang-liang-qian-ru-embedding
type: article
slug: xiang-liang-qian-ru-embedding
title: "向量嵌入（Embedding）"
seo_title: "向量嵌入（Embedding）"
description: "向量嵌入（Embedding），也称嵌入表示，是将文本、图像、商品或其他对象映射到数值向量空间的一种表示方法。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/032_向量嵌入（Embedding）.md"
source_ids:
- source-yane-archive-xiang-liang-qian-ru-embedding
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 向量嵌入（Embedding）

向量嵌入（Embedding），也称嵌入表示，是将文本、图像、商品或其他对象映射到数值向量空间的一种表示方法。向量由多个数值构成，其分布可以反映模型学习到的对象特征。在人工智能检索系统中，向量嵌入常用于比较查询与候选内容的相关程度。

## 基本原理
嵌入模型接收输入并输出向量。例如，一段商品说明经过文本嵌入模型处理后，可以得到固定维度的数值序列。系统再对查询生成兼容的向量，并通过余弦相似度、点积或欧氏距离等方法比较二者。使用哪一种度量与模型训练方式及索引配置有关。不同模型生成的向量通常不能直接混合比较，即使它们的维度相同，也不代表其空间含义一致。

## 与词元嵌入的关系
语言模型内部可以将词元转换为向量，作为后续网络处理的输入。用于搜索的文本嵌入则通常对一个句子或文档片段形成适合相似度比较的表示。二者都涉及向量化，但训练目标和用途并不完全相同。模型内部的某一层输出不一定适合作为检索向量。

## 应用示例
假设用户搜索“怎么找回忘记的登录密码”，帮助文档使用的是“账户凭证重置”。关键词搜索可能因为用词不同而漏掉相关内容，语义向量检索可以帮助找到含义接近的文档。然而，如果用户指定某个准确的错误编号，关键词匹配反而可能更可靠。因此，向量嵌入经常与其他检索方式组合使用。

## 选型与质量评价
选择嵌入模型时，需要考察中文及领域术语支持、输入长度限制、向量维度、处理速度和部署成本。模型升级时，如果新旧向量不兼容，通常需要重新生成索引中的向量。评测可以准备包含同义表达、专业编号和容易混淆的概念的查询集合，观察目标文档是否出现在前若干个候选结果中。相似度较高仅表示特定模型和度量下的接近程度，不能证明信息正确、权威或适用于当前业务条件。

**相关词条：** 向量数据库、语义检索、词元、检索增强生成、重排序。

## 参考资料

1. IBM：什么是向量数据库（中文）
2. Microsoft Learn：RAG信息检索阶段（中文）
