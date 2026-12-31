---
id: article-workflow-shi-shen-me
type: article
slug: workflow-shi-shen-me
title: "Workflow是什么"
seo_title: "Workflow是什么"
description: "Workflow使用明确的步骤、分支、状态和输入输出约束组织任务。"
keywords:
- "AI产品经理"
- "Agent"
- "Workflow"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/061.md"
source_ids:
- source-yane-archive-workflow-shi-shen-me
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

理解预设流程如何组织模型与业务规则。

## 从产品问题出发

客服售后流程依次查询订单、检索政策、判定资格、生成草稿。

## 核心原理与产品判断

Workflow使用明确的步骤、分支、状态和输入输出约束组织任务。每个节点可调用模型、程序或外部接口。适合路径相对稳定且可预测的业务；异常分支、重试和人工确认同样属于设计。

## 动手练习

为订单不存在、政策缺失和接口超时分别增加分支。

**参考答案：** 订单不存在提示核实，政策缺失转复核，超时限制重试后停止，均不自动承诺。

## 验收与复盘

能绘制正常与异常路径，并为每个节点指定验收条件。

## 在Workflow中把异常也画出来

工作流不等于每个步骤都用AI。以客户反馈分类为例，首先导入并校验字段，随后调用模型提取候选标签，程序检查标签和证据，最后进入人工复核。超时、缺字段、重复任务和校验失败都应具有明确定义的路径。

教学状态：待处理→分类中→待审核→已确认；模型超时进入可重试状态，达到上限后转人工；用户取消时禁止继续执行后续步骤。若同一反馈重复提交，通过唯一任务键避免生成多份记录。

工作流适合复用标准业务逻辑、可追踪执行顺序与分工。若下一步依赖开放式研究结果，可以在工作流某个受控节点中使用Agent，而不是重写整个流程。

## 实践任务与交付证据

为反馈处理设计正常、超时、数据缺失和取消四条路径，说明各状态允许的操作。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 同一反馈被提交两次，模型给了不同分类，应该以哪个为准？

**参考答案：** 系统使用任务唯一标识避免重复处理。若是合法的重新评测，保存为新版本而不覆盖已确认结果；最终分类由明确的业务规则和确认人决定。

**本节产出：** 任务键、版本号、状态迁移及重复提交测试。

## 延伸阅读

- 资料 1

### 专业参考补充

- 参考 1
