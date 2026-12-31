---
id: article-xiang-liang-shu-ju-ku-vector-database
type: article
slug: xiang-liang-shu-ju-ku-vector-database
title: "向量数据库（Vector Database）"
seo_title: "向量数据库（Vector Database）"
description: "向量数据库（Vector Database）是一类支持存储、管理及检索向量表示的数据系统。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/034_向量数据库（Vector Database）.md"
source_ids:
- source-yane-archive-xiang-liang-shu-ju-ku-vector-database
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 向量数据库（Vector Database）

向量数据库（Vector Database）是一类支持存储、管理及检索向量表示的数据系统。它通过向量相似度查询等能力，帮助应用在大量对象中寻找与查询特征接近的候选记录。典型使用场景包括语义搜索、图片检索、推荐系统和检索增强生成。

## 数据结构与检索机制
一条向量记录通常由标识符、数值向量以及用于描述原始对象的元数据组成。元数据可以记录文档编号、分类、更新时间或权限标签。查询时，系统生成查询向量，在索引中搜索相似记录，返回候选标识及相关分数。对于数据量较大的系统，常采用近似最近邻索引降低搜索成本，例如基于图结构或聚类的索引方式。近似查询在速度、资源占用与召回效果之间存在取舍。

## 与向量索引的区别
向量索引是用于加速向量查询的数据结构或算法实现；向量数据库则还可能提供持久化、记录更新、过滤、并发访问和运维管理等能力。关系型数据库或搜索引擎也可以通过扩展支持向量检索，因此实现语义搜索不一定需要单独部署专用向量数据库。选择方案取决于数据规模、查询类型和系统维护要求。

## 应用示例
一个企业资料检索系统将每个文档片段转换为向量，同时保存文档所属部门及有效版本。用户查询“差旅住宿额度”时，系统可先限定可访问的部门和生效日期，再在相应记录范围内查找相关段落。实际产品也可能先召回再过滤，但需要避免因过滤导致合格候选不足。该例仅用于说明设计思路。

## 性能及使用边界
向量维度、索引配置、数据更新频率和过滤条件都会影响查询表现。评估时可以同时观察召回率、查询延迟、内存占用及数据更新的可见时间。更快的查询并不一定返回更准确的候选。向量数据库不负责判断文档中的事实是否正确，也不能凭相似分数识别所有权限风险。原始资料应保留可追溯的引用位置，检索结果还需要结合业务规则或重排序进行筛选。对于小型静态数据集，直接相似度计算也可能满足需求，不必过早增加系统复杂度。

**相关词条：** 向量嵌入、语义检索、混合检索、检索增强生成、元数据。

## 参考资料

1. IBM：什么是向量数据库（中文）
2. Microsoft Learn：RAG信息检索阶段（中文）
