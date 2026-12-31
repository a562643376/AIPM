---
id: article-ling-yang-ben-xue-xi-zero-shot-learning
type: article
slug: ling-yang-ben-xue-xi-zero-shot-learning
title: "零样本学习（Zero-Shot Learning）"
seo_title: "零样本学习（Zero-Shot Learning）"
description: "零样本学习（Zero-Shot Learning）是指模型在没有获得目标任务特定训练示例的条件下，尝试完成相应任务或识别新类别的一类机器学习方法。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/046_零样本学习（Zero-Shot Learning）.md"
source_ids:
- source-yane-archive-ling-yang-ben-xue-xi-zero-shot-learning
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 零样本学习（Zero-Shot Learning）

零样本学习（Zero-Shot Learning）是指模型在没有获得目标任务特定训练示例的条件下，尝试完成相应任务或识别新类别的一类机器学习方法。在生成式人工智能应用中，零样本提示常指在当前输入中只给出任务指令及必要信息，不提供用于演示任务的输入输出示例。广义零样本学习与大模型提示实践的定义范围有所不同。

## 基本原理
预训练模型通过大量数据获得语言理解及表示能力，并可能经过指令训练等阶段。在面对新的任务描述时，模型可以利用已有能力处理输入。例如根据文字说明判断反馈属于何种类型，即使当前请求未提供示范案例。零样本不意味着模型在历史训练中完全没有接触相关概念，而是强调当前任务不依赖特定的示例条件。

## 与少样本提示的区别
少样本提示会提供若干任务演示，以帮助模型理解标签、格式或特殊处理规则；零样本提示则主要通过任务说明表达要求。简单摘要、翻译及明确的分类任务可以先尝试零样本方案。对于高度专业的标签、复杂格式或业务特有规则，补充示例可能更有帮助，但需要通过测试确定。

## 应用示例
某内容管理系统需要判断用户反馈是否包含功能建议。可以直接向模型说明：只有提出新增或调整产品功能的意见才属于功能建议，普通咨询和故障反馈不属于该类。模型随后处理一条新输入。若它将故障描述误认为功能建议，团队可以补充分类边界或改用少样本提示。此例仅说明方法选择过程。

## 效果评价与局限
零样本能力会受到模型训练范围、任务难度、语言表达和专业知识的影响。没有示例并不代表可以省略业务规则、必要上下文或质量评估。应准备典型输入、边界问题和无法判断的样本，测试分类正确性、格式符合率及不确定情况处理能力。对于高风险业务，应由程序或人员核验输出。零样本提示的优势在于初期配置较简单、便于快速建立基线，但不能被理解为模型能够无需数据或经验就可靠处理任意新任务。

**相关词条：** 少样本学习、提示词、提示词工程、模型预训练、模型评测。

## 参考资料

1. Google机器学习术语表：生成式AI（中文）
2. 阿里云：提示词工程指南
