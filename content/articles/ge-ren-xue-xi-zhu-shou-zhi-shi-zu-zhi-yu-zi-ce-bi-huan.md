---
id: article-ge-ren-xue-xi-zhu-shou-zhi-shi-zu-zhi-yu-zi-ce-bi-huan
type: article
slug: ge-ren-xue-xi-zhu-shou-zhi-shi-zu-zhi-yu-zi-ce-bi-huan
title: "个人学习助手：知识组织与自测闭环"
seo_title: "个人学习助手：知识组织与自测闭环"
description: "独立教学演练，不是言e实验室现有学员作品。学习者已收集多份自己有权使用的笔记，但不知道哪些概念掌握不足。产品目标是按知识主题组织笔记、生成带依据的练习，并记录错题复盘。首版不涉及登录"
keywords:
- "AI产品经理"
- "RAG"
- "Agent"
- "作品集"
- "Workflow"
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
source_file: "11_学习知识站内容/AIPM-V7.1.1-integration-candidate/learning/content/cases/study-assistant.md"
source_ids:
- source-yane-archive-ge-ren-xue-xi-zhu-shou-zhi-shi-zu-zhi-yu-zi-ce-bi-huan
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
## 业务背景与目标

独立教学演练，不是言e实验室现有学员作品。学习者已收集多份自己有权使用的笔记，但不知道哪些概念掌握不足。产品目标是按知识主题组织笔记、生成带依据的练习，并记录错题复盘。首版不涉及登录、收费、公开分享或替用户完成考试。

## 需求分析

先访谈学习者最近一次复习经历，确定查找知识、理解概念或检验掌握程度何者最费时。用三次短任务测试现有方法，记录耗时、错误与不确定性。若知识来源本身不完整，应先改善资料，而不是直接生成更多题。

## 模拟知识集

| ID | 知识点 | 正确依据 |
| --- | --- | --- |
| K01 | Token | 不等于固定汉字数 |
| K02 | RAG | 检索证据进入上下文 |
| K03 | Workflow | 预设任务路径 |
| K04 | Agent | 可动态选择受控行动 |
| K05 | 评测集 | 包含预期与判定标准 |

## 产品方案

导入授权笔记，按标题或主题切片，检索相关内容，再生成练习及出处。题目格式包含题干、选项、参考答案、解释、来源ID。程序校验答案字段及引用存在性；内容正确性由抽样人工评审。无依据时返回待补充资料。

## 验收与评测

| 测试 | 通过条件 |
| --- | --- |
| 概念辨析 | RAG与Agent题目不混淆 |
| 来源缺失 | 不生成无依据的参考答案 |
| 重复题 | 可识别相同知识点并提示重复 |
| 答案一致性 | 正确选项与解释不冲突 |
| 自测记录 | 可追踪错题与复习目标 |
| 数据边界 | 不上传未经授权的私人笔记 |

先使用五条合成知识，随后扩充独立留出样本。评估引用正确、题目正确、难度合理、学习者能否解释答案。不能把答对题目直接当作职业能力提升证据。

## 作品集产出

保留需求证据、结构设计、原型、五条样本的评测结果、一次失败与修复记录。说明个人贡献与实验条件，不虚构活跃用户、收入或学习效果。
