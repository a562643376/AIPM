---
id: article-ai-chan-pin-prd-ru-he-bian-xie
type: article
slug: ai-chan-pin-prd-ru-he-bian-xie
title: "AI产品PRD如何编写"
seo_title: "AI产品PRD如何编写"
description: "PRD应描述目标用户、任务、业务目标、功能范围、数据条件、关键交互、模型职责、业务规则、异常处理、指标和验收。"
keywords:
- "AI产品经理"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/094.md"
source_ids:
- source-yane-archive-ai-chan-pin-prd-ru-he-bian-xie
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

把产品目标转化为可讨论和验收的需求文档。

## 从产品问题出发

“回答准确且体验好”无法指导研发设计异常处理。

## 核心原理与产品判断

PRD应描述目标用户、任务、业务目标、功能范围、数据条件、关键交互、模型职责、业务规则、异常处理、指标和验收。AI产品需要把概率输出的允许范围、证据要求和人工控制写清楚。文档不必固定格式。

## 动手练习

为售后草稿功能写一条可验收需求，并指定一个反例。

**参考答案：** 存在有效政策时展示引用；无依据时显示待确认；不得自行承诺退款。

## 验收与复盘

同一需求由产品、研发和测试阅读后，应得出一致的正常与失败行为。

## AI产品PRD必须明确不确定性

PRD应记录用户任务、目标、功能范围、规则、异常和验收。AI功能不能只写“智能分类”，需要规定允许标签、引用要求、低置信或缺资料时的反馈方式，以及人工确认如何改变状态。

| PRD字段 | 售后助手教学示例 |
|---|---|
| 用户目标 | 减少查政策时间并保留核对能力 |
| 输入 | 授权范围内的反馈和订单号 |
| 输出 | 回复草稿、依据、待确认事项 |
| 禁止行为 | 自动发送、退款或修改订单 |
| 异常 | 无权限、政策冲突、超时 |
| 验收 | 引用可定位、越权被拒、人工可修正 |

PRD描述产品应达到的行为，Build Spec进一步约束实现，Prompt只是其中的模型任务说明。三者共同接受验收，不必规定所有团队使用完全相同的文档边界。

## 实践任务与交付证据

为一个AI功能写一页PRD，至少包含一个非目标、两个异常、三个可以复现的验收条件。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** PRD只写准确率达到95%，研发问怎么算。怎样改写？

**参考答案：** 明确任务、样本、标注口径及分母，例如指定测试集的关键事实正确率，并单独检查越权、错误引用等关键失败。规定上线前评测、人工审核及版本回归，不用单一百分比掩盖风险。

**本节产出：** 每项指标的定义、样本、阈值、负责方和失败处理。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
