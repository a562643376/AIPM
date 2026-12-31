---
id: article-zhi-neng-ti-jian-suo-zeng-qiang-sheng-cheng-agentic-rag
type: article
slug: zhi-neng-ti-jian-suo-zeng-qiang-sheng-cheng-agentic-rag
title: "智能体检索增强生成（Agentic RAG）"
seo_title: "智能体检索增强生成（Agentic RAG）"
description: "智能体检索增强生成（Agentic RAG）是将智能体式任务决策引入检索增强生成过程的一类技术实践。"
keywords:
- "AI产品经理"
- "RAG"
- "Agent"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/040_智能体检索增强生成（Agentic RAG）.md"
source_ids:
- source-yane-archive-zhi-neng-ti-jian-suo-zeng-qiang-sheng-cheng-agentic-rag
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 智能体检索增强生成（Agentic RAG）

智能体检索增强生成（Agentic RAG）是将智能体式任务决策引入检索增强生成过程的一类技术实践。系统可以根据问题及当前取得的信息，动态选择查询方式、知识来源或后续检索步骤，以处理单次检索难以解决的复杂任务。该称谓尚不存在唯一的行业实现标准。

## 基本机制
普通检索增强生成应用可能按照预先设定的流程完成一次检索，再利用结果生成回答。智能体式方案可以让模型参与部分流程决策，例如先拆分问题，再分别获取资料，根据证据缺口发起补充检索。部分实现还会在返回结果之前检查信息是否充分。动态选择不一定覆盖整个系统，核心业务规则和权限检查仍可以由固定程序控制。

## 常见设计方式
对于涉及多份资料的任务，系统可先生成多个查询，再合并候选；对于拥有多种数据接口的环境，可根据问题类型选择合适工具；对于初次检索结果不足的情况，可在限制次数内重新组织查询。这些方式可以分别实现，也可以结合。是否采用多个智能体、是否使用图谱以及是否安排独立评估节点，取决于实际需求。

## 应用示例
假设企业采购助手需要比较某类产品的技术条件、交货要求及售后条款。系统可以分别查询产品规格、采购制度和有效服务说明，检查条件是否来自相同版本，并在资料不足时列出待确认事项。若缺少经过授权的报价信息，智能体应停止相应判断并请求补充，而不应自行生成价格。该例不代表已部署项目。

## 质量与运行约束
与固定检索流程相比，动态检索可能改善复杂问题的资料覆盖，但也会增加执行时间、模型调用次数和错误传播风险。评测除了检查答案，还应记录查询路径、工具调用、检索次数及停止原因。系统需要限定可访问知识范围、最大执行预算和失败处理方式。简单常见问题使用一次检索可能已经足够，不能将更多智能体步骤直接等同于更好的结果。最终回答应明确依据和未解决问题，避免将检索到的所有内容无差别地视为事实。

**相关词条：** 检索增强生成、人工智能智能体、智能体任务规划、工作流、重排序。

## 参考资料

1. Microsoft Learn：开发智能体式RAG解决方案（中文）
2. Microsoft Learn：RAG信息检索阶段（中文）
