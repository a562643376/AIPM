---
id: article-zhi-shi-tu-pu-knowledge-graph
type: article
slug: zhi-shi-tu-pu-knowledge-graph
title: "知识图谱（Knowledge Graph）"
seo_title: "知识图谱（Knowledge Graph）"
description: "知识图谱（Knowledge Graph）是一种以实体及实体之间的关系组织知识的表示方式。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/039_知识图谱（Knowledge Graph）.md"
source_ids:
- source-yane-archive-zhi-shi-tu-pu-knowledge-graph
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 知识图谱（Knowledge Graph）

知识图谱（Knowledge Graph）是一种以实体及实体之间的关系组织知识的表示方式。它通常将人物、组织、地点、设备、事件或其他概念表示为节点，将它们之间的联系表示为边，并可以为节点和关系添加属性、来源及其他描述信息。

## 知识表示与构建
在一种常见表示方法中，知识可以写成主体、关系、客体组成的三元组。例如“设备甲—属于—设备系列乙”。知识图谱也可以采用属性图等不同数据模型，并不局限于三元组存储。构建过程可能涉及确定概念与关系类型、从资料中提取实体、处理同名及别名、核对关系、保存来源及更新数据。自动抽取有助于提高处理效率，但需要对关键事实进行验证。

## 与数据库及向量检索的区别
关系型数据库通过表及字段组织数据，知识图谱则特别适合表达复杂的关联网络。向量检索通常依据对象表示的相似程度查找内容，而图谱查询可以按照明确的关系路径获取信息。两种方式可以结合使用，例如先通过语义检索定位实体，再查询其相关节点。并不是所有知识库都需要建立图谱，简单文档查询可能使用全文检索即可。

## 应用示例
某设备管理系统希望查询特定型号设备的供应商、零部件和维护手册。可以将这些对象分别作为实体，建立型号与零部件、设备与手册、零部件与供应商等关系，并记录有效日期。当用户询问受某零部件调整影响的设备时，系统可沿已建立的关系查询候选范围。该设计为说明性场景，具体影响仍需依据最新业务数据核实。

## 知识质量与局限
图谱的可靠性依赖实体识别准确性、关系定义一致性及事实来源。如果自动提取系统将同名组织错误合并，后续多步查询可能进一步放大错误。因此需要管理实体标识、关系来源、时间属性及冲突处理。图谱中的缺失关系也不能直接解释为该关系不存在。人工智能应用使用图谱获取证据时，应保留可追溯信息，并根据业务风险开展人工确认和查询质量评测。

**相关词条：** AI知识库、实体、元数据、语义检索、检索增强生成。

## 参考资料

1. IBM：什么是知识图谱（中文）
