---
id: article-duo-zhi-neng-ti-multi-agent
type: article
slug: duo-zhi-neng-ti-multi-agent
title: "多智能体（Multi-Agent）"
seo_title: "多智能体（Multi-Agent）"
description: "多智能体（Multi-Agent）是由多个能够承担任务或参与决策的智能体组成的人工智能系统。"
keywords:
- "AI产品经理"
- "Agent"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/053_多智能体（Multi-Agent）.md"
source_ids:
- source-yane-archive-duo-zhi-neng-ti-multi-agent
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 多智能体（Multi-Agent）

多智能体（Multi-Agent）是由多个能够承担任务或参与决策的智能体组成的人工智能系统。各智能体可以具有不同职责、知识范围或工具权限，并通过信息传递及协调机制共同处理问题。在大语言模型应用中，多智能体通常用于分工、并行处理及交叉检查等场景。

## 常见协作结构
多个智能体可以按照固定顺序依次处理任务，也可以在条件允许时并行执行。部分系统设置协调智能体或调度程序，将任务分配给具有不同能力的成员，再整合各自结果。还有一些设计允许智能体根据任务状态相互移交处理权。协作结构应当明确谁负责最终结果，以及出现冲突时如何处理。

## 与单智能体的区别
单智能体可以使用多种工具完成复杂工作，不一定需要引入多个独立角色。多智能体通过职责划分降低单个角色需要承担的信息量，有时也便于独立检查，但可能增加通信成本、模型调用次数和状态管理难度。仅将同一个提示词拆成多个名称相异的角色，并不能证明系统具备更好的质量。

## 应用示例
假设一个企业资料分析系统需要生成项目研究报告，可以由资料检索智能体收集授权信息，分析智能体整理关键指标，再由检查智能体核对引用与原始数据。最终报告仍需通过统一的质量规则。若检查环节发现资料缺失，可以退回相应任务，而不能通过相互重复确认把没有依据的结论视为事实。此例不代表实际部署成果。

## 评测与风险管理
多智能体系统应评价整体任务成功率、各角色贡献、信息传递完整性、冲突解决情况及运行费用。多个模型可能产生相同错误，因此相互认可不等于独立证据。设计时需要明确消息结构、共享状态范围、执行权限和终止条件。对于可以由一个模型或固定流程可靠完成的任务，应先建立简单方案，再通过对照测试判断增加智能体是否带来可衡量收益。

**相关词条：** 人工智能智能体、智能体编排、智能体任务规划、工作流、人工智能评测。

## 参考资料

1. Microsoft Learn：工作流编排（中文）
2. Google Cloud：智能体AI系统设计模式（中文）
