---
id: article-ci-yuan-token
type: article
slug: ci-yuan-token
title: "词元（Token）"
seo_title: "词元（Token）"
description: "词元（Token），又称令牌，是语言模型处理序列时使用的基本离散单位。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第一批30篇中文发布稿/独立文章/013_词元（Token）.md"
source_ids:
- source-yane-archive-ci-yuan-token
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 词元（Token）

词元（Token），又称令牌，是语言模型处理序列时使用的基本离散单位。在文本任务中，词元可能对应一个词、词的一部分、标点符号、字符或字节相关单位，具体取决于模型采用的分词器。词元不是具有固定长度的自然语言计数单位，不能直接等同于汉字或英文单词。

## 分词与模型输入
分词器按照词表和编码规则将文本转换成一组编号。神经网络通过向量表示处理这些编号，而不是直接读取文字。模型产生输出编号后，分词器再将其解码为可读文本。词表中还可能包含用于区分消息角色、序列边界或其他控制信息的特殊词元，其具体形式由模型实现决定。

## 与上下文长度的关系
模型可处理的上下文范围通常使用词元数量表示。一轮请求可能包含用户问题、系统指令、历史消息、外部检索材料以及用于生成结果的空间。不同接口对输入、输出和其他词元的限制方式不完全一致。请求过长时，可能需要缩短历史内容、拆分文档或仅检索必要资料。

## 与计费的关系
部分模型服务按照输入和输出词元数量分别计费，并可能设置缓存或其他计费分类。假设某服务输入价格为每百万词元两元，输出价格为每百万词元六元。一项任务输入一千词元，输出五百词元，仅按该假设口径计算，费用为零点零零五元。此处为计算示例，不代表任何实际产品价格，也未计入额外工具费用。

## 使用中的常见误区
同一篇中文文章在不同分词器下可能得到不同数量的词元，因此不能用统一的汉字换算系数精确估计费用。预估时可以使用对应分词器，运行后再查看服务提供的使用记录。对于多模态输入，计量方法可能不同于纯文本分词，不宜直接套用文本规则。

## 产品设计意义
词元数量会影响上下文安排、运行成本及部分性能表现。产品经理可以通过典型任务记录实际输入输出长度，比较不同方案，并区分必要信息和重复材料。仅追求减少词元可能损害任务质量，合理的做法是结合效果测试优化信息组织。

**相关词条：** 上下文窗口、大语言模型、模型推理、词元计费与推理成本。

## 参考资料

1. 阿里云：大模型应用开发核心概念术语
2. Google机器学习速成课程：大型语言模型简介（中文）
