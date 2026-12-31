---
id: article-zhong-pai-xu-rerank
type: article
slug: zhong-pai-xu-rerank
title: "重排序（Rerank）"
seo_title: "重排序（Rerank）"
description: "重排序（Rerank）是对初步检索获得的候选结果再次计算相关性并调整顺序的处理过程。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/038_重排序（Rerank）.md"
source_ids:
- source-yane-archive-zhong-pai-xu-rerank
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 重排序（Rerank）

重排序（Rerank）是对初步检索获得的候选结果再次计算相关性并调整顺序的处理过程。在检索增强生成系统中，重排序通常位于候选召回和上下文构建之间，用于将更可能回答用户问题的文档或片段放在前面。

## 基本机制
第一阶段检索往往需要在大量资料中快速找到候选，因此使用计算成本相对较低的索引方法。第二阶段只处理规模较小的候选集合，可以使用更细致的相关性模型或业务规则进行判断。例如交叉编码器能够联合处理查询和候选文本并输出相关分数。具体系统还可能结合资料发布时间、文档等级、字段匹配等条件调整顺序。重排序并不要求必须使用生成式大语言模型。

## 与召回的关系
召回阶段负责从整个信息集合中获取可能相关的资料，重排序阶段负责改善已有候选的排序。如果正确资料没有进入候选集合，重排序通常无法将它凭空补回。因此，在分析问答错误时，需要先确认目标文档是否被召回，再判断排序位置及最终上下文是否包含它。扩大召回数量可能提升候选覆盖，但也会增加后续评分成本。

## 应用示例
用户查询“试用期员工是否可以申请年度体检”。初步检索返回员工福利总则、体检通知、试用期管理制度和旧版活动公告。重排序可以依据问题中的适用对象与体检主题，将同时涉及这两个条件的现行资料排到前面。若所有候选都没有明确说明试用期适用情况，系统仍应承认资料不足，而非将排名第一的结果当成确定答案。

## 评测及限制
评价重排序时，可对比调整前后相关文档在前几位的出现情况、排序评价指标及生成回答的证据覆盖程度。同时记录增加的耗时和费用。某些任务需要综合多个章节，不宜只保留得分最高的一段。对于含精确编号、否定表达和多重条件的查询，还需要专项测试。相关性分数不是事实可信度，也不能替代权限检查与版本验证；只有结合知识质量和完整任务评测，才能判断重排序是否产生实际改善。

**相关词条：** 混合检索、语义检索、向量嵌入、检索增强生成、人工智能评测。

## 参考资料

1. Microsoft Learn：RAG信息检索阶段（中文）
2. Microsoft Learn：实现高级RAG管道（中文）
