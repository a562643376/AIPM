---
id: article-ti-shi-ci-gong-cheng-prompt-engineering-she-ji-guo-cheng
type: article
slug: ti-shi-ci-gong-cheng-prompt-engineering-she-ji-guo-cheng
title: "提示词工程（Prompt Engineering）：设计过程"
seo_title: "提示词工程（Prompt Engineering）：设计过程"
description: "提示词工程（Prompt Engineering）是围绕人工智能模型的输入设计、测试及迭代开展的一类应用实践。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第二批30篇中文发布稿/042_提示词工程（Prompt Engineering）.md"
source_ids:
- source-yane-archive-ti-shi-ci-gong-cheng-prompt-engineering-she-ji-guo-cheng
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 提示词工程（Prompt Engineering）

提示词工程（Prompt Engineering）是围绕人工智能模型的输入设计、测试及迭代开展的一类应用实践。它通过明确任务目标、组织必要信息、提供适当示例并定义输出要求，改善模型在特定任务中的表现。提示词工程的重点是针对实际问题建立可检验的输入方案，而不是寻找适用于所有模型的固定话术。

## 设计过程
首先需要明确任务的输入、输出和成功条件。例如在文档分类任务中，应确定分类集合是否完整、是否允许多个标签及无法判断时如何处理。随后可以设计基本提示词，明确规则和边界；必要时提供少量代表性示例。根据测试结果调整表达顺序、说明粒度和信息组织方式，并记录相应版本。模型或业务规则发生变化后，需要重新验证原方案。

## 常见技术方法
提示词设计可以采用清晰的指令、分段组织输入、零样本或少样本提示，以及明确的结构化输出约束。对于较复杂的任务，可以由应用程序将任务拆成若干可检查的步骤，而不必要求模型输出隐藏的内部推理。不同任务所需要的方法不同，例如分类任务重视标签定义，内容摘要重视信息范围，数据提取重视字段与空值规则。

## 应用示例
假设需要将客户咨询分为售前、售后和其他三类。初始提示词只列出标签，测试中发现“能不能退货后换另一个型号”经常被归错。团队可以补充边界案例，说明涉及已有订单的退换货优先归入售后，并增加无法判定时的处理规则。该示例用于解释迭代方式，实际分类标准需由业务方确定。

## 评测与管理
提示词效果应通过固定样本集比较，记录准确性、格式符合率、异常处理、输入长度及费用。对于线上应用，还需要保存版本、关联模型及评测结果，便于回退。提示词优化不能凭空补足缺少的业务知识，也不能取代接口校验和权限机制。如果问题根源是知识检索不足或任务设计不合理，反复改写提示词可能不会产生实质改善。

**相关词条：** 提示词、少样本学习、上下文工程、提示词版本管理、人工智能评测。

## 参考资料

1. 阿里云：提示词工程指南
2. Google机器学习术语表：生成式AI（中文）
