---
id: article-shang-xia-wen-chuang-kou-shi-shen-me
type: article
slug: shang-xia-wen-chuang-kou-shi-shen-me
title: "上下文窗口是什么"
seo_title: "上下文窗口是什么"
description: "上下文窗口是模型一次处理的信息容量约束，通常涉及输入与输出预算，具体限制因模型而异。"
keywords:
- "AI产品经理"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/020.md"
source_ids:
- source-yane-archive-shang-xia-wen-chuang-kou-shi-shen-me
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

理解模型可处理的信息容量及预算。

## 从产品问题出发

一个客服会话包含20轮对话、订单信息、工具返回和多份政策。

## 核心原理与产品判断

上下文窗口是模型一次处理的信息容量约束，通常涉及输入与输出预算，具体限制因模型而异。窗口大并不代表每段内容都被可靠利用。优先保留当前任务、已验证事实、有效政策和必要历史，冗余内容摘要或移出。

## 动手练习

假设总预算8000 Token，输出预留1500，系统与工具1000，当前任务500，计算余下知识与历史预算。

**参考答案：** 余下5000 Token；还应为实际计量误差和服务限制留出空间。

## 验收与复盘

能制定可调整的上下文预算，并测试长对话下的规则遵循与关键信息保留。

## 上下文窗口怎样分配

可把上下文预算看作一个有上限的工作台：系统指令、工具描述、历史消息、检索文档和当前问题都会占用空间，生成预算也受模型接口限制。实际限制因模型和产品而异。长窗口意味着可以传入更多信息，并不意味着能无误处理所有信息。

教学设定总预算16000 Token，先保留2000输出空间和1000余量；输入剩13000。分配指令2000、工具1500、问题500、历史3000、证据6000。若证据增长至9000，应先找出过期重复片段、必要的例外条款，再缩减低价值历史，而不是机械从末尾截断。

跨轮任务可以保留经过校验的结构化状态，例如订单编号、已选择政策版本和待确认事项。摘要不能替代原始证据，遇到关键事实应能重新查询来源。

## 实践任务与交付证据

设计一个新的16000 Token分配表，指出哪个字段不能压缩、什么条件触发重新检索。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 一个长任务中系统摘要遗漏用户明确的禁止动作，如何改进？

**参考答案：** 将重要约束、授权状态、任务目标作为独立结构化字段保留，而不是仅在模型摘要中保存。用真实状态回查工具结果；重新检索时不允许扩大授权。

**本节产出：** 上下文字段清单：来源、更新条件、最大预算、不可删除字段。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
