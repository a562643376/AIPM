---
id: article-shen-me-shi-context-engineering
type: article
slug: shen-me-shi-context-engineering
title: "什么是Context Engineering"
seo_title: "什么是Context Engineering"
description: "上下文工程管理模型实际接收到的消息、知识片段、工具定义和返回、历史摘要与任务状态。"
keywords:
- "AI产品经理"
- "提示词"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/038.md"
source_ids:
- source-yane-archive-shen-me-shi-context-engineering
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

理解如何动态组织任务所需的信息。

## 从产品问题出发

客服连续查询多个订单，历史对话可能把前一个订单的状态带入新任务。

## 核心原理与产品判断

上下文工程管理模型实际接收到的消息、知识片段、工具定义和返回、历史摘要与任务状态。它比撰写一段提示词更广泛。系统应按任务和权限选择信息，明确时间、来源和标识，避免跨客户污染。

## 动手练习

画出订单切换后哪些信息保留、哪些清除、哪些重新检索。

**参考答案：** 保留公共行为规则；清除旧订单私有状态；重新取得当前授权订单与适用政策。

## 验收与复盘

测试跨订单、超长会话和工具异常三类情境，确保不串用事实。

## 上下文工程的取舍是动态的

Prompt主要关注任务如何表达，上下文工程还关心每一步给模型哪些信息、何时获取以及何时释放。在分析订单投诉的多步任务中，初始上下文包含问题、任务目标和允许工具；查询后再加入经过权限检查的订单状态；检索政策后只附与订单类型及生效日期匹配的证据。

| 状态 | 保留 | 不应直接注入 |
|---|---|---|
| 初始化 | 当前任务、工具白名单 | 全库资料 |
| 工具返回 | 结构化结果及来源 | 未授权内容、原始密钥 |
| 长任务 | 决策记录、待办和检查点 | 重复日志全文 |
| 生成结束 | 证据及验证结论 | 不必要的内部信息 |

权限边界必须由系统执行，不能依靠模型阅读指令后自行隐藏。对摘要和记忆记录保留来源，避免压缩导致用户目标或约束丢失。

## 实践任务与交付证据

绘制三个调用阶段的消息清单；给每个字段标明来源、保留时间和权限。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 工具查询返回了全文日志和用户联系方式。模型只需要订单状态，如何设计上下文？

**参考答案：** 由后端根据任务、身份和权限选择必要字段，默认不注入其他数据。记录数据来源及查询时间。若任务改变，重新核验是否有权获取新字段。不能让模型自行隐藏已经泄露的输入。

**本节产出：** 每个字段写明必要性、权限、是否传入模型。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
