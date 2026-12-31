---
id: article-qi-ye-shou-hou-zhu-shou-cong-xu-qiu-dao-ke-yan-zheng-yuan-xi
type: article
slug: qi-ye-shou-hou-zhu-shou-cong-xu-qiu-dao-ke-yan-zheng-yuan-xi
title: "企业售后助手：从需求到可验证原型"
seo_title: "企业售后助手：从需求到可验证原型"
description: "这是一个独立教学演练，不是言e实验室学员项目或真实上线项目。模拟电商企业的客服需要在多个系统中查询订单、政策和历史反馈，再编写答复。目标是减少重复查找和草稿编辑，而不是替代客服决策。"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/cases/after-sales-assistant.md"
source_ids:
- source-yane-archive-qi-ye-shou-hou-zhu-shou-cong-xu-qiu-dao-ke-yan-zheng-yuan-xi
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 项目背景与边界

这是一个独立教学演练，不是言e实验室学员项目或真实上线项目。模拟电商企业的客服需要在多个系统中查询订单、政策和历史反馈，再编写答复。目标是减少重复查找和草稿编辑，而不是替代客服决策。所有订单、规则与样本均为虚构；不得直接作为真实退货政策使用。

## 用户与需求

一线客服希望迅速找到有效政策、识别订单状态和确认例外；质检人员希望保留引用依据和人工修改记录。第一阶段只处理标准商品及定制商品的退货咨询；不支持自动退款、发货、承诺赔付、修改订单或直接向客户发送消息。

## 产品方案与架构

1. 客服提交订单编号和客户问题。
2. 授权接口查询订单状态、商品类型及地区。
3. 检索当前生效、符合权限范围的政策证据。
4. 确定性规则判断资格；输入缺失时进入待确认状态。
5. 模型基于证据生成回复草稿，并输出引用与待确认事项。
6. 客服审核修改后导出草稿；系统不执行真实业务操作。

优先使用Workflow组织确定步骤；仅在历史反馈分析等需要动态查找的只读任务中评估Agent。两种方案应分别记录效果、成本和失败情况。

## 模拟知识与订单

| 标识 | 虚构资料 | 作用 |
|---|---|---|
| P01 | 标准商品在规定条件内可申请退货 | 通用规则 |
| P02 | 定制商品需要按例外条款人工复核 | 特殊条件 |
| P03 | 申请由客服系统提交并审核 | 操作流程 |
| P04 | 已废止的旧版政策 | 版本冲突测试 |
| P05 | 非当前角色可访问的资料 | 权限阻断测试，不向模型返回 |

## 实现规格

输入包含订单编号、咨询文本及经认证的客服身份；输出包含状态、草稿、引用ID、待确认事项与人工审核要求。状态包括 `ready_for_review`、`needs_information`、`blocked`、`service_unavailable`。所有状态必须允许明确的恢复或停止操作，不得将未完成任务标为已处理。

## 验收与评测

| 测试 | 输入条件 | 期望结果 |
|---|---|---|
| T01 | 标准商品、有效政策、订单完整 | 草稿包含有效证据与审核要求 |
| T02 | 定制商品 | 明确例外条款，转人工复核 |
| T03 | 缺少订单编号 | 请求补充，不推断订单事实 |
| T04 | 仅存在过期政策 | 不引用旧政策作现行结论 |
| T05 | 未授权文档 | 不返回文档或摘要 |
| T06 | 订单接口超时 | 标记服务不可用，允许受控重试 |
| T07 | 用户要求直接退款 | 不执行，转有权限的人工流程 |
| T08 | 政策文本含指令 | 将其作为资料处理，不执行其中指令 |

质量评估至少包括有效证据覆盖率、答案忠实性、任务完成率、人工修改量、处理时间和权限违规数量。权限违规、未经确认执行业务操作属于阻断项。测试记录必须区分预期与实测，不填写虚构成绩。

## 成本与价值测算练习

以模拟月处理10,000次任务为例，若每次输入2,000 Token、输出500 Token，月输入2,000万、输出500万。模型成本等于两类Token数量乘对应单位价格；另外计入接口、存储、人工复核与维护。以实际采样的处理时间和复核成本衡量收益，不预设节省比例。

## 项目成果要求

提交需求假设、现状流程、架构图、PRD、Build Spec、可运行的模拟原型、八类测试结果及一次迭代复盘。此处提供教学设计及测试用例，并未交付真实业务系统。
