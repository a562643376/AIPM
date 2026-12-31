---
id: article-shao-yang-ben-xue-xi-few-shot-learning
type: article
slug: shao-yang-ben-xue-xi-few-shot-learning
title: "少样本学习（Few-Shot Learning）"
seo_title: "少样本学习（Few-Shot Learning）"
description: "少样本学习（Few-Shot Learning）是指利用较少的任务示例，使机器学习系统适应或完成某项任务的一类方法。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/045_少样本学习（Few-Shot Learning）.md"
source_ids:
- source-yane-archive-shao-yang-ben-xue-xi-few-shot-learning
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 少样本学习（Few-Shot Learning）

少样本学习（Few-Shot Learning）是指利用较少的任务示例，使机器学习系统适应或完成某项任务的一类方法。在大语言模型应用中，人们常使用少样本提示（Few-Shot Prompting），即在输入上下文中提供少量示例，帮助模型理解预期的任务形式。广义的少样本学习还可以涉及训练方法，因此需要结合具体语境理解。

## 少样本提示的基本机制
少样本提示通常在任务指令之外提供若干输入与期望输出的配对。例如先给出两条客户反馈及对应分类，再要求模型处理一条新反馈。这些示例可以展示标签含义、格式及特殊情况的处理方式。在通常的上下文学习用法中，模型参数不需要因本次请求而发生更新。

## 示例的选择与组织
示例应具有代表性，并与正式任务采用一致的判断规则。如果所有示例都属于同一类，模型可能难以理解其他标签的边界。对于存在歧义的业务场景，可以选择容易混淆的案例说明区别；对于结构化输出，则应让示例满足字段和数据类型要求。示例数量不是越多越好，应考虑上下文容量及输入费用。

## 应用示例
假设售后咨询分类系统设置“物流问题”“商品问题”和“其他问题”三个标签。提示词可以提供一条物流延迟示例和一条商品缺陷示例，并补充多问题同时出现时的选择规则。测试时需要使用没有出现在提示词中的反馈，避免直接复用示例导致效果被高估。该例不代表任何实际系统表现。

## 与零样本及微调的区别
零样本提示不在当前输入中提供任务示例，主要依靠指令与模型已有能力。少样本提示通过增加示例帮助模型理解任务，但不意味着模型完成了新的训练。模型微调则通常涉及参数更新，需要训练数据和评估流程。少样本提示可能对格式适应和边界理解有帮助，也可能因为示例偏差或排列方式产生不良影响。使用时应在独立测试集上比较零样本与少样本方案，同时关注费用和稳定性。

**相关词条：** 零样本学习、提示词工程、上下文学习、模型微调、人工智能评测。

## 参考资料

1. Google机器学习术语表：生成式AI（中文）
2. 阿里云：提示词工程指南
