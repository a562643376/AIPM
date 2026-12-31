---
id: article-mo-xing-liang-hua-quantization
type: article
slug: mo-xing-liang-hua-quantization
title: "模型量化（Quantization）"
seo_title: "模型量化（Quantization）"
description: "模型量化（Quantization）是通过降低模型中某些数值的表示精度来减少存储或计算资源需求的技术方法。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第一批30篇中文发布稿/独立文章/023_模型量化（Quantization）.md"
source_ids:
- source-yane-archive-mo-xing-liang-hua-quantization
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 模型量化（Quantization）

模型量化（Quantization）是通过降低模型中某些数值的表示精度来减少存储或计算资源需求的技术方法。被量化的对象可能包括模型权重、激活值或推理过程中使用的缓存。量化不是把模型的知识直接删除，也不一定改变网络的层数或参数总量。

## 数值表示与量化
模型训练和推理可能使用不同精度的浮点数或整数表示。量化通过一定映射规则，将原始数值转换到较有限的表示范围。常见方法会使用比例因子等信息描述量化值与原始数值之间的关系。表示范围和精度降低后，部分数值可能发生近似误差，实际影响由模型及量化方法共同决定。

## 常见方式
训练后量化是在已有模型上进行转换，部分方法需要使用校准数据确定量化参数。量化感知训练则在训练过程中考虑低精度表示带来的影响。仅权重量化与同时量化权重和激活值具有不同运行要求。不同位宽、硬件及推理框架之间的支持情况并不完全相同。

## 说明性计算
假设某模型有十亿个参数，全部采用十六位数值表示，仅计算这些数值本身所需空间约为二十亿字节。如果全部转换为八位表示，则理论上约为十亿字节。该计算不包含量化参数、运行缓存、其他未量化数据及框架开销，因此不能直接作为实际显存占用的估计结果。

## 性能与质量验证
降低精度可能减少模型文件大小或内存访问开销，但实际推理速度还取决于硬件能否高效处理相应数据格式。某些任务对数值误差更加敏感，模型可能出现推理、输出格式或罕见样本表现下降。应在代表性任务中比较量化前后的质量、速度、资源使用和异常情况。

## 与模型蒸馏的关系
量化主要改变数值表示方式；蒸馏通常通过训练学生模型学习教师模型的能力。两者可以独立使用，也可能结合。工程选型应关注部署条件与实际目标，而不是仅追求更低位宽或更小的模型文件。

**相关词条：** 模型推理、模型蒸馏、低秩适配、混合专家模型。

## 参考资料

1. 阿里云：模型压缩
2. AWS：大模型推理是什么？原理、阶段与优化（中文）
