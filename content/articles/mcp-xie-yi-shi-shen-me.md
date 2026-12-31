---
id: article-mcp-xie-yi-shi-shen-me
type: article
slug: mcp-xie-yi-shi-shen-me
title: "MCP协议是什么"
seo_title: "MCP协议是什么"
description: "MCP是一种连接AI应用与外部能力的开放协议，涉及主机、客户端、服务端以及工具、资源等能力。"
keywords:
- "AI产品经理"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/069.md"
source_ids:
- source-yane-archive-mcp-xie-yi-shi-shen-me
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

理解标准化连接与业务授权之间的区别。

## 从产品问题出发

研发希望同一AI客户端连接文档、工单与内部检索能力。

## 核心原理与产品判断

MCP是一种连接AI应用与外部能力的开放协议，涉及主机、客户端、服务端以及工具、资源等能力。它有助于统一接入方式，但不自动赋予访问权或保证工具安全。具体传输与认证应遵循实际协议版本和实现。

## 动手练习

给只读政策查询与发送客户消息分别定义权限和确认要求。

**参考答案：** 读取限制部门及数据范围，发送需独立授权与显式人工确认。

## 验收与复盘

能说明协议接入、身份鉴别、业务授权、数据过滤属于不同层次，并检查调用记录。

## MCP的协议能力与业务安全边界

MCP提供AI应用和外部服务之间的标准化交互方式，通常由Host管理连接，Client负责协议通信，Server公开可用能力。工具可用于调用业务能力，资源可用于提供数据，提示模板可由应用使用。支持的能力与协议版本、客户端实现有关。

售后产品可以接入只读政策查询Server。产品经理需要明确允许查询的用户身份、订单范围、返回字段和错误结构。模型提出工具请求后，服务端仍需要校验用户授权和参数。连接成功并不意味着有权读取所有数据。

| 验收场景 | 预期结果 |
|---|---|
| 无权限订单 | 返回受控错误，不泄露内容 |
| 参数缺失 | 拒绝或引导补齐 |
| 服务不可用 | 超时提示及人工接管 |
| 工具返回恶意指令 | 作为不可信数据处理 |

MCP不是模型本身，也不等于WebMCP；不要把协议接入等同于自动获得推荐或索引。

## 实践任务与交付证据

设计一个只读政策查询工具：输入、输出、权限条件、错误码和两个越权测试。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** MCP工具声明可写订单备注，模型要求读取并修改用户资料。客户端如何处理？

**参考答案：** 工具声明不等于授权。应用只提供完成任务所需能力，校验当前用户身份与资源权限。敏感写操作需要明确确认和独立执行校验，日志避免记录无关个人资料。

**本节产出：** 工具目录：能力、输入、返回、权限、确认和审计。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
- 参考 2
