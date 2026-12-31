---
id: article-ke-hu-fan-kui-fen-xi-cong-gong-dan-dao-ke-zhui-su-xu-qiu
type: article
slug: ke-hu-fan-kui-fen-xi-cong-gong-dan-dao-ke-zhui-su-xu-qiu
title: "客户反馈分析：从工单到可追溯需求"
seo_title: "客户反馈分析：从工单到可追溯需求"
description: "独立教学演练，数据均为虚构。产品团队每周收到不同渠道的反馈，需要将原始描述归类为候选需求，并保留每条结论的证据。第一版不自动创建研发任务、不自动决定迭代优先级。"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/cases/feedback-insights.md"
source_ids:
- source-yane-archive-ke-hu-fan-kui-fen-xi-cong-gong-dan-dao-ke-zhui-su-xu-qiu
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 业务背景与目标

独立教学演练，数据均为虚构。产品团队每周收到不同渠道的反馈，需要将原始描述归类为候选需求，并保留每条结论的证据。第一版不自动创建研发任务、不自动决定迭代优先级。

## 输入样本与预期

| 工单 | 反馈 | 预期类别 |
| --- | --- | --- |
| F01 | 更新后找不到下载入口 | 导航 |
| F02 | 下载按钮点击没有响应 | 功能故障 |
| F03 | 希望下载支持CSV | 功能建议 |
| F04 | 下载按钮点击没有响应 | 功能故障 |
| F05 | 未说明设备或版本，称页面打不开 | 待确认 |
| F06 | 查询他人订单内容 | 权限异常 |

F02与F04可以归入相同类别，但不能因此认定是同一个用户或同一根因。F06不能继续获取越权数据。

## 产品方案

先建立固定Workflow：读取授权数据、清洗、分类、保留原文ID、汇总、人工复核。需要追查版本或跨工单关系时，再评估只读Agent。分类规则独立维护，结果必须能回溯到工单ID；无证据的影响范围不得自动补齐。

## 实现规格

输入为合成工单与允许的类别；输出为类别、证据ID、摘要、待确认字段。解析失败单独标注，不覆盖原文。人工修订保留原始输出与修改记录。限制每次处理规模，并为超时提供重新执行入口。

## 验收与评测

| 测试 | 通过条件 |
| --- | --- |
| 正常分类 | F01、F02、F03类别与预期一致 |
| 重复反馈 | F02、F04均保留证据，不虚增独立用户数 |
| 信息缺失 | F05标记待确认，不推断版本 |
| 权限异常 | F06停止外部查询 |
| 证据引用 | 摘要引用均存在且有权限 |
| 人工复核 | 修改结果保留版本与理由 |

测量人工基线和辅助后的完整处理耗时；区分审核成本与模型调用成本。样本只有六条，不能用该实验推断商业环境准确率。

## 交付任务

输出一份需求说明、流程图、数据结构、分类测试记录以及可演示的只读工作台。复盘哪些错误需要调整规则，哪些需要补齐数据，哪些需要人工判断。
