---
id: article-zhi-jie-pian-hao-you-hua-dpo
type: article
slug: zhi-jie-pian-hao-you-hua-dpo
title: "直接偏好优化（DPO）"
seo_title: "直接偏好优化（DPO）"
description: "直接偏好优化（Direct Preference Optimization，简称DPO）是一种利用偏好比较数据优化语言模型行为的训练方法。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第一批30篇中文发布稿/独立文章/028_直接偏好优化（DPO）.md"
source_ids:
- source-yane-archive-zhi-jie-pian-hao-you-hua-dpo
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 直接偏好优化（DPO）

直接偏好优化（Direct Preference Optimization，简称DPO）是一种利用偏好比较数据优化语言模型行为的训练方法。它通过对给定输入下相对更受偏好的回答与相对较不受偏好的回答进行比较，调整模型对这些输出的概率倾向。该方法通常不需要像经典RLHF流程那样另外训练显式奖励模型并进行在线强化学习策略优化。

## 偏好数据的基本形式
一条常见的偏好样本包含任务输入、较优回答和较差回答。优劣需要根据明确的评价标准确定，例如内容是否准确、是否遵守格式、是否避免未经授权的操作。两个回答之间的差异应与训练目标有关，而不能只根据回答篇幅或表达风格简单决定。

## 优化思路
DPO通常使用待训练模型和参考模型的回答概率信息，构造偏好优化目标。参考模型有助于约束优化的相对基准。训练促使模型对较优回答形成更有利的概率关系，同时考虑相对于参考模型的变化。具体实现涉及序列概率、损失函数及控制参数，变体可能采用不同设置。

## 示例：业务问答
假设同一用户问题需要核对库存数据。回答甲在未获得数据时直接给出库存数量，回答乙明确表示无法确认并提示查询库存接口。若评价目标是避免无依据结论，乙可以成为较优样本。训练时应组合多种业务情境，并在独立测试集合中检验模型是否过度拒答或忽略已有信息。此例为说明性样本。

## 与其他训练方法的区别
监督微调主要利用目标示范来优化模型；DPO使用相对偏好关系提供学习信号。经典RLHF通常包含奖励模型及强化学习阶段，而DPO使用直接偏好训练目标简化相应过程。选择方法需要考虑数据形式、训练条件和目标能力，不宜将某种方法视为所有场景的最佳方案。

## 局限与应用条件
偏好标签可能受评价者主观判断、数据分布和任务标准影响。如果较优回答本身存在事实错误，模型仍可能学习到不良倾向。DPO也不能解决所有知识更新、权限或系统执行问题。实际应用应配合独立测试、业务规则及必要的人工审核，并关注训练后原有能力是否出现退化。

**相关词条：** 模型后训练、监督微调、基于人类反馈的强化学习、人工智能评测。

## 参考资料

1. 大模型与机器学习教程：大模型后训练
2. 阿里云：模型调优操作（SFT、CPT、DPO）
