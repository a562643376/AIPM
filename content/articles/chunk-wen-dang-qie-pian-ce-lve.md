---
id: article-chunk-wen-dang-qie-pian-ce-lve
type: article
slug: chunk-wen-dang-qie-pian-ce-lve
title: "Chunk文档分段策略"
seo_title: "Chunk文档分段策略"
description: "文档分段是把长文组织为可检索单位。过短可能丢上下文，过长可能增加无关内容与成本；按标题、条款和语义边界拆分往往更可解释。重叠不能无限增加；需要版本、适用地区、来源和权限元数据。"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/050.md"
source_ids:
- source-yane-archive-chunk-wen-dang-qie-pian-ce-lve
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

理解切片粒度、重叠和元数据的取舍。

## 从产品问题出发

政策“支持退货”与下一段“定制商品除外”被拆开，模型遗漏例外。

## 核心原理与产品判断

文档分段是把长文组织为可检索单位。过短可能丢上下文，过长可能增加无关内容与成本；按标题、条款和语义边界拆分往往更可解释。重叠不能无限增加；需要版本、适用地区、来源和权限元数据。

## 动手练习

将一般退货条款和例外条款组织成两个带关联的检索单元，并设计查询。

**参考答案：** 每个单元携带条款ID、适用对象、版本，检索后可补齐关联例外。

## 验收与复盘

比较不同粒度的证据召回与引用完整率，不能只看向量分数。

## 用反例测试切片策略

考虑一段政策：标准商品签收七天内可申请退货，定制品除外。若固定长度切片恰好切断后半句，检索返回前半句就可能遗漏例外；若切片太长，无关段落占据上下文，并增加成本。可先按标题、段落、表格行和条款结构分组，再用Token上限切分；跨段依赖可通过重叠或父子片段补足。

| 策略 | 优点 | 风险 |
|---|---|---|
| 固定长度 | 容易实现与批量处理 | 可能断开完整语义 |
| 结构化切片 | 保留标题及条款边界 | 依赖解析准确性 |
| 父子片段 | 小片段检索、大范围取证 | 额外上下文和实现成本 |

用同一组问题比较至少两种策略，记录相关证据覆盖、噪声、索引规模及实际生成质量。不能给出适合所有知识库的固定长度。片段应携带文档ID、条款标题、版本与权限等元数据。

## 实践任务与交付证据

准备三段含例外的虚构政策，手动切片并模拟检索，记录丢失例外的次数。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 同一条款被多个重叠片段重复返回，Top-K里只有一个知识主题，如何处理？

**参考答案：** 在排序后按原文ID、范围和内容去重；结合父子片段或相邻片段补充缺失语义。以问题级相关证据覆盖和生成质量为主，评估去重是否误删例外。

**本节产出：** 切片实验记录：片段ID、来源、重复情况及遗漏证据。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
