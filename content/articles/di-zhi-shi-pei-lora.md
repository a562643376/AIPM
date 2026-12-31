---
id: article-di-zhi-shi-pei-lora
type: article
slug: di-zhi-shi-pei-lora
title: "低秩适配（LoRA）"
seo_title: "低秩适配（LoRA）"
description: "低秩适配（Low-Rank Adaptation，简称LoRA）是一种参数高效微调方法。"
keywords:
- "AI产品经理"
category: technology
subcategory: engineering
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
source_file: "03_AI产品经理百科/AI产品经理百科_第一批30篇中文发布稿/独立文章/029_低秩适配（LoRA）.md"
source_ids:
- source-yane-archive-di-zhi-shi-pei-lora
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 低秩适配（LoRA）

低秩适配（Low-Rank Adaptation，简称LoRA）是一种参数高效微调方法。其基本思想是在已有模型的部分权重计算中引入可训练的低秩参数表示，通常冻结原始权重，只学习较少的新增参数，以降低部分微调资源及适配参数存储需求。

## 低秩更新的基本思路
神经网络中的部分计算可以使用权重矩阵表示。全参数微调可以直接调整矩阵中的大量参数；低秩适配则使用两个较小矩阵的乘积表示权重更新，并将该更新作用于原有计算。通过选择较小的秩，可以减少需要训练的参数数量。具体作用位置、秩和缩放参数由模型与训练方案决定。

## 说明性参数计算
假设某个权重矩阵的尺寸为一千乘一千，直接更新该矩阵涉及一百万个参数。如果采用秩为十的低秩更新，可以使用一千乘十及十乘一千的两个矩阵，共涉及两万个参数。此例仅用于解释参数规模，不代表整个模型的实际训练开销。训练仍可能需要加载基础模型及保存相关中间状态。

## 训练及部署方式
训练时通常需要准备目标任务的数据，选择需要加入适配参数的模块，并设置相应训练条件。训练完成后，可单独保存适配权重，并在兼容的基础模型上加载。部分部署方式也允许将适配更新合并到原权重中。不同模型版本、工具框架及数值格式之间的兼容情况需要实际确认。

## 应用场景
低秩适配可用于特定任务、领域语言或输出风格的模型适配。例如，团队可以研究是否通过较少新增参数改善某类专业文本整理任务。训练完成后应检查任务质量、异常输入和其他必要能力，不能仅根据可训练参数减少就断定效果等同于全参数微调。

## 与量化及全参数微调的区别
低秩适配关注减少训练中的可更新参数，量化关注数值表示精度，全参数微调则允许更广范围的参数更新。三者可以在不同条件下组合。对于需要复杂能力变化的任务，低秩适配的表达能力也可能受到所选参数规模及模块的限制，应依据测试结果决定适配方案。

**相关词条：** 模型微调、监督微调、模型量化、模型后训练。

## 参考资料

1. Hugging Face PEFT文档：LoRA（中文）
2. Hugging Face PEFT文档：参数高效微调方法（中文）
