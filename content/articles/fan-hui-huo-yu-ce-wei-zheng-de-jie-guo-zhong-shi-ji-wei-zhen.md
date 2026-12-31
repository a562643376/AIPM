---
id: article-fan-hui-huo-yu-ce-wei-zheng-de-jie-guo-zhong-shi-ji-wei-zhen
type: article
slug: fan-hui-huo-yu-ce-wei-zheng-de-jie-guo-zhong-shi-ji-wei-zhen
title: "返回或预测为正的结果中实际为正的比例。"
seo_title: "返回或预测为正的结果中实际为正的比例。"
description: "返回或预测为正的结果中实际为正的比例。：围绕AI产品经理的实践与判断展开说明。"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/terms/precision.md"
source_ids:
- source-yane-archive-fan-hui-huo-yu-ce-wei-zheng-de-jie-guo-zhong-shi-ji-wei-zhen
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 定义

返回或预测为正的结果中实际为正的比例。

## 核心原理与适用条件

在检索语境为相关返回数除全部返回数，空分母需单独处理。

## AI产品经理应用示例

取回5条政策，其中3条相关，精确率60%。

## 常见误区

不能反映遗漏了多少相关结果。

## 使用边界与验证

二分类精确率P=TP/(TP+FP)，分母为零需按评测约定报告；检索@K应明确返回集合。

**验证示例：** TP=8、FP=2，精确率80%；不代表召回或生成正确。

## 延伸资料

- 相关专业资料
