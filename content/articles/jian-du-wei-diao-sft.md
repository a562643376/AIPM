---
id: article-jian-du-wei-diao-sft
type: article
slug: jian-du-wei-diao-sft
title: "监督微调（SFT）"
seo_title: "监督微调（SFT）"
description: "监督微调（Supervised Fine-Tuning，简称SFT）是使用带有目标输出或标签的样本，对已有模型进行进一步训练的方法。"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第一批30篇中文发布稿/独立文章/026_监督微调（SFT）.md"
source_ids:
- source-yane-archive-jian-du-wei-diao-sft
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 监督微调（SFT）

监督微调（Supervised Fine-Tuning，简称SFT）是使用带有目标输出或标签的样本，对已有模型进行进一步训练的方法。在大语言模型应用中，训练数据常由任务指令、输入内容和经过整理的目标回答组成。训练过程促使模型提高符合目标示范的输出概率。

## 基本学习机制
训练系统根据模型产生的预测与目标输出之间的差异计算损失，并通过优化算法更新可训练参数。对于生成式模型，训练目标常与目标词元序列有关。不同数据格式和实现可以对系统指令、用户输入及回答部分设置不同的损失计算方式，因此不能将所有训练样本都视为简单的问答文本。

## 示范数据的建设
高质量示范应体现明确的任务要求、合理的答案内容和需要遵守的约束。数据需要覆盖常见输入、边界情况和适当的拒绝或补充信息场景。重复模板、错误标签和与真实任务脱节的回答可能影响训练效果。若样本包含个人信息或企业内部文件，还应明确处理权限及保护要求。

## 示例：信息提取任务
假设团队希望模型从售后描述中提取商品编号、问题类型和补充说明。示范可以包含字段齐全、编号缺失及描述含糊等情况，并规定缺失字段采用统一表示。测试集合应包含训练中没有使用的记录，以检查模型在不同语言表达下能否遵循格式及保留原始信息。此例为训练设计示例。

## 与偏好优化及参数高效微调的关系
监督微调通过目标示范提供学习信号；直接偏好优化等方法则利用相对偏好信息调整模型。低秩适配属于参数更新方式，可以用于实施监督微调，也可以用于其他适配任务。训练目标和参数更新策略属于不同维度，不能相互混为一谈。

## 局限与评估
监督微调可能使模型适应特定任务，但不保证每次输出完全遵循格式，也可能影响原有能力。应分别观察任务正确性、异常处理及其他关键任务的回归表现。当输出必须满足严格字段或业务规则时，仍可结合结构化接口、规则检查及人工复核，避免将训练结果作为唯一保障。

**相关词条：** 模型微调、模型后训练、直接偏好优化、低秩适配。

## 参考资料

1. 大模型与机器学习教程：大模型后训练
2. 阿里云：训练集与评测集的创建与数据管理
