---
id: article-token-shi-shen-me
type: article
slug: token-shi-shen-me
title: "Token是什么"
seo_title: "Token是什么"
description: "Token是分词器处理的单位，可以是词、子词、字符或字节片段；不是固定汉字数。"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/015.md"
source_ids:
- source-yane-archive-token-shi-shen-me
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

理解Token计量与上下文、成本的关系。

## 从产品问题出发

一条售后草稿只有100字，完整政策和对话却可能很长。

## 核心原理与产品判断

Token是分词器处理的单位，可以是词、子词、字符或字节片段；不是固定汉字数。模型不同，分词结果可能不同。系统提示、工具描述、历史和检索文档也会占用输入。计费口径应以供应商用量记录为准。

## 动手练习

在分词实验中输入中文、英文、数字和标点，对比教学分词规则与真实分词概念。

**参考答案：** 不同规则可能生成不同片段，教学规则仅展示边界差异，不能用于报价。



## 验收与复盘

能说明为什么不能把字数直接当Token，并使用实际模型分词器或API usage估算成本。

## 用Token预算而不是字符预算设计功能

分词方式由模型的词表与编码算法决定；中文、英文、数字、空格和标点的分布会影响Token数量。同一句话在不同模型上可能产生不同的计数，不能用固定字符换算率作为计费依据。本页实验展示两种人为切分规则，仅帮助理解边界。

假设一次客服调用由指令600、当前问题100、政策证据1800、历史对话500个输入Token组成，预算为3000；预留1000个输出Token。若再拼接两条各2000 Token的历史记录，输入就增加至7000。设计上可以按任务选择证据与历史，而不是删除关键限制。

产品上线后记录供应商返回的实际usage，按输入、输出、缓存及其他计费项拆账，观察P50/P95输入长度；对异常长输入设上限和明确反馈。避免在截断时丢失权限规则、否定词与例外政策。

## 实践任务与交付证据

用模拟切分比较“AI产品2026”和纯中文句子；解释为何模拟片段数不能当作账单，再填写自己的预算表。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 两个模型对同一份文档的Token统计不同，能否据字符数估算哪个更便宜？

**参考答案：** 不能仅比较字符数。需要模型对应编码、实际输入输出用量、单价和任务成功率。工具定义和系统消息也可能进入计量。对同一批任务比较真实usage更可靠。

**本节产出：** 按模型列出输入、输出及缓存（如有）实际或明确假设的用量。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
- 参考 2
