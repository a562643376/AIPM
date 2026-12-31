---
id: article-hun-he-jian-suo-hybrid-search
type: article
slug: hun-he-jian-suo-hybrid-search
title: "混合检索（Hybrid Search）"
seo_title: "混合检索（Hybrid Search）"
description: "混合检索（Hybrid Search）是一种将不同检索机制组合起来获取候选信息的方法。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/037_混合检索（Hybrid Search）.md"
source_ids:
- source-yane-archive-hun-he-jian-suo-hybrid-search
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 混合检索（Hybrid Search）

混合检索（Hybrid Search）是一种将不同检索机制组合起来获取候选信息的方法。在人工智能知识问答场景中，常见做法是将关键词全文检索与向量检索结合，兼顾字面匹配和语义相关性。混合检索的具体实现不限于两种检索器，也不存在唯一的结果融合算法。

## 工作流程
系统收到查询后，可以分别执行关键词检索和向量检索，获得多个候选列表。由于不同检索器的分数含义和数值范围可能不同，不能未经处理就直接相加。系统可使用排名融合、归一化加权等策略合并结果，并去除重复文档。融合后的候选还可以交给重排序模型进一步判断与问题的关联程度。业务过滤条件也应贯穿候选获取和结果输出阶段。

## 常见融合方法
排名融合主要利用候选在各列表中的名次，而不是直接比较原始分数。例如倒数排名融合会使在多个结果列表中排名靠前的文档获得更高的综合分数。加权融合则需要考虑各检索分数的可比性及权重配置。融合规则应根据测试集确定，不能假设增加一种检索器必然提高效果。

## 应用示例
某设备知识库需要处理“E105故障怎么恢复”与“设备启动后一直提示温度过高”两类问题。前者包含明确错误代码，全文搜索有利于找到准确记录；后者可能需要通过语义检索找到不同表述的故障说明。混合检索可以将两类候选合并，但最终仍需检查设备型号、适用版本和安全要求。该示例只说明检索设计，不提供具体维修操作。

## 质量与成本
可使用相同测试问题比较单独关键词检索、单独向量检索及混合检索的表现，观察相关文档召回率、排名质量及响应延迟。增加检索通道会产生额外计算、索引维护和调试成本。若查询类型单一，简单方式可能已经满足需求；对于复杂或多样化的企业知识库，混合方案值得通过实验评估。融合后的排序仍不能证明内容真实，应保留来源、有效期和引用信息，并在必要时交由人员审核。

**相关词条：** 语义检索、向量数据库、重排序、检索增强生成、召回率。

## 参考资料

1. Microsoft Learn：混合搜索概述（中文）
2. Microsoft Learn：RAG信息检索阶段（中文）
