---
id: article-rag-jian-suo-zeng-qiang-sheng-cheng
type: article
slug: rag-jian-suo-zeng-qiang-sheng-cheng
title: "RAG（检索增强生成）"
seo_title: "RAG（检索增强生成）"
description: "典型链路包括离线文档处理、索引维护，以及在线查询、检索、筛选和生成。"
keywords:
- "AI产品经理"
- "RAG"
category: technology
subcategory: models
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/terms/rag.md"
source_ids:
- source-yane-archive-rag-jian-suo-zeng-qiang-sheng-cheng
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 定义

将外部知识检索结果作为生成模型上下文，以支持有依据的回答。

## 核心原理与适用条件

典型链路包括离线文档处理、索引维护，以及在线查询、检索、筛选和生成。检索方法可为关键词、向量或混合检索，不必限定某种数据库。访问控制应先于证据进入模型。

## AI产品经理应用示例

售后政策由知识库检索，订单状态由授权接口查询，资格由业务规则判断。

## 常见误区

RAG并不保证回答正确，也不会自动修复错误或过期的源资料。

## 使用边界与验证

典型RAG将检索结果加入生成上下文，检索、生成、引用验证是可分别测量的阶段。

**验证示例：** 分别模拟遗漏例外政策、引用过期政策与生成错误。

## 延伸资料

- 相关专业资料
