---
id: article-wen-dang-qie-fen-chunking
type: article
slug: wen-dang-qie-fen-chunking
title: "文档切分（Chunking）"
seo_title: "文档切分（Chunking）"
description: "文档切分（Chunking）是将长文档划分成较小内容单元的处理方法。"
keywords:
- "AI产品经理"
- "RAG"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/035_文档切分（Chunking）.md"
source_ids:
- source-yane-archive-wen-dang-qie-fen-chunking
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 文档切分（Chunking）

文档切分（Chunking）是将长文档划分成较小内容单元的处理方法。在检索增强生成系统中，切分后的片段通常作为索引和检索的基本对象，以便应用获取与问题相关的局部知识，并在有限的模型上下文中组织证据。

## 常见切分方式
固定长度切分按照字符数或词元数形成片段，便于统一处理，但可能将完整句子或规则拆开。结构化切分依据标题、段落、章节及列表等边界，能够尽量保留原文组织。语义切分则尝试利用内容主题变化确定边界。某些系统会在相邻片段之间保留少量重叠，降低关键信息恰好落在切分边界而被遗漏的风险。对于表格、公式、代码或扫描文件，往往还需要专门解析策略。

## 切分粒度的影响
较小的片段便于精确匹配，但可能缺少解释某个条款所需的前提。较大的片段保留更多背景，却容易引入与当前问题无关的信息，占用上下文空间。不存在适合所有知识库的固定片段长度。切分策略应结合文档类型、嵌入模型输入限制、目标查询以及引用需求进行选择。片段还应关联原文位置、标题、版本等元数据，便于后续回溯。

## 应用示例
假设某公司报销制度有一段说明“住宿费用上限”，下一段说明“特殊地区例外”。如果两段被完全独立检索，回答可能只包含一般额度，遗漏适用条件。可以尝试按同一小节切分，或者在检索到额度片段后同时获取相关例外条款。此处为说明性案例，并不代表统一的报销制度结构。

## 如何评估切分效果
可准备一组真实业务中常见的问题，记录回答所需的完整证据，并比较不同切分策略能否将证据放入候选集合。除检索命中外，还应检查片段重复率、索引大小、上下文占用及引用准确性。文档更新后，需要重新处理受影响的片段，并避免旧版本与新版本同时作为现行资料。切分只是知识预处理环节，不能弥补原始资料缺失或错误，也不能替代权限过滤和生成质量评测。

**相关词条：** AI知识库、向量嵌入、检索增强生成、上下文窗口、重排序。

## 参考资料

1. Microsoft Learn：实现高级RAG管道（中文）
2. Microsoft Learn：RAG信息检索阶段（中文）
