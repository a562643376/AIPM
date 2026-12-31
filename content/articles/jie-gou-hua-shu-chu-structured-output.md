---
id: article-jie-gou-hua-shu-chu-structured-output
type: article
slug: jie-gou-hua-shu-chu-structured-output
title: "结构化输出（Structured Output）"
seo_title: "结构化输出（Structured Output）"
description: "结构化输出（Structured Output）是指人工智能应用按照预先约定的数据结构返回结果的方式。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/048_结构化输出（Structured Output）.md"
source_ids:
- source-yane-archive-jie-gou-hua-shu-chu-structured-output
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 结构化输出（Structured Output）

结构化输出（Structured Output）是指人工智能应用按照预先约定的数据结构返回结果的方式。输出可以采用固定字段、数据类型、枚举值或层级关系组织，以便后续程序进行解析和处理。在大语言模型应用中，常见形式包括符合指定结构的JSON对象，但结构化输出并不局限于一种数据格式。

## 实现方式
应用可以通过提示词描述所需字段及格式，也可以使用模型服务提供的结构约束能力，例如指定JSON Schema。不同接口对支持的数据类型、约束范围及错误处理方式存在差异。生成结束后，程序仍应检查输出是否能够解析、字段是否齐全、取值是否合法，并在必要时启动重试或人工处理。

## 结构与内容的区别
格式正确仅说明返回值符合预设结构，不意味着事实正确或业务条件成立。例如返回的日期符合日期格式，并不代表它就是原始合同中的日期。结构化输出解决的是信息表达和机器处理的一部分问题，业务数据准确性仍需通过资料对照、规则校验或人工审核来确认。

## 应用示例
假设服务台希望把用户反馈转换为工单记录，可以定义问题类别、简要描述、是否影响核心功能和缺失信息等字段。类别使用限定选项，无法确认的信息用空值或约定标记表示。生成结果通过结构校验后，再由业务程序判断是否符合建单条件。若用户没有描述设备型号，系统应保持该字段为空，而不是让模型生成一个看似合理的型号。

## 产品设计与评测
结构设计应服务于下游任务，避免设置含义重叠或无法稳定判断的字段。测试时可以分别统计格式符合率、字段提取准确率、缺失信息处理和异常输入表现。对于需要执行业务操作的输出，还应核对用户权限、参数范围和操作条件。版本更新时要考虑旧数据及下游接口的兼容性。结构化输出有助于降低解析难度，但不能替代完整的接口契约、异常处理及业务验证机制。

**相关词条：** 提示词工程、函数调用、应用程序编程接口、验收标准、人工智能评测。

## 参考资料

1. 阿里云：大模型结构化输出
2. 阿里云：提示词工程指南
