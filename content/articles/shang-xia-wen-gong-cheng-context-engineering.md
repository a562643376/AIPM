---
id: article-shang-xia-wen-gong-cheng-context-engineering
type: article
slug: shang-xia-wen-gong-cheng-context-engineering
title: "上下文工程（Context Engineering）"
seo_title: "上下文工程（Context Engineering）"
description: "上下文工程（Context Engineering）是围绕人工智能模型在执行任务时能够获取的信息进行选择、组织、更新及管理的工程实践。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_首批7篇中文词条/043_上下文工程（Context Engineering）.md"
source_ids:
- source-yane-archive-shang-xia-wen-gong-cheng-context-engineering
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 上下文工程（Context Engineering）

上下文工程（Context Engineering）是围绕人工智能模型在执行任务时能够获取的信息进行选择、组织、更新及管理的工程实践。它关注如何在有限的上下文容量、成本和运行条件下，为模型提供与当前任务相关且适当的信息，从而改善任务理解、工具使用和输出质量。

该概念在大语言模型及智能体应用中得到较多讨论，目前不同工程团队的具体定义及实现范围仍存在差异。

## 上下文包含哪些信息

上下文是模型在一次推理过程中能够接收和利用的输入信息。对于复杂AI应用，它除了用户问题和任务指令，还可能包含历史对话、外部检索资料、工具描述、工具执行结果、运行状态以及与任务有关的环境信息。

上下文窗口描述模型能够处理的信息容量，但容量并不代表每段信息都能被同等有效地利用。过多不相关的信息可能增加推理成本、影响任务焦点；缺少必要的信息则可能导致模型猜测或无法完成任务。

## 核心工程活动

上下文选择是根据任务目标确定哪些资料需要传递给模型。对于知识问答，可以通过关键词或语义检索寻找相关文档，而非将全部知识库一次性输入模型。

上下文组织关注信息来源、结构、优先顺序和边界。例如将用户问题与检索结果分开，保留文档标题、版本及时间信息，使模型能够区分不同知识来源。

上下文更新关注多轮任务中的信息变化。智能体完成某项操作后，应获取新的执行结果和任务状态，而非继续使用已经过时的信息。

上下文压缩则用于管理较长的运行过程，通过摘要、筛选或外部状态存储减少重复内容。压缩时需要避免丢失关键约束、用户确认事项及未完成任务。

## 应用场景

企业知识助手需要根据用户权限和问题选择文档。编程智能体需要读取相关代码、项目规范和测试反馈。多步骤任务系统需要维护执行进度及中间结果。上述场景均涉及上下文工程，但不必采用相同的技术结构。

例如，在模拟的售后服务助手中，用户询问某项产品是否符合退换条件。系统可以先确认商品类型和订单时间，再从当前有效规则中获取相应条款，并将条款及必要订单信息提供给模型。若缺少订单信息，应返回需要补充的条件，而不是让模型自行推测。

## 与提示词工程和检索增强生成（RAG）的关系

提示词工程通常强调指令与任务表达。上下文工程在此基础上关注输入信息的完整状态，包括动态知识、工具、记忆和运行状态。检索增强生成主要通过外部检索为模型提供知识依据，是实现上下文工程的一种常见方式，但并非全部。

上下文工程也可以不使用向量数据库。例如，针对已经确定编号的订单，直接调用经过授权的业务接口即可获得相关状态。

## 质量评估与局限

上下文工程需要同时关注信息相关性、完整性、时效性及权限。评测可以包括相关文档是否被检索、必要字段是否保留、过时数据是否混入、上下文长度是否合理，以及模型是否依据所提供的信息完成任务。

外部文档可能包含恶意指令，历史记录也可能存在错误。上下文工程不能仅依赖模型区分可信指令与普通数据，还应配合数据隔离、权限控制、输出校验和操作审核。即使提供了正确资料，也不能保证模型一定给出正确答案。

相关词条：提示词工程、上下文窗口、检索增强生成（RAG）、智能体记忆、工具调用、智能体运行环境工程（Harness Engineering）。

> 术语说明：本文以“智能体运行环境工程”作为Harness Engineering在AI领域的描述性中文译名，并非统一标准译名。

## 参考资料

- Effective context engineering for AI agents
- Design and Develop a RAG Solution
