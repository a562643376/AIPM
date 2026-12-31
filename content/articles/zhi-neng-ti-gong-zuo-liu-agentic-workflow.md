---
id: article-zhi-neng-ti-gong-zuo-liu-agentic-workflow
type: article
slug: zhi-neng-ti-gong-zuo-liu-agentic-workflow
title: "智能体工作流（Agentic Workflow）"
seo_title: "智能体工作流（Agentic Workflow）"
description: "智能体工作流（Agentic Workflow）是在任务流程中引入智能体式判断、工具调用及反馈调整的一类人工智能应用设计方式。"
keywords:
- "AI产品经理"
- "Agent"
- "Workflow"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/055_智能体工作流（Agentic Workflow）.md"
source_ids:
- source-yane-archive-zhi-neng-ti-gong-zuo-liu-agentic-workflow
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 智能体工作流（Agentic Workflow）

智能体工作流（Agentic Workflow）是在任务流程中引入智能体式判断、工具调用及反馈调整的一类人工智能应用设计方式。它结合工作流的组织能力与智能体的动态决策能力，使部分处理路径可以根据任务条件及执行结果发生变化。该术语尚无统一的架构定义。

## 结构与执行方式
智能体工作流可以由固定业务节点、模型判断节点、工具调用节点、状态记录及人工审核组成。固定节点处理明确的规则与接口，模型判断节点可在限定选项中选择后续步骤。例如在资料不足时决定是否补充查询，或根据文档类型选择处理工具。应用程序负责限制允许的分支及执行次数，并记录各阶段产生的结果。

## 与普通工作流的关系
普通工作流可以包含人工智能生成节点，其执行顺序也可以依据明确条件变化。智能体工作流进一步允许模型参与部分任务路径的选择，并依据工具反馈重新组织行动。两者之间并不存在完全固定的边界。部分系统将单个智能体置于固定流程中，另一些系统则使用协调机制管理多个智能体。

## 应用示例
假设企业需要处理不同类型的业务咨询。固定入口首先确认用户身份及可访问范围，随后智能体判断问题属于制度查询还是业务记录查询，分别调用对应工具。若取得的信息不足，系统可以在有限次数内补充查询。对于需要修改业务记录的请求，应进入单独的授权和审核环节。此例用于说明固定控制与动态判断的组合方式。

## 设计与评测
智能体工作流需要明确动态判断的范围、状态传递格式、异常分支、资源预算及终止条件。测试时可比较固定流程与智能体方案在常见问题、复杂问题和异常输入上的任务成功率、耗时与费用。增加动态节点可能提高灵活性，也可能导致结果难以复现和调试。对于关键业务步骤，应保留可检查的决策依据及操作记录。只有实际测试证明动态判断有价值，才有必要增加系统复杂度。

**相关词条：** 工作流、人工智能智能体、智能体编排、任务规划、人在回路。

## 参考资料

1. Google Cloud：智能体AI系统设计模式（中文）
2. Microsoft Learn：工作流功能（中文）
