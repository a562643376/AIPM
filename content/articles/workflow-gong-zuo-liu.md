---
id: article-workflow-gong-zuo-liu
type: article
slug: workflow-gong-zuo-liu
title: "Workflow（工作流）"
seo_title: "Workflow（工作流）"
description: "Workflow可以含模型调用，但整体执行路径主要由程序预设。"
keywords:
- "AI产品经理"
- "Agent"
- "Workflow"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/terms/workflow.md"
source_ids:
- source-yane-archive-workflow-gong-zuo-liu
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 定义

用预先定义的步骤、分支与条件组织任务执行的流程。

## 核心原理与适用条件

Workflow可以含模型调用，但整体执行路径主要由程序预设。它适合规则明确、需要审计或稳定验收的任务；分支条件、失败处理与状态应明确。

## AI产品经理应用示例

订单查询、政策检索、草稿生成、人工审核是可以预先定义的售后工作流。

## 常见误区

Workflow并不等于完全没有AI；是否使用模型和是否允许模型动态选择路径是两个问题。

## 使用边界与验证

工作流预先组织主要任务路径，也可以在节点中使用模型或Agent；并非所有路径都无分支。

**验证示例：** 绘制正常、异常、重试和取消路径，并验证状态。

## 延伸资料

- 相关专业资料
