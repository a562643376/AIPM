---
id: article-da-mo-xing-wei-shen-me-hui-chan-sheng-huan-jue
type: article
slug: da-mo-xing-wei-shen-me-hui-chan-sheng-huan-jue
title: "大模型为什么会产生幻觉"
seo_title: "大模型为什么会产生幻觉"
description: "模型生成目标与事实核验不同。训练知识不足、证据缺失、上下文冲突和任务模糊都可能导致无依据输出。先检查原始政策，再看检索结果、提示词和生成；并非所有错误都应归因于模型。"
keywords:
- "AI产品经理"
- "RAG"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/019.md"
source_ids:
- source-yane-archive-da-mo-xing-wei-shen-me-hui-chan-sheng-huan-jue
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

区分事实错误、无依据生成和业务规则错误。

## 从产品问题出发

售后助手编造了一条不存在的“15天无理由退货”政策。

## 核心原理与产品判断

模型生成目标与事实核验不同。训练知识不足、证据缺失、上下文冲突和任务模糊都可能导致无依据输出。先检查原始政策，再看检索结果、提示词和生成；并非所有错误都应归因于模型。

## 动手练习

为缺失政策、冲突政策、过期政策分别设计一个测试问题。

**参考答案：** 缺失时提示待确认；冲突时按版本和适用范围核对；过期政策不进入有效证据。

## 验收与复盘

评测记录同时包含答案、证据、错误归因和人工处理，不用单一准确率掩盖风险。

## 把幻觉分解成可定位的问题

不能只把所有错误归因于模型。售后助手错误地说“定制品也可以七天退货”，可能是知识库缺少例外政策、检索未返回例外、模型忽略已返回条款，或前端把草稿误显示成已确认结果。诊断时先保存本次输入、检索片段、模型版本和最终渲染记录。

| 现象 | 优先检查 | 改进方向 |
|---|---|---|
| 无证据却给出政策 | 检索和拒答策略 | 缺证据转人工 |
| 引用旧条款 | 生效日期和过滤 | 版本治理 |
| 引用正确但结论相反 | 上下文和生成 | 针对例外设计评测 |
| 虚构执行成功 | 工具返回与状态 | 从系统结果呈现状态 |

RAG能补充外部资料，却不能保证模型不产生错误；降低采样随机性也不等于保证事实准确。针对高风险动作，模型只生成建议，实际操作需权限、规则校验和确认。

## 实践任务与交付证据

对四个错误答案标注根因，并给每类设计至少一个能够复现的评测样本。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 回复引用了正确政策，却把“不适用”写成“适用”，是检索问题吗？

**参考答案：** 已有正确证据但结论相反，优先检查生成环节、指令和输入呈现方式。加入专门针对否定与例外的测试，并核对输出引用和结论，关键结论必要时由规则或人工验证。

**本节产出：** 分类标注：资料问题、检索问题、生成问题、状态展示问题。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
