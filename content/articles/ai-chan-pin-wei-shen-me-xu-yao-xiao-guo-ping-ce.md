---
id: article-ai-chan-pin-wei-shen-me-xu-yao-xiao-guo-ping-ce
type: article
slug: ai-chan-pin-wei-shen-me-xu-yao-xiao-guo-ping-ce
title: "AI产品为什么需要效果评测"
seo_title: "AI产品为什么需要效果评测"
description: "AI产品评测同时覆盖组件和端到端任务。检索可计算精确率与召回率，生成看事实、依据和完整性，Agent看任务成功、权限和失败恢复，业务看人工成本和用户效果。指标需定义分母，样本需代表真"
keywords:
- "AI产品经理"
- "Agent"
- "产品评测"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/lessons/154.md"
source_ids:
- source-yane-archive-ai-chan-pin-wei-shen-me-xu-yao-xiao-guo-ping-ce
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 学习目标

将AI质量转化为可观察的测试证据。

## 从产品问题出发

演示只使用三个成功问题，试点却出现大量政策例外。

## 核心原理与产品判断

AI产品评测同时覆盖组件和端到端任务。检索可计算精确率与召回率，生成看事实、依据和完整性，Agent看任务成功、权限和失败恢复，业务看人工成本和用户效果。指标需定义分母，样本需代表真实任务。

## 动手练习

设计正常、边界、异常三组售后样本，列出通过标准。

**参考答案：** 正常输出依据，例外处理正确，缺失时拒绝猜测；高风险错误单独记录。



## 验收与复盘

比较版本时固定样本、评判规则和配置，报告失败类型而非只报均值。

## 评测要与用户任务对应

对一个客服分类器，教学样本100条中相关正例10条，系统返回8条相关和2条无关，遗漏2条相关，88条无关未返回。精确率8/10=80%，召回率8/10=80%，准确率96/100=96%。如果什么都不返回，准确率仍可达90%，但召回率为0，无法满足任务目标。

生成式产品还应检查事实、证据、任务完成、规则遵循与用户修改成本。分类指标不能直接替代生成质量。对高风险动作单独设置禁止项及人工检查。

评测要固定输入、版本及评分口径，记录错误案例。修改模型或提示词后，在同一组冻结测试样本上比较，并使用新增样本防止只针对测试集优化。

## 实践任务与交付证据

操作评测实验，将FN提高、FP减少，观察指标如何变化；说明漏报与误报的业务成本。

**自查标准：** 提交可检查的记录，注明输入条件、判断依据、预期结果及尚未解决的问题。

## 场景判断题

**问题：** 系统在1000条样本中只有10个重要问题，总是返回无问题仍达99%准确率，能上线吗？

**参考答案：** 不能仅凭准确率判断。重要问题召回为0；需根据漏报成本检查正例召回、精确率及业务兜底，保留重要失败案例。阈值取舍由实际业务风险决定。

**本节产出：** 混淆矩阵及漏报、误报的风险说明。

## 延伸阅读

- 资料 1
- 资料 2

### 专业参考补充

- 参考 1
