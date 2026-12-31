---
id: article-quan-bu-shi-ji-wei-zheng-de-mu-biao-zhong-bei-fan-hui-huo-sh
type: article
slug: quan-bu-shi-ji-wei-zheng-de-mu-biao-zhong-bei-fan-hui-huo-sh
title: "全部实际为正的目标中被返回或识别的比例。"
seo_title: "全部实际为正的目标中被返回或识别的比例。"
description: "全部实际为正的目标中被返回或识别的比例。：围绕AI产品经理的实践与判断展开说明。"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/terms/recall.md"
source_ids:
- source-yane-archive-quan-bu-shi-ji-wei-zheng-de-mu-biao-zhong-bei-fan-hui-huo-sh
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 定义

全部实际为正的目标中被返回或识别的比例。

## 核心原理与适用条件

检索时为返回的相关条数除所有相关条数，依赖可靠标签。

## AI产品经理应用示例

相关政策共4条，返回3条，召回率75%。

## 常见误区

不能反映返回了多少无关内容。

## 使用边界与验证

二分类召回率R=TP/(TP+FN)；检索场景需定义全集与相关性，标注不全会改变结果。

**验证示例：** TP=8、FN=2，召回率80%；无实际正例时按约定处理未定义。

## 延伸资料

- 相关专业资料
