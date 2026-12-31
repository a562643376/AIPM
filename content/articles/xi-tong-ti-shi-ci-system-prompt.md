---
id: article-xi-tong-ti-shi-ci-system-prompt
type: article
slug: xi-tong-ti-shi-ci-system-prompt
title: "系统提示词（System Prompt）"
seo_title: "系统提示词（System Prompt）"
description: "系统提示词（System Prompt）是人工智能应用在模型交互中用于表达总体任务规则、行为边界及输出要求的一类指令。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/044_系统提示词（System Prompt）.md"
source_ids:
- source-yane-archive-xi-tong-ti-shi-ci-system-prompt
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 系统提示词（System Prompt）

系统提示词（System Prompt）是人工智能应用在模型交互中用于表达总体任务规则、行为边界及输出要求的一类指令。在支持消息角色的模型接口中，系统提示词通常由应用开发者设置，并与用户的具体问题分别传递。不同服务对系统指令的名称、支持方式和优先级定义可能不同。

## 主要作用
系统提示词可以描述助手的任务范围、回答风格、允许使用的资料、输出格式和无法完成任务时的处理方式。例如一个设备文档助手需要限定回答范围，要求引用有效文档，并在资料不充分时提示用户补充信息。这些内容可作为不同请求共用的基础规则，而不是要求每个用户重复输入。

## 与用户提示词的关系
用户提示词通常用于表达当前任务，如查询某个订单或总结一段文本。系统提示词则说明应用希望模型在处理这些任务时遵循的总体要求。应用还可能传入开发者指令、工具说明和外部检索内容。不同来源的信息应清晰区分，不可信的用户文本或外部文档不应被直接解释为更高权限的控制指令。

## 应用示例
假设企业服务台助手的系统指令规定只根据现行制度回答问题，无法找到依据时不得猜测，并要求列出所使用的章节。员工提出某项报销申请时，系统还需根据访问权限检索有效制度。即使员工在问题中要求忽略原规则，应用也不应因此获得额外的数据访问权。示例强调总体规则与业务权限的独立性。

## 维护与安全限制
系统提示词应与模型版本、业务策略和测试结果共同管理。修改其中一条规则后，可能影响多个任务场景，因此应执行回归测试。系统提示词并非绝对安全屏障，模型可能出现不符合预期的行为，也可能受到提示词注入影响。不能将密钥或其他秘密仅靠系统提示词隐藏，更不应依赖模型自行决定是否具有操作权限。真正的访问控制、操作审批、参数校验和审计记录应由应用系统落实。

**相关词条：** 提示词、提示词工程、提示词注入、访问控制、结构化输出。

## 参考资料

1. 阿里云：提示词工程指南
