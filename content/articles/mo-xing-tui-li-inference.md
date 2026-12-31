---
id: article-mo-xing-tui-li-inference
type: article
slug: mo-xing-tui-li-inference
title: "模型推理（Inference）"
seo_title: "模型推理（Inference）"
description: "模型推理（Inference）是利用已经训练的模型处理新输入并计算输出的过程。"
keywords:
- "AI产品经理"
category: career
subcategory: learning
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
source_file: "03_AI产品经理百科/AI产品经理百科_第一批30篇中文发布稿/独立文章/022_模型推理（Inference）.md"
source_ids:
- source-yane-archive-mo-xing-tui-li-inference
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 模型推理（Inference）

模型推理（Inference）是利用已经训练的模型处理新输入并计算输出的过程。对于语言模型，推理可以表现为文本生成、分类或其他任务结果。推理与训练不同，常规推理通常使用已确定的参数进行计算，不需要根据每次用户请求更新模型权重。

## 生成式语言模型的推理过程
用户输入经过分词和编码后进入模型。常见的自回归生成系统先处理输入序列，形成后续计算所需的中间信息，再逐步计算下一个词元的概率并产生输出。服务端还可以缓存部分注意力计算所需的键和值，避免每次生成都重复处理全部已有信息。不同模型架构的具体计算方式可能不同。

## 性能指标
首词元延迟用于描述请求发出到第一个输出词元出现的时间，后续生成速度反映持续输出的效率。完整响应时间还可能包含排队、网络传输及其他业务处理时间。系统吞吐量描述一定时间内能够处理的请求或词元数量。评价指标时，应说明测量起点、输入输出长度、并发条件及硬件配置。

## 说明性示例
假设一个文档问答应用需要先检索相关段落，再调用语言模型生成答案。用户看到的等待时间可能来自文档检索、请求排队或模型计算，而不是全部属于模型推理。团队可以记录各阶段耗时，在相同输入和任务条件下比较优化前后的表现，以定位主要瓶颈。此例不对应具体服务的实测数据。

## 推理优化
批量处理、缓存、模型量化以及计算资源调度都可能影响推理表现。不同方法可能在单次响应速度、总体处理能力、显存占用和输出质量之间产生取舍。例如，增大批量可能提高总体处理效率，却可能使部分请求等待时间增加。实际效果需要结合运行负载验证。

## 产品设计意义
推理费用与用户体验是人工智能产品需要关注的工程条件。对于简单任务，可以评估较小模型是否足够；对于复杂任务，则应验证更强模型带来的质量改善是否值得增加资源投入。选择不能只依赖模型理论速度，应结合实际使用过程和质量要求。

**相关词条：** 词元、上下文窗口、模型量化、首词元延迟。

## 参考资料

1. AWS：大模型推理是什么？原理、阶段与优化（中文）
2. Google机器学习速成课程：什么是大语言模型？（中文）
