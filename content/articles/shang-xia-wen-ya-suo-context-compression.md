---
id: article-shang-xia-wen-ya-suo-context-compression
type: article
slug: shang-xia-wen-ya-suo-context-compression
title: "上下文压缩（Context Compression）"
seo_title: "上下文压缩（Context Compression）"
description: "上下文压缩（Context Compression）是对人工智能模型当前任务所需上下文进行缩减或重新组织的一类技术实践。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/049_上下文压缩（Context Compression）.md"
source_ids:
- source-yane-archive-shang-xia-wen-ya-suo-context-compression
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 上下文压缩（Context Compression）

上下文压缩（Context Compression）是对人工智能模型当前任务所需上下文进行缩减或重新组织的一类技术实践。其目标是在有限的上下文容量内保留关键内容，同时减少重复、无关或暂时不需要的信息。不同实现可能采用摘要、筛选、截断或专门的压缩表示等方法，尚无唯一标准。

## 压缩对象与实现方式
多轮会话、长篇文档、检索结果及工具执行记录都可能占用大量上下文。应用可以保留近期对话并归纳早期信息，也可以根据当前任务筛选相关段落，删除重复工具输出，或将详细记录保存在外部存储中，仅在需要时重新读取。采用摘要时，应区分事实、待确认信息及任务约束，避免将推测写成已确认结论。

## 与上下文窗口的关系
上下文窗口是模型一次处理所能容纳的信息范围，上下文压缩则是应用在该范围内管理信息的一种方式。扩大窗口并不能自动保证所有内容都被正确使用，压缩也不等于扩大模型的原生容量。压缩策略需要兼顾信息保留、成本和任务质量，不能只追求词元数量减少。

## 应用示例
一个持续处理软件问题的智能体可能经历多轮文件读取、测试及修改。为了在后续阶段保留工作状态，系统可以将已验证的问题、涉及的文件、尚未通过的测试及用户限制整理为摘要，并保存原始日志供回查。若摘要省略了用户明确禁止修改的模块，后续任务便可能违反约束。此例说明了关键状态保护的重要性。

## 评测与风险
压缩过程中可能丢失日期、否定条件、数值及异常细节，也可能引入摘要错误。测试时应比较压缩前后的任务成功率、重要事实保留率、词元消耗和响应延迟。对于不可丢失的信息，可以采用明确字段单独保存；需要精确引用时，应重新读取原始材料。压缩不宜承担删除敏感数据的唯一责任，敏感信息应由访问控制和数据治理机制管理。

**相关词条：** 上下文工程、上下文窗口、智能体记忆、检索增强生成、词元。

## 参考资料

1. 阿里云开发者社区：模型上下文压缩是如何工作的
2. 阿里云开发者社区：从提示工程转向上下文工程
