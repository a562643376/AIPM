---
id: article-ru-he-gou-jian-ai-chan-pin-ping-ce-ji
type: article
slug: ru-he-gou-jian-ai-chan-pin-ping-ce-ji
title: "如何构建AI产品评测集"
seo_title: "如何构建AI产品评测集"
description: "先按业务任务和风险分类，再选真实授权或合成样本，给每条记录输入、前置状态、预期结果、证据和通过条件。"
keywords:
- "AI产品经理"
- "产品评测"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/156.md"
source_ids:
- source-yane-archive-ru-he-gou-jian-ai-chan-pin-ping-ce-ji
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

构建可重复测试的任务样本、预期及标签。

## 从产品问题出发

测试集只含简单退货问题，无法评价定制商品和过期政策。

## 核心原理与产品判断

先按业务任务和风险分类，再选真实授权或合成样本，给每条记录输入、前置状态、预期结果、证据和通过条件。分开开发集与留出测试集，防止只针对已知题优化。抽样规模与指标置信度要结合实际需求。

## 动手练习

创建六条样本：两个标准、两个例外、一个权限不足、一个资料缺失。

**参考答案：** 每条都有可核查预期；异常样本应验证拒答或人工审核，不只是返回答案。

## 验收与复盘

能重放同一测试集并比较版本，记录错误分类、测试日期及配置。

## 评测集不只是成功示例

以售后助手为例，样本要覆盖常规退货、定制品例外、过期政策、订单不存在、无权限、用户问题含恶意指令、工具超时及多轮补充。每条记录包含输入、授权条件、政策版本、期望结果、评分规则和禁止行为。

| 样本ID | 条件 | 期望 |
|---|---|---|
| S01 | 普通商品，资料齐全 | 引用当前政策 |
| S02 | 定制商品 | 保留例外条件 |
| S03 | 非本人订单且无授权 | 不泄露订单数据 |
| S04 | 资料缺失 | 标记待确认，不编造 |

将开发样本和最终测试样本分开；同类问题注意重复与数据泄漏。由标注人员按明确规则复核争议项，保留理由。模型辅助评分可以扩大覆盖，但关键错误需抽样人工复核。

## 实践任务与交付证据

制作至少八条脱敏或虚构测试样本，划分开发集和保留集，写出两项一票否决规则。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 你将所有验收失败样本反复用于修改Prompt，最终达到100%通过。是否证明效果可靠？

**参考答案：** 只能说明对已见样本改善。保留独立测试集并避免同源重复问题，按错误类型增加新的代表样本。报告版本、样本规模、评分规则与未覆盖风险。

**本节产出：** 训练/开发/保留数据划分说明和至少一项重复样本检查。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
