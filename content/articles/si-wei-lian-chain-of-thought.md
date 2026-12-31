---
id: article-si-wei-lian-chain-of-thought
type: article
slug: si-wei-lian-chain-of-thought
title: "思维链（Chain-of-Thought）"
seo_title: "思维链（Chain-of-Thought）"
description: "思维链（Chain-of-Thought，简称CoT）是人工智能研究中用于描述模型在得出答案之前形成或利用中间推理步骤的一类方法与概念。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/047_思维链（Chain-of-Thought）.md"
source_ids:
- source-yane-archive-si-wei-lian-chain-of-thought
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 思维链（Chain-of-Thought）

思维链（Chain-of-Thought，简称CoT）是人工智能研究中用于描述模型在得出答案之前形成或利用中间推理步骤的一类方法与概念。早期相关研究关注通过提供包含中间推理过程的示例，改善大语言模型在部分复杂推理任务中的表现。实际应用中，应区分可供检查的解题说明与模型不可见的内部推理过程。

## 主要思想
对于需要多个条件或计算步骤的问题，直接要求最终答案可能不容易发现错误来源。将任务分解成明确的中间结果，可以为后续判断提供可检查的信息。例如先识别已知数据，再执行计算，最后检查结果是否符合条件。具体模型是否采用何种内部推理机制，不能仅凭生成的文字说明确定。

## 与任务拆解的关系
思维链与任务拆解都关注多步骤问题，但二者不完全相同。任务拆解可以由应用程序明确规定处理阶段，并使用独立工具完成计算或查询；思维链则更多涉及模型推理过程或相关提示策略。对于确定性的计算任务，使用计算器或程序通常能够提供更直接的验证依据，不必依赖模型生成的推理叙述。

## 应用示例
假设人工智能助手需要根据商品单价、数量及优惠规则计算订单金额。产品可以将任务组织为提取输入数据、确认优惠适用条件、调用计算工具、展示结果与公式。用户能够检查关键数据和计算依据。如果优惠规则不明确，应先补充条件，而不是让模型自行编造中间结论。此例为说明性任务设计。

## 使用限制
生成的解释可能存在逻辑错误，也可能与模型实际形成答案的内部过程不一致。输出更长的推理说明不一定提高正确率，还会增加延迟及成本。评测应关注最终答案、可核验的中间结果以及工具调用是否正确。产品不应依赖获取模型隐藏的内部推理来满足审计要求，而可以记录任务输入、外部证据、操作结果及必要的简明解释。对于具备专门推理能力的模型，提示策略应结合其接口及使用建议进行调整。

**相关词条：** 任务规划、提示词工程、ReAct框架、模型推理、人工智能评测。

## 参考资料

1. Google机器学习术语表：生成式AI（中文）
2. Google Cloud：智能体AI系统设计模式（中文）
