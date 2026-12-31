---
id: article-react-kuang-jia
type: article
slug: react-kuang-jia
title: "ReAct框架"
seo_title: "ReAct框架"
description: "ReAct框架是大语言模型智能体研究中的一种将推理（Reasoning）与行动（Acting）相结合的方法。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/058_ReAct框架.md"
source_ids:
- source-yane-archive-react-kuang-jia
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# ReAct框架

ReAct框架是大语言模型智能体研究中的一种将推理（Reasoning）与行动（Acting）相结合的方法。其核心思想是让模型根据当前任务和观察到的信息组织行动，利用外部环境反馈继续处理问题。它可以用于需要多次信息查询或工具交互的任务，但并不是所有智能体的必备架构。

## 基本处理模式
在典型的处理过程中，系统根据任务及已有信息选择行动，例如检索某项资料或调用计算工具。工具返回的结果作为新的观察信息，系统据此决定任务是否已完成，或者是否需要后续操作。实际工程实现可以通过工具调用接口和状态记录完成这一循环，并不要求向用户展示模型隐藏的内部推理过程。

## 与固定流程的区别
固定流程通常按照预定步骤执行；ReAct式设计允许模型根据观察结果在一定范围内决定下一项行动。对于信息来源不确定的任务，这种方式具有灵活性。对于规则清晰的任务，固定流程可能更容易验证，成本也可能更低。应用还可以将ReAct式循环限定在特定节点内，其他业务环节仍由程序控制。

## 应用示例
假设智能助手需要回答某项企业制度是否适用于特定员工类型。系统先查询制度正文，发现存在适用范围说明，再读取相关附件，并根据实际资料组织回答。如果未找到有效依据，可以说明无法确认。此例体现了行动及观察结果之间的联系，而不是要求系统编造一段看似合理的思考过程。

## 局限与工程约束
ReAct式循环可能产生重复调用、查询方向错误、工具选择不当及执行次数过多等问题。工程系统应规定允许调用的工具、参数校验、最大运行预算和结束条件。评价时不仅要检查最终结果，还可依据工具记录核对行动是否必要、观察结果是否被正确使用。对于高风险操作，应通过授权和人工审核等机制控制执行。该方法并不能保证模型推理正确，其实际价值仍需通过与简单方案的对照评测确定。

**相关词条：** 思维链、智能体任务规划、人工智能智能体、工具调用、智能体评测。

## 参考资料

1. Google Cloud：智能体AI系统设计模式（中文）
