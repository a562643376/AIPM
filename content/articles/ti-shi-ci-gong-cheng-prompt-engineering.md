---
id: article-ti-shi-ci-gong-cheng-prompt-engineering
type: article
slug: ti-shi-ci-gong-cheng-prompt-engineering
title: "提示词工程（Prompt Engineering）"
seo_title: "提示词工程（Prompt Engineering）"
description: "提示词工程（Prompt Engineering）是围绕人工智能模型的输入指令、任务描述、示例和输出要求进行设计、测试与优化的实践方法，目的在于使模型更稳定地理解任务，并在给定条件下产生符合应用要求的"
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
source_file: "03_AI产品经理百科/AI产品经理百科_首批新增7篇初稿/042_提示词工程（Prompt Engineering）.md"
source_ids:
- source-yane-archive-ti-shi-ci-gong-cheng-prompt-engineering
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 提示词工程（Prompt Engineering）

提示词工程（Prompt Engineering）是围绕人工智能模型的输入指令、任务描述、示例和输出要求进行设计、测试与优化的实践方法，目的在于使模型更稳定地理解任务，并在给定条件下产生符合应用要求的结果。它通常不直接改变模型参数，而是通过调整模型接收的信息影响其生成行为。

## 提示词的基本组成

在生成式人工智能应用中，提示词可以包含任务目标、背景资料、输入内容、约束条件、输出格式及参考示例。不同模型、接口和运行环境对这些信息的组织方式存在差异，因此不能将某一种提示词格式当作普遍适用的标准。

任务目标说明模型需要完成什么工作，输入信息提供需要处理的材料，约束条件限定可接受的行为和结果，输出格式帮助后续系统解析模型返回的内容。对于存在歧义的任务，还可以提供具有代表性的示例，说明预期结果及边界情况。

## 常见设计方法

直接指令适用于任务目标明确的场景。例如，从一段文本中抽取日期、金额和地点。少样本提示通过少量输入输出示例帮助模型理解任务形式，但示例的数量和选择会影响结果。

复杂任务可以分解为多个相对独立的步骤，使中间输出能够被检查。需要由程序消费的结果可以通过结构化输出机制限制字段、数据类型和格式。对于事实问答，还可以要求模型以给定资料为依据，在资料不足时说明缺失信息。

提示词长度并非越长越好。重复、相互冲突或不相关的指令可能造成理解偏差，也会增加上下文消耗。

## 在AI产品中的应用示例

假设需要设计一个客户咨询分类功能，输入是一段用户咨询，输出包括问题类型、优先级及需要补充的信息。仅要求模型判断咨询类型，可能导致类别名称不一致或遗漏重要条件。

更适合系统处理的设计可以先定义允许的分类集合，说明各类别的判定依据，再规定遇到多类别、信息不足或超出服务范围时的处理方法。系统还应对返回字段进行校验，避免未知类别进入后续业务流程。

这些示例属于说明性设计，并不代表已进行实际模型测试。

## 提示词优化与评测

提示词工程需要结合评测，而不宜只根据少数顺利完成的演示作出判断。可以建立覆盖常见任务、边界情况及异常输入的测试集，记录提示词版本、模型版本、运行参数和预期结果。

调整提示词后，应对比修改前后的分类正确性、任务完成率、格式有效性及处理成本。某项指标改善并不意味着所有任务同时得到改善，因此需要检查原有功能是否出现退化。

对于生成式任务，模型输出可能具有随机性。必要时可以对同一输入重复测试，并结合人工评价或规则检查形成更稳定的判断。

## 与上下文工程、模型微调的区别

提示词工程主要关注任务指令及相关输入的表达方式。上下文工程的范围还涉及运行时知识检索、会话状态、工具信息及历史内容的选择和组织。模型微调通过训练改变模型参数或附加可训练参数，使模型适应特定任务或行为。

这些方法可以结合使用。提示词优化无法弥补不存在的数据或权限，也不能保证模型输出符合全部业务规则。对高风险操作，应依靠权限控制、程序校验及必要的人工确认，而非仅依靠提示词约束。

相关词条：Prompt、Context Engineering、结构化输出、模型微调、Eval、提示词注入。

## 参考资料

- Machine Learning Glossary: Generative AI
- Effective context engineering for AI agents
