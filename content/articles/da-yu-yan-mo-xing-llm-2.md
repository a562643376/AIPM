---
id: article-da-yu-yan-mo-xing-llm-2
type: article
slug: da-yu-yan-mo-xing-llm-2
title: "大语言模型（LLM）"
seo_title: "大语言模型（LLM）"
description: "大语言模型（Large Language Model，简称LLM）是一类利用大量语言数据训练的机器学习模型，能够处理语言序列，并在适当条件下执行文本生成、理解、分类和信息提取等任务。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第一批30篇中文发布稿/独立文章/011_大语言模型（LLM）.md"
source_ids:
- source-yane-archive-da-yu-yan-mo-xing-llm-2
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 大语言模型（LLM）

大语言模型（Large Language Model，简称LLM）是一类利用大量语言数据训练的机器学习模型，能够处理语言序列，并在适当条件下执行文本生成、理解、分类和信息提取等任务。现代生成式大语言模型多采用Transformer架构。模型规模并无统一的固定门槛，模型能力还取决于训练数据、结构和训练方法。

## 语言处理机制
计算机不能直接按照人类阅读方式理解文字。模型首先通过分词器将文本转换成词元序列，然后利用向量表示将这些离散单位送入神经网络。网络中的注意力等计算机制处理词元之间的关系。对于常见的自回归模型，每个生成步骤根据已有序列估计后续词元的概率，并按一定解码策略选取词元，逐步形成文本。

## 训练与使用
预训练通常使模型学习语言结构和数据中的各种模式。后续训练可以改善指令遵循、回答形式或特定任务表现。推理则是在训练完成后，使用模型参数处理新的输入。使用模型生成一段回答，通常不意味着模型参数因此发生更新。应用保存的会话历史与模型训练也属于不同机制。

## 应用示例
假设用户需要整理会议纪要，可以向模型提供转写文本和摘要要求，得到议题、待办事项及需要确认的问题。用户应检查模型是否遗漏否定语句、混淆责任人或错误推断日期。若应用需要了解企业近期制度，可结合外部知识检索提供相关资料。此例说明大模型在软件中的作用，并不代表已有产品的准确率。

## 能力与局限
流畅的输出不代表内容一定准确。模型可能生成不存在的信息，不能保证所有指令得到严格执行，也可能在输入过长或要求冲突时出现错误。实际应用应设置合理的输入范围、事实核验和异常处理方式。对于涉及重大业务决策的场景，模型输出需要接受适当的专业检查。

## 与基础模型的区别
基础模型是能够适应多种下游任务的模型范畴，涵盖语言、视觉等方向。大语言模型是其中与语言建模密切相关的一类。多模态模型则可以在语言之外处理其他数据形式。具体支持能力以模型实际说明和测试结果为准。

**相关词条：** 词元、Transformer架构、上下文窗口、模型推理。

## 参考资料

1. Google机器学习速成课程：大型语言模型简介（中文）
2. Google机器学习速成课程：什么是大语言模型？（中文）
