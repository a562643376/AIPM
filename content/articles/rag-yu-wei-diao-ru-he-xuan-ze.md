---
id: article-rag-yu-wei-diao-ru-he-xuan-ze
type: article
slug: rag-yu-wei-diao-ru-he-xuan-ze
title: "RAG与微调如何选择"
seo_title: "RAG与微调如何选择"
description: "RAG适于获取可更新、可引用的外部知识；微调通常用于改变模型在特定分布上的行为表现，需要合适数据与评测，不应当作实时事实数据库。"
keywords:
- "AI产品经理"
- "RAG"
- "提示词"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/056.md"
source_ids:
- source-yane-archive-rag-yu-wei-diao-ru-he-xuan-ze
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

依据知识更新、行为一致性和评测目标进行选型。

## 从产品问题出发

政策每周变化，而回复语气长期不统一。

## 核心原理与产品判断

RAG适于获取可更新、可引用的外部知识；微调通常用于改变模型在特定分布上的行为表现，需要合适数据与评测，不应当作实时事实数据库。提示词、规则及检索常是低成本起点；两者可组合。

## 动手练习

对政策更新、固定输出风格、资格计算三个需求选择方案。

**参考答案：** 政策检索；风格先试提示词再评估微调；资格计算使用确定性规则。

## 验收与复盘

固定测试集比较证据正确率、格式合规、成本与更新维护负担，避免先定技术后找需求。

## 先明确变化的是知识还是行为

RAG通常解决当前输入缺少可检索知识的问题；微调通过训练样本改变模型行为，可用于特定输出习惯或任务表现。两者可以组合，且都不应替代权限检查与规则系统。具体可用微调服务及支持模型以提供方当前说明为准。

| 场景 | 首先测试 | 判断理由 |
|---|---|---|
| 政策每周更新 | RAG | 文档可独立管理和追溯 |
| 固定分类标签经常混淆 | Prompt及结构化输出 | 先验证低成本方案 |
| 大量一致标注仍难以稳定分类 | 研究微调或其他模型 | 有训练和独立测试数据 |
| 退款金额计算 | 业务规则 | 不依赖概率生成 |

建立共同评测集，比较基线、Prompt优化、RAG、必要时的微调方案。除质量外还要比较延迟、训练及维护成本、数据授权。若基础检索或标注存在错误，训练可能放大问题。

## 实践任务与交付证据

把四种任务按知识变化频率和行为一致性要求放入矩阵，并写出选择与退出条件。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 用户希望术语分类输出更稳定，同时内部制度每天变化。需要二选一吗？

**参考答案：** 不必。内部制度使用检索与版本治理；分类先测试Prompt、枚举及规则校验，若有大量可靠数据且服务支持，再研究微调。两条链路可共享评测但需分别度量。

**本节产出：** 选型矩阵：知识来源、更新频率、输出一致性、数据权限、成本。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
- 参考 2
