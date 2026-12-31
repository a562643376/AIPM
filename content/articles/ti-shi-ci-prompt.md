---
id: article-ti-shi-ci-prompt
type: article
slug: ti-shi-ci-prompt
title: "提示词（Prompt）"
seo_title: "提示词（Prompt）"
description: "提示词（Prompt）是向人工智能模型提供任务要求及相关信息的输入内容。"
keywords:
- "AI产品经理"
- "提示词"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/041_提示词（Prompt）.md"
source_ids:
- source-yane-archive-ti-shi-ci-prompt
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 提示词（Prompt）

提示词（Prompt）是向人工智能模型提供任务要求及相关信息的输入内容。在生成式人工智能应用中，提示词可以包含问题、指令、背景资料、示例和输出约束。它帮助模型理解当前任务及预期结果，但并不等于能够保证执行的程序指令。

## 提示词的主要组成
一条任务提示可以包括需要完成的目标、适用的背景、待处理的数据、输出形式以及限制条件。例如，文本摘要任务需要说明摘要面向什么读者、应当保留哪些信息，以及是否允许补充原文之外的解释。简单问题可能只需一句话，复杂任务则可以按明确的字段组织输入。提示词不必越长越好，冗余或互相矛盾的要求可能干扰模型判断。

## 提示词在系统中的位置
应用程序可能分别向模型传递系统指令、用户消息和工具返回结果。不同模型接口对消息角色及优先级的支持方式存在差异。提示词只是完整上下文的一部分，历史对话、外部知识、工具定义等内容也可能影响输出。模型参数、采样配置和上下文限制同样会改变任务结果。

## 应用示例
假设产品团队希望自动提取客户意见，可将任务写为“从下列反馈中提取产品功能、问题描述及紧急程度；未提及的字段留空；不要编造用户意见”。与笼统地要求“分析这段反馈”相比，这种描述提供了更明确的任务边界。若结果将交给统计系统，还需要定义紧急程度的合法取值，并由程序检查数据格式。示例仅用于说明提示词设计。

## 使用边界与质量检验
提示词能够影响生成行为，但不能单独确保事实正确、格式合法或用户没有越权。应使用常见问题、模糊输入、缺失字段及不适用任务构建测试集，观察指令能否得到稳定执行。需要保护敏感信息时，不能只在提示词中要求模型保密，还需要访问控制等外部机制。对于来自网页、文件或用户的内容，应区分待分析的数据和应用本身的指令，避免不可信文本改变任务目标。

**相关词条：** 提示词工程、系统提示词、上下文工程、结构化输出、提示词注入。

## 参考资料

1. 阿里云：提示词工程指南
