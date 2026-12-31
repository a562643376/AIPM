---
id: article-hun-he-zhuan-jia-mo-xing-moe
type: article
slug: hun-he-zhuan-jia-mo-xing-moe
title: "混合专家模型（MoE）"
seo_title: "混合专家模型（MoE）"
description: "混合专家模型（Mixture of Experts，简称MoE）是一类通过多个专家子网络及路由或门控机制组织计算的神经网络架构。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第一批30篇中文发布稿/独立文章/020_混合专家模型（MoE）.md"
source_ids:
- source-yane-archive-hun-he-zhuan-jia-mo-xing-moe
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 混合专家模型（MoE）

混合专家模型（Mixture of Experts，简称MoE）是一类通过多个专家子网络及路由或门控机制组织计算的神经网络架构。在现代大语言模型中，常见的稀疏MoE设计会根据输入选择部分专家参与计算，以便在扩展模型总体容量的同时控制单次计算所需资源。

## 核心组成
专家是模型内部具有可训练参数的子网络，并不必然与某个现实行业或知识领域一一对应。路由机制根据输入表示决定哪些专家参与处理，以及如何组合它们的结果。不同模型可以设置共享专家、路由专家或其他组合方式，具体结构取决于训练与部署设计。

## 稀疏激活原理
稠密网络中的相应计算通常会使用其设计所规定的全部相关参数；稀疏专家层则可以只选择部分专家进行计算。模型总体参数与每个词元实际参与计算的参数因此可能存在明显差异。总参数数量、激活参数数量、计算量及实际显存需求不是同一指标，不能相互直接替代。

## 说明性示例
假设一个简化专家层包含八个专家，每次处理输入时选择其中两个。某个词元可以被分派给不同于其他词元的专家组合。此例仅用于解释稀疏路由，并不表示完整模型只有四分之一的参数参与全部计算，因为其他公共层可能仍需执行，而且真实路由策略可以更复杂。

## 工程挑战
如果大量输入集中到同一专家，可能造成资源使用不均。分布式运行还涉及专家之间的数据传输、计算调度以及设备容量。即使架构减少了部分理论计算量，实际速度也可能受通信、内存带宽及服务并发情况限制。系统优化需要结合硬件和任务负载进行测量。

## 产品选型意义
对于使用MoE模型的产品，应结合任务表现、响应速度、部署方式和成本进行评价。不能仅凭总参数较大就断定效果更好，也不能仅凭激活参数较少就认定运行费用更低。用户任务的质量和稳定性仍需要使用同一测试条件进行比较。

**相关词条：** 大语言模型、Transformer架构、模型推理、模型量化。

## 参考资料

1. 赵鑫等：混合专家模型（中文摘要）
2. AWS：混合专家模型是什么？原理、路由与稀疏激活（中文）
