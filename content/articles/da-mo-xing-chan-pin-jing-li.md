---
id: article-da-mo-xing-chan-pin-jing-li
type: article
slug: da-mo-xing-chan-pin-jing-li
title: "大模型产品经理"
seo_title: "大模型产品经理"
description: "大模型产品经理是围绕大规模人工智能模型及其相关能力开展产品管理的职业角色。"
keywords:
- "AI产品经理"
category: career
subcategory: job-search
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
source_file: "03_AI产品经理百科/AI产品经理百科_第一批30篇中文发布稿/独立文章/005_大模型产品经理.md"
source_ids:
- source-yane-archive-da-mo-xing-chan-pin-jing-li
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 大模型产品经理

大模型产品经理是围绕大规模人工智能模型及其相关能力开展产品管理的职业角色。其工作对象可能是模型服务、模型能力组件或基于大模型的应用功能。企业对这一名称的使用方式并不完全一致，因此需要结合产品服务对象和岗位职责理解。

## 主要工作对象
当岗位偏向模型服务时，产品经理需要关注用户可获得的能力、输入输出形式、接口约定、使用限制及服务质量。若岗位偏向模型应用，则还要分析具体用户任务与交互方式。模型能力的选择并不只依赖参数量，还涉及数据类型、任务表现、推理延迟以及部署条件。

## 模型评测与版本管理
模型版本变化可能改善部分任务，同时使其他任务表现下降。产品团队应当建立有代表性的评测集合，记录模型版本、测试条件和评价口径，并对关键场景进行回归检查。对于开放式回答，还应区分内容正确性、格式遵循、信息依据和风险行为，不宜用一个综合分数解释所有问题。

## 模型能力与产品方案
同一个模型可以服务于多个不同场景。产品经理需要与工程人员讨论哪些需求由模型直接处理，哪些依赖检索、规则或工具调用。若某任务只需稳定提取固定字段，可能无需引入更复杂的模型；如果任务涉及长文档理解，则应评估实际上下文使用能力和响应成本。

## 示例：文档理解能力
假设团队计划提供文档信息提取服务。产品经理可以明确支持的文件类型、输出字段、空字段处理方式和失败提示，再与研发人员设计测试样本。对难以读取的扫描件，应明确返回失败还是调用辅助识别能力。验收时比较不同版本的字段正确性和处理时间，并记录条件差异。此例为说明性场景。

## 岗位分工
算法工程师一般承担模型研究、训练或优化中的专业技术任务，研发工程师负责服务与系统实现。大模型产品经理更多关注能力需求、服务使用方式和效果验收，具体分工由团队决定。理解训练方法有助于沟通，但岗位名称不意味着必须独立完成模型训练。

**相关词条：** 大语言模型、模型微调、模型推理、人工智能评测。

## 参考资料

1. 腾讯云开发者社区：AI产品经理、大模型产品经理、数据产品经理，有什么区别？
2. AI-PM Wiki：AI产品经理
