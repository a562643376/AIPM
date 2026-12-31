---
id: article-mo-xing-zheng-liu-distillation
type: article
slug: mo-xing-zheng-liu-distillation
title: "模型蒸馏（Distillation）"
seo_title: "模型蒸馏（Distillation）"
description: "模型蒸馏（Model Distillation），也常称为知识蒸馏，是通过教师模型提供的知识或行为信号训练学生模型的方法。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第一批30篇中文发布稿/独立文章/030_模型蒸馏（Distillation）.md"
source_ids:
- source-yane-archive-mo-xing-zheng-liu-distillation
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 模型蒸馏（Distillation）

模型蒸馏（Model Distillation），也常称为知识蒸馏，是通过教师模型提供的知识或行为信号训练学生模型的方法。学生模型通常希望在目标任务中获得较好的表现，并满足较低计算资源或其他部署要求。教师与学生的规模并非在所有蒸馏方法中都必须具有固定大小关系。

## 教师与学生模型
教师模型提供学习依据，学生模型依据这些信息调整参数。学习信号可以包括教师输出的概率分布、生成的答案、内部特征或其他经过整理的任务信息。可获得哪些信号取决于教师模型的访问方式与蒸馏方案。如果只能调用模型接口，通常无法直接获取所有内部表示。

## 蒸馏训练过程
首先确定希望学生模型掌握的任务及部署目标，再准备相应输入数据并获得教师模型输出。训练系统根据所选学习目标调整学生模型，使用独立测试数据评估表现。需要检查教师输出质量、样本覆盖及使用许可，避免把错误或不合适的行为传递给学生模型。

## 说明性示例
假设一个系统只需要对售后描述进行有限类别的分类。团队可以用较强模型辅助形成分类示范，并由人员核查边界样本，再尝试训练适合部署条件的学生模型。测试时应使用不同表达方式、未知类别和信息不足的记录，并检查学生模型是否达到业务需要。此例不代表具体模型的实际压缩比例或准确率。

## 与微调及量化的关系
微调描述基于已有模型继续训练的过程；蒸馏侧重学习信号来自教师模型。学生模型可以采用微调方式完成蒸馏。量化则主要改变数值表示方式，并不必然需要教师模型。多种方法能够结合，但它们的技术目标及验证条件应分别说明。

## 能力边界与工程评价
学生模型可能在目标任务上接近教师表现，却在其他任务上存在差距。蒸馏不能保证完整继承教师的知识、推理、安全或工具使用能力。评价应同时关注目标任务质量、延迟、资源消耗和维护成本。若教师服务条款不允许使用其输出训练其他模型，还需要调整数据及训练方案。

**相关词条：** 模型微调、模型量化、模型推理、模型后训练。

## 参考资料

1. 阿里云：模型蒸馏（ModelDistill）
2. 大模型与机器学习教程：大模型后训练
