---
id: article-shen-me-shi-rag
type: article
slug: shen-me-shi-rag
title: "什么是RAG"
seo_title: "什么是RAG"
description: "RAG在生成前从外部知识获取相关片段，并将其放入上下文以支持回答。"
keywords:
- "AI产品经理"
- "RAG"
category: technology
subcategory: models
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/043.md"
source_ids:
- source-yane-archive-shen-me-shi-rag
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

解释检索增强生成的价值和限制。

## 从产品问题出发

售后政策每个月更新，模型训练参数无法保证包含最新条款。

## 核心原理与产品判断

RAG在生成前从外部知识获取相关片段，并将其放入上下文以支持回答。检索可使用关键词、向量或混合方法。知识源、版本、权限与检索质量决定证据是否可用；模型仍可能误读，引用仍需核实。

## 动手练习

列出企业知识、订单实时状态、退货资格三种信息各由什么机制处理。

**参考答案：** 知识由RAG检索，订单由API查询，资格由规则判断。

## 验收与复盘

能说出RAG解决知识可用性，而不保证事实正确或替代业务接口。

## 什么时候需要检索增强生成

当答案依赖企业政策、内部文档或频繁变化的业务知识时，单纯生成模型可能无法获得所需资料。RAG将外部检索结果作为当前任务的依据，使系统能够定位来源并更新文档，而不是每次修改知识都训练模型。

| 业务问题 | 更直接的方式 | 选择理由 |
|---|---|---|
| 查询订单金额 | 业务API | 结构化实时事实 |
| 解释售后条款 | RAG | 非结构化政策证据 |
| 计算退款金额 | 确定性程序 | 规则和精度要求 |
| 撰写回复草稿 | 模型生成 | 语言组织 |

常见误判是把企业全部数据放进向量库。库存、余额和授权通常应该由源系统管理；RAG适合检索相关知识，而不替代事务处理。检索到相关段落也不保证答案正确，需要独立验证引用与结论。

## 实践任务与交付证据

给三个熟悉的任务选择API、规则、RAG或组合方式，解释为什么不用其他方案。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 知识库检索到了当前政策，但订单状态来自三小时前缓存，如何处理？

**参考答案：** 政策有效性与订单实时性是不同问题。订单事实由授权接口查询，必要时刷新；知识库证据应保留版本。冲突或查询失败时标记待确认，不能由模型补造。

**本节产出：** 业务数据源和知识源两张清单，标明更新频率。

## 延伸阅读

- 资料 1

### 专业参考补充

- 参考 1
