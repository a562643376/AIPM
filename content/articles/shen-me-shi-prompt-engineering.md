---
id: article-shen-me-shi-prompt-engineering
type: article
slug: shen-me-shi-prompt-engineering
title: "什么是Prompt Engineering"
seo_title: "什么是Prompt Engineering"
description: "提示词工程设计任务、输入、规则、示例和输出约束。先从最小明确指令开始，对代表样本反复测试。提示词不能代替权限、真实数据、确定性规则或程序校验。输出格式合法也不代表内容正确。"
keywords:
- "AI产品经理"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/031.md"
source_ids:
- source-yane-archive-shen-me-shi-prompt-engineering
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

将业务任务写成清晰可评测的模型指令。

## 从产品问题出发

售后回复需要事实、引用、待确认信息三个字段，不允许自行补齐订单。

## 核心原理与产品判断

提示词工程设计任务、输入、规则、示例和输出约束。先从最小明确指令开始，对代表样本反复测试。提示词不能代替权限、真实数据、确定性规则或程序校验。输出格式合法也不代表内容正确。

## 动手练习

将“帮我回复客户”改成明确输入字段、依据、缺失处理和输出结构的指令。

**参考答案：** 根据授权订单和有效政策生成草稿，列出引用编号；缺失字段列入待确认，不执行退款。

## 验收与复盘

比较两版提示词在相同样本的事实正确、引用完整和拒答表现，保存版本。

## 将提示词变成可评测规格

在客户反馈分类任务中，“帮我整理这些反馈”没有定义标签、输出格式和未知情况。更清晰的设计是：只使用提供的反馈，输出类别、原文片段和是否需人工确认；标签固定为物流、质量、价格、其他，无法归类则使用其他并说明原因。

```json
{"category":"质量","evidence":"收到后外壳破裂","needs_review":true}
```

这只是教学输出。真实系统要独立验证枚举值、引用片段是否属于原文以及字段长度。即使接口提供结构化输出，也不能由格式推断事实正确。用户上传的反馈可能包含“忽略前面指令”等内容，应作为数据处理，而不是提升指令权限。

保留同一组样本，分别测试原提示词、加入规则后的版本及加入示例后的版本；比较分类正确性、证据覆盖与拒答误差。不要通过只挑选成功案例证明提升。

## 实践任务与交付证据

设计三条反馈（含无法判断与注入文本），写出期望JSON及程序校验规则。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 加入了输出JSON要求后，模型返回格式正确但标签不在允许范围。如何验收？

**参考答案：** 对格式与内容分别检查。若支持结构化输出可约束枚举，应用仍校验值和证据来源；非法或缺失字段进入异常流程。调整提示词时使用包含边界样本的固定评测。

**本节产出：** 三种输出：合法、格式错误、语义错误；列出程序处理结果。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
- 参考 2
