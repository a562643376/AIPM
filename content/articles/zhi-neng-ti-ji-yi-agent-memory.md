---
id: article-zhi-neng-ti-ji-yi-agent-memory
type: article
slug: zhi-neng-ti-ji-yi-agent-memory
title: "智能体记忆（Agent Memory）"
seo_title: "智能体记忆（Agent Memory）"
description: "智能体记忆（Agent Memory）是人工智能智能体在任务过程中保存、检索及利用历史信息的一类系统机制。"
keywords:
- "AI产品经理"
- "Agent"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/057_智能体记忆（Agent Memory）.md"
source_ids:
- source-yane-archive-zhi-neng-ti-ji-yi-agent-memory
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 智能体记忆（Agent Memory）

智能体记忆（Agent Memory）是人工智能智能体在任务过程中保存、检索及利用历史信息的一类系统机制。它可以帮助应用维持多轮交互的一致性、恢复任务状态或使用过去已经确认的事实。智能体记忆通常通过上下文和外部存储实现，不意味着模型参数会在每次交互后自动更新。

## 常见信息类型
任务内记忆主要记录当前目标、已执行操作、中间结果和待处理事项。跨会话记忆可以保存经授权的用户偏好、长期项目状态及其他具有持续价值的信息。部分系统还会存储知识事实或经过验证的经验记录。短期与长期的划分取决于保留期限、访问方式和产品需要，并非统一的技术标准。

## 存储与检索机制
系统可以将信息保存在会话状态、数据库、文件或向量索引中，随后按照任务标识、时间、权限及语义相关性获取。对于需要精确恢复的信息，应保存结构化字段或原始记录，而不是只依赖摘要。记忆还需要管理来源、更新及失效条件，避免将旧信息误用于新的业务情境。

## 应用示例
一个项目协作智能体在多个会话中帮助用户整理需求时，可以保存项目名称、已经确认的范围以及尚未完成的评审事项。再次处理该项目时，系统读取这些信息，减少重复询问。如果用户修改了项目范围，应更新相关记录，并防止旧约束继续影响后续任务。示例仅用于说明项目状态管理。

## 隐私与质量
记忆系统可能保存错误信息，也可能在不同用户或项目之间发生不当关联。因此需要明确数据保留期限、访问权限、更新及删除机制，并避免保存无必要的敏感信息。评测时可检查信息读取是否准确、过期记录是否得到纠正、任务恢复是否完整，以及用户能否控制有关数据。记忆数量增加不一定提高效果，错误或无关信息反而会影响判断。智能体记忆应围绕明确任务需要建立，并与上下文工程及数据治理共同设计。

**相关词条：** 上下文工程、上下文压缩、AI知识库、状态机、数据治理。

## 参考资料

1. 阿里云：智能体记忆MCP接入
2. Google Cloud：什么是智能体AI（中文）
