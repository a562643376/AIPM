---
id: article-ren-zai-hui-lu-human-in-the-loop
type: article
slug: ren-zai-hui-lu-human-in-the-loop
title: "人在回路（Human-in-the-Loop）"
seo_title: "人在回路（Human-in-the-Loop）"
description: "人在回路（Human-in-the-Loop，简称HITL）是指在人工智能系统的训练、评估或任务执行过程中，将人的判断、反馈或确认纳入处理环节的一类设计方式。"
keywords:
- "AI产品经理"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/060_人在回路（Human-in-the-Loop）.md"
source_ids:
- source-yane-archive-ren-zai-hui-lu-human-in-the-loop
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 人在回路（Human-in-the-Loop）

人在回路（Human-in-the-Loop，简称HITL）是指在人工智能系统的训练、评估或任务执行过程中，将人的判断、反馈或确认纳入处理环节的一类设计方式。在智能体和业务自动化应用中，该概念通常体现为人员在关键步骤进行审核、提供信息或决定是否继续执行。

## 常见参与方式
人工参与可以出现在任务开始之前、执行过程中及结果产生之后。例如人员提供任务条件、核对模型提取的数据、审批外部操作或纠正错误结果。不同场景下人的角色不同：有时负责补充信息，有时具有批准权，有时负责质量评估。设计时应明确人员是否能够拒绝、修改或终止任务。

## 与人工审核的关系
人工审核是人在回路的一种常见实现，但人在回路还可以包含标注反馈、交互式指导及任务协作。并非所有人工参与都需要实时发生。部分工作流可以暂停等待审核，再根据结果继续执行；另一些系统则通过抽样检查发现问题并改进后续版本。具体机制需要结合业务风险及责任要求。

## 应用示例
某企业采购辅助系统可以根据授权资料生成采购申请草稿，并检查必填字段。在提交申请之前，负责人员查看商品、数量、供应商和金额，确认是否符合预算及制度要求。若发现信息错误，人员可以退回修改。系统应记录审核结果，并避免在尚未取得授权时自动执行采购。此例仅用于说明审批设计。

## 运行及评价要求
人在回路需要明确触发条件、审核界面、责任人、等待状态、超时处理以及相关记录。人员应能够查看判断所需的依据，而不仅仅看到模型的结论。评测时可关注审核发现的错误类型、处理时长、人工负担和未审核操作是否受到阻止。人为确认也可能受到信息不足或自动化偏见影响，不能作为所有风险的唯一控制措施。合理设计应将人工判断与权限管理、业务规则及自动验证结合，使人工参与集中在确有必要的环节。

**相关词条：** 人工智能智能体、工作流、智能体编排、AI安全约束、人工评测。

## 参考资料

1. Microsoft Learn：工作流功能（中文）
2. Google Cloud：智能体AI系统设计模式（中文）
