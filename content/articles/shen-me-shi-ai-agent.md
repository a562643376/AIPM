---
id: article-shen-me-shi-ai-agent
type: article
slug: shen-me-shi-ai-agent
title: "什么是AI Agent"
seo_title: "什么是AI Agent"
description: "Agent通常指在目标和约束下利用模型选择行动、调用工具并根据观察继续执行的系统，术语用法并不完全统一。"
keywords:
- "AI产品经理"
- "Agent"
- "Workflow"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/059.md"
source_ids:
- source-yane-archive-shen-me-shi-ai-agent
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

区分普通生成、固定流程和可动态选择工具的智能体。

## 从产品问题出发

客户反馈分析任务需要根据发现的问题继续查询不同版本和工单。

## 核心原理与产品判断

Agent通常指在目标和约束下利用模型选择行动、调用工具并根据观察继续执行的系统，术语用法并不完全统一。关键在于执行路径是否可动态变化，而非是否接入多个工具。任务必须设置可用工具、权限、步数及停止条件。

## 动手练习

设计一个只读反馈分析任务，列出工具和结束条件。

**参考答案：** 允许查询已授权工单与版本，达到证据充分或预算上限结束，输出待确认事项。

## 验收与复盘

能区分动态工具选择和固定流程，不能把自动执行等同无限自主权。

## Agent不等同于能聊天的模型

Agent通常可根据任务进展选择后续行动：读取客户问题，决定查询订单还是检索政策，观察结果后判断是否需要补充信息。与预设流程相比，它在行动路径上具有一定动态性，但自治范围由产品设计限定。

| 组成 | 作用 | 示例 |
|---|---|---|
| 目标 | 约束任务范围 | 生成售后建议 |
| 工具 | 获取信息或执行动作 | 只读订单查询 |
| 状态 | 记录已完成与待处理 | 政策版本和查询结果 |
| 控制层 | 限制权限、次数、时间 | 最多查询三次，缺证据停止 |

当任务路径清晰且规则稳定时，先尝试固定Workflow。对动态分析适度引入Agent，并以只读工具、明确停止条件和人工接管控制风险。工具调用成功不代表整个任务完成，需要检查最终结果。

## 实践任务与交付证据

给一个业务助手定义目标、工具白名单、三条停止规则和一条人工接管条件。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** Agent连续三次调用订单接口均失败，还在继续尝试。你会怎样设计？

**参考答案：** 在控制层设置超时、调用次数和停止条件；识别权限错误、临时故障与缺输入，分别拒绝、有限重试或询问用户。停止后保留已验证的任务状态，不生成虚构成功。

**本节产出：** 调用预算、错误分类、停止规则与人工处理说明。

## 延伸阅读

- 资料 1

### 专业参考补充

- 参考 1
