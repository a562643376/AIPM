---
id: article-gong-zuo-liu-workflow
type: article
slug: gong-zuo-liu-workflow
title: "工作流（Workflow）"
seo_title: "工作流（Workflow）"
description: "工作流（Workflow）是按照任务之间的顺序、依赖及业务条件组织多个处理环节的方法。"
keywords:
- "AI产品经理"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/052_工作流（Workflow）.md"
source_ids:
- source-yane-archive-gong-zuo-liu-workflow
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 工作流（Workflow）

工作流（Workflow）是按照任务之间的顺序、依赖及业务条件组织多个处理环节的方法。在人工智能应用中，工作流可以将数据读取、模型推理、知识检索、规则判断和人工审核等能力连接起来，使复杂业务任务具有明确的处理过程。

## 节点及连接关系
工作流通常包含输入、处理节点、连接关系、输出和执行控制。节点承担具体功能，例如解析文档或生成摘要，连接关系决定数据如何传递以及什么条件下进入下一阶段。常见结构包括顺序执行、条件分支、并行执行和循环处理。部分系统会引入等待外部事件或人工确认的节点，支持较长时间的业务过程。

## 工作流与智能体
工作流侧重预先设计任务组织方式，智能体侧重根据当前状态动态选择部分行动。二者可以组合使用：固定流程负责关键业务步骤，智能体节点负责理解自然语言或处理不确定信息。预设流程并不意味着每个节点的结果完全确定，模型节点仍可能生成错误内容，因此需要验证措施。

## 应用示例
以企业会议纪要处理为例，工作流可以先读取经授权的会议转写文本，按议题切分，再生成摘要和待办事项，最后由人员核对责任人及完成日期。若某一步失败，可以保留已完成阶段的结果，并进入错误处理分支，而不必重复执行全部步骤。该例仅为说明性流程，具体业务需要自行确定审核规则。

## 设计与运行管理
设计工作流时应明确节点输入输出、超时条件、失败处理及状态恢复方式。包含外部写入操作时，需考虑重复执行造成的影响，并设置必要的幂等控制。评价工作流不能只看是否运行结束，还要检查各阶段数据是否正确、是否符合任务目标以及总体耗时。工作流具有较强的可描述性和可测试性，但过于复杂的分支也会增加维护难度。对于执行路径难以提前确定的任务，可评估在限定环节使用动态决策能力。

**相关词条：** 人工智能智能体、智能体工作流、状态机、异步任务、人在回路。

## 参考资料

1. Microsoft Learn：工作流功能（中文）
2. Microsoft Learn：工作流编排（中文）
