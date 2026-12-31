---
id: article-ren-gong-zhi-neng-zhi-neng-ti-ai-agent
type: article
slug: ren-gong-zhi-neng-zhi-neng-ti-ai-agent
title: "人工智能智能体（AI Agent）"
seo_title: "人工智能智能体（AI Agent）"
description: "人工智能智能体（AI Agent）是能够根据任务目标和环境信息选择行动，并通过行动结果调整后续处理的人工智能系统。"
keywords:
- "AI产品经理"
- "Agent"
category: technology
subcategory: engineering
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/051_人工智能智能体（AI Agent）.md"
source_ids:
- source-yane-archive-ren-gong-zhi-neng-zhi-neng-ti-ai-agent
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 人工智能智能体（AI Agent）

人工智能智能体（AI Agent）是能够根据任务目标和环境信息选择行动，并通过行动结果调整后续处理的人工智能系统。在生成式人工智能应用中，智能体通常结合大语言模型、外部工具和运行控制机制，使模型可以参与多步骤任务的执行。并非所有智能体都必须采用大语言模型，也并非所有对话机器人都具有智能体能力。

## 系统组成
智能体可以由感知或输入处理、任务决策、工具接口、状态管理以及运行控制等部分构成。模型负责理解任务并参与判断，工具提供查询或执行能力，运行框架负责协调步骤、记录结果和处理异常。系统可根据需求引入记忆、计划管理和人工审批等机制。这些组件的具体划分会随着应用架构而变化。

## 执行过程
智能体接收任务后，可以先判断需要哪些信息，选择适合的工具获取结果，再根据反馈决定是否继续。任务完成、出现不可恢复的错误、达到预算限制或需要人工确认时，运行系统应进入相应状态。智能体的自主程度受其可用工具、业务规则和授权范围限制，不意味着可以自由执行任何操作。

## 应用示例
一个企业库存查询智能体接到“哪些商品可能需要补货”的任务后，可以先读取授权范围内的库存数据及近期销量，再按照既定规则计算候选商品。若缺少补货周期，系统可以提示资料不足。生成补货建议与实际提交采购订单应当分别处理，后者需要符合业务授权及审批规则。此例仅用于说明智能体设计。

## 质量与安全
智能体可能发生错误规划、无效调用、重复执行和结果判断错误。评价系统时，除了检查最终答案，还应记录工具选择、参数、执行轨迹、任务耗时与停止原因。对于写入、删除或对外发送等操作，应设置权限及必要的确认机制，防止重复或越权执行。对于流程明确的简单任务，使用固定程序可能更加经济；是否引入智能体应由任务复杂度和验证结果决定。

**相关词条：** 工作流、多智能体、智能体任务规划、智能体记忆、人在回路。

## 参考资料

1. 阿里云：新版智能体应用
2. Google Cloud：智能体AI系统设计模式（中文）
