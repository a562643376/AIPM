---
id: article-shang-xia-wen-gong-cheng-context-engineering-shang-xia-wen-d
type: article
slug: shang-xia-wen-gong-cheng-context-engineering-shang-xia-wen-d
title: "上下文工程（Context Engineering）：上下文的组成与管理"
seo_title: "上下文工程（Context Engineering）：上下文的组成与管理"
description: "上下文工程（Context Engineering）是围绕人工智能模型处理任务时所需信息进行选择、组织、传递和维护的工程实践。"
keywords:
- "AI产品经理"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/043_上下文工程（Context Engineering）.md"
source_ids:
- source-yane-archive-shang-xia-wen-gong-cheng-context-engineering-shang-xia-wen-d
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 上下文工程（Context Engineering）

上下文工程（Context Engineering）是围绕人工智能模型处理任务时所需信息进行选择、组织、传递和维护的工程实践。它关注模型在某个执行阶段实际能够获得的完整信息，包括任务指令、历史消息、外部知识、工具定义及任务状态。该术语属于不断演进的技术实践，尚无唯一的标准化流程。

## 上下文的组成与管理
复杂应用需要决定哪些信息应该进入当前请求，以及如何保持这些信息之间的关系。系统指令用于说明应用规则，用户消息表达当前目标，检索材料提供外部证据，工具返回结果则反映执行状态。不同信息的可信程度和有效期可能不同，组织时应保留来源、身份和时间信息。对于多轮任务，还需要维护当前阶段、尚未完成的事项以及已经确认的约束。

## 与提示词工程的区别
提示词工程重点研究任务指令及示例如何表达。上下文工程进一步关注输入信息从哪里取得、何时取得、如何筛选，以及何时更新或压缩。二者相互关联，但上下文工程并非简单地编写更长的提示词。检索增强生成、会话状态管理、工具结果筛选和上下文压缩都可以是实现方式的一部分。

## 应用示例
在企业合同查询助手中，用户询问某合同的付款条件，系统可以根据其授权范围查找对应合同及有效补充协议，并只提供相关章节。若用户随后询问违约责任，应用应保留已确认的合同标识，但重新获取适用于新问题的条款，而不是不断附加整份合同文本。该例说明了持续任务中的信息选择与状态维护。

## 质量与运行边界
上下文容量有限，加入大量无关信息会增加成本，也可能削弱关键信息的辨识度。系统需要检查证据是否完整、历史摘要是否遗漏限制条件、工具返回是否可信，以及敏感信息是否被不必要地传递。测试时可以对比不同信息组织策略的答案正确性、引用质量和执行费用。上下文工程不能保证模型一定正确使用所有资料，因此仍需要任务评测和外部控制机制。

**相关词条：** 上下文窗口、检索增强生成、提示词工程、上下文压缩、智能体记忆。

## 参考资料

1. 阿里云开发者社区：从提示工程转向上下文工程
2. 阿里云开发者社区：模型上下文压缩是如何工作的
