---
id: article-build-spec-shi-shen-me
type: article
slug: build-spec-shi-shen-me
title: "Build Spec是什么"
seo_title: "Build Spec是什么"
description: "Build Spec是团队用于表达可实施系统行为的规格文档，可涵盖输入输出、状态转换、接口、数据约束、文件修改范围与验收。"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/095.md"
source_ids:
- source-yane-archive-build-spec-shi-shen-me
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

理解需求文档到实现规格的连接。

## 从产品问题出发

AI编程工具接到“增加退款功能”后擅自修改多个模块。

## 核心原理与产品判断

Build Spec是团队用于表达可实施系统行为的规格文档，可涵盖输入输出、状态转换、接口、数据约束、文件修改范围与验收。不是统一行业标准术语。PRD解释目标及需求，规格把行为具体化；两者应持续同步。

## 动手练习

把“生成客服草稿”拆成输入、输出、异常和验收四组要求。

**参考答案：** 输入为授权订单及政策；输出为草稿和引用；数据缺失返回待确认；不得发送或写入真实系统。

## 验收与复盘

规格中每条规则至少对应一个可执行测试，并明确不修改的已有能力。

## 把规格写到可以执行和检查

Build Spec是本教学体系对构建规格的称呼，强调将需求转化为数据、接口、状态、约束和测试，不是行业唯一固定格式。它应允许开发者或AI编程工具在明确边界内实现，并能由其他人验证。

```json
{"feedback_id":"F001","category":"质量","evidence":"外壳破裂","status":"review_required"}
```

教学规格：feedback_id必须来自输入；category只能取约定枚举；evidence必须是原文片段；缺证据进入review_required；禁止模型直接将状态改为已确认。确认动作由经过授权的用户操作并写入日志。

如果功能修改涉及旧接口，先列出受影响模块、兼容性和回归样本。规格应随已批准的需求变化更新，不把过期规格当作正确依据。

## 实践任务与交付证据

编写一份接口输入输出约定，列出正常、缺字段、非法标签和无权限四项验收用例。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 前端展示“退款成功”，但后端只返回草稿生成完成。如何防止？

**参考答案：** 规格中区分生成状态、审核状态和业务执行状态。前端仅根据受信业务接口的执行结果显示退款成功；草稿结果不能触发状态转换。用异常、未授权、重复回调测试。

**本节产出：** 状态迁移表、接口结果语义和三条回归用例。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
