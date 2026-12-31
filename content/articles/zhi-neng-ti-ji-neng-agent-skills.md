---
id: article-zhi-neng-ti-ji-neng-agent-skills
type: article
slug: zhi-neng-ti-ji-neng-agent-skills
title: "智能体技能（Agent Skills）"
seo_title: "智能体技能（Agent Skills）"
description: "智能体技能（Agent Skills）是将特定任务所需的操作说明、专业知识和可复用资源组织为模块，使支持相应机制的人工智能智能体能够按需获取并使用这些信息的实践方式。"
keywords:
- "AI产品经理"
- "Agent"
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
source_file: "03_AI产品经理百科/AI产品经理百科_首批7篇中文词条/062_智能体技能（Agent Skills）.md"
source_ids:
- source-yane-archive-zhi-neng-ti-ji-neng-agent-skills
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 智能体技能（Agent Skills）

智能体技能（Agent Skills）是将特定任务所需的操作说明、专业知识和可复用资源组织为模块，使支持相应机制的人工智能智能体能够按需获取并使用这些信息的实践方式。智能体技能也用于指一种开放的技能包格式。通用的智能体能力与该格式规范需要区分，并非所有被称为技能的功能都遵循同一种技术规范。

## 技能包的组成

在公开的智能体技能（Agent Skills）格式规范中，一个技能包以目录为组织单位，至少包含一个名为SKILL.md的文件。该文件包含用于识别技能的元数据，以及提供任务说明的正文内容。规范要求必要的名称与描述字段，并允许提供许可等附加信息。

目录还可以根据需要包含脚本、参考资料和其他资产。例如，脚本可以执行确定性的数据转换，参考资料可以保存较详细的处理规则，资产可以是文档模板或完成任务所需的其他文件。并非每个技能都需要包含可执行程序。

技能包中的文件结构为智能体理解任务提供了统一入口，但具体加载方式和运行能力取决于宿主系统的实现。

## 工作机制

支持技能机制的系统可以根据任务描述发现可能相关的技能，在需要时读取详细说明或相关文件。这种按需加载方式有助于避免将所有领域说明一次性放入模型上下文。

例如，一个文档检查技能可以包含检查项目、输出结构、异常处理原则及参考格式。当用户需要检查符合条件的文档时，系统可以读取技能说明，并结合可用工具进行处理。若没有文档访问权限或必要的执行环境，技能本身并不能赋予系统这些能力。

## 与提示词、工具及模型上下文协议（MCP）的区别

提示词主要用于描述当前任务的指令和输出要求。技能包能够将多项说明、参考知识及相关资源组织为可重复使用的单元。

工具通常提供可调用的具体功能，例如读取文件、查询数据或执行计算。技能可以说明在什么条件下使用工具，以及如何检查工具返回结果。它并不必然提供工具本身。

模型上下文协议（MCP）主要用于AI应用与外部工具、资源及服务之间的标准化连接。技能可以描述如何使用某项已连接的能力，但二者解决的问题不同，也可以共同应用于一个智能体系统。

## 在AI产品中的应用

技能模块适用于具有重复性、专业流程或特定输出要求的任务，例如业务报告整理、文档格式检查、研发辅助和知识处理。

以模拟的合同信息抽取任务为例，技能可以定义需要识别的字段、缺失信息处理、数据来源记录及人工复核条件。对于日期、金额等字段，可结合确定性程序进行格式检查。系统不应在缺少原文依据时补填内容，也不应未经授权向外部发送合同资料。

将说明与程序相结合，有助于提高工作方式的可复用性，但具体质量仍需要通过测试确认。

## 安全与维护

技能可能包含执行脚本、访问文件或调用外部服务的说明。安装和启用技能前，需要核对来源、许可、执行权限和所依赖的工具，防止不受信任的内容影响智能体行为。

随着业务规则变化，技能说明与相关资源也可能过时。维护工作可以包括版本管理、代表性任务测试、异常场景检查及更新记录。技能的存在不代表模型一定遵循全部要求，也不能替代系统级访问控制和人工审核。

相关词条：AI智能体、提示词工程、模型上下文协议（MCP）、工具调用、上下文工程、智能体运行环境工程（Harness Engineering）。

> 术语说明：本文以“智能体运行环境工程”作为Harness Engineering在AI领域的描述性中文译名，并非统一标准译名。

## 参考资料

- Agent Skills Specification
- What is the Model Context Protocol?
