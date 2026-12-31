---
id: article-shen-me-shi-ai-harness
type: article
slug: shen-me-shi-ai-harness
title: "什么是AI Harness"
seo_title: "什么是AI Harness"
description: "Harness通常指模型运行所依赖的工具组织、状态、上下文、权限、重试、停止与评测等机制，不是单一统一协议。"
keywords:
- "AI产品经理"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/072.md"
source_ids:
- source-yane-archive-shen-me-shi-ai-harness
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

理解模型外部的运行组织与控制。

## 从产品问题出发

一个Agent在查询失败后不断重复同一工具调用，耗尽预算。

## 核心原理与产品判断

Harness通常指模型运行所依赖的工具组织、状态、上下文、权限、重试、停止与评测等机制，不是单一统一协议。它将模型能力组织为可观察、可恢复的系统。复杂长任务可按阶段保存检查点，避免重复执行。

## 动手练习

设计三项护栏：最大调用次数、错误重试限制和人工复核条件。

**参考答案：** 例如最多8次只读调用、同类错误最多重试1次，关键证据缺失进入待确认。具体数值由业务测试确定。

## 验收与复盘

故意制造超时和缺失证据，检查系统是否停止并保留可诊断的状态。

## Harness负责模型之外的运行约束

把模型当作能提出下一步建议的组件，Harness则组织输入、工具、状态与验证。在长任务里，模型可能遗忘前面完成了什么，或者重复执行已成功的动作。运行支撑层应记录任务状态、工具结果、版本与检查点，并在失败时恢复可确认的进度。

以反馈分析项目为例，先将原始反馈保存为不可变输入，再分批归类、记录每批结果与错误；合并阶段检查证据是否对应原文，最后由人工确认。模型无需掌握全部历史日志，只获取必要状态。

| 风险 | 工程护栏 |
|---|---|
| 重复执行 | 幂等键与任务状态 |
| 无限循环 | 步数、费用与时间预算 |
| 错误输出 | 格式和业务校验 |
| 任务中断 | 持久状态、检查点及恢复 |

Harness不是固定框架名称，不必为简单单轮问答建立复杂多Agent运行时。

## 实践任务与交付证据

给一个长任务画出检查点，写出恢复规则、最大调用次数及人工停止开关。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** Agent运行中断，恢复后重复发送同一条回复，如何改造Harness？

**参考答案：** 在真正发送前建立业务唯一操作键和确认状态，保存执行结果；恢复从检查点开始，先查业务状态，再决定是否继续。对无法保证幂等的副作用不要自动重试。

**本节产出：** 异常复盘：中断位置、已执行动作、恢复条件、幂等策略。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
