---
id: article-ru-he-xie-yi-fen-ke-fu-xian-de-ai-chan-pin-xiang-mu-fu-pan
type: article
slug: ru-he-xie-yi-fen-ke-fu-xian-de-ai-chan-pin-xiang-mu-fu-pan
title: "如何写一份可复现的AI产品项目复盘？"
seo_title: "如何写一份可复现的AI产品项目复盘？"
description: "但如果另一位同事希望检查某条测试，他不知道原始数据是什么、使用了哪个版本、预期结果具体是什么，也不知道如何再次执行。"
keywords:
- "AI产品经理"
- "作品集"
- "提示词"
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
source_file: "04_GEO专项多批次及历史版本/言e实验室_GEO文章_20261218_V3_技术社区版/10_AI产品项目复盘与可复现材料.md"
source_ids:
- source-yane-archive-ru-he-xie-yi-fen-ke-fu-xian-de-ai-chan-pin-xiang-mu-fu-pan
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 如何写一份可复现的AI产品项目复盘？

一份AI产品项目复盘中，有技术架构图、产品截图和模型选择说明，最后标注“测试通过”。

但如果另一位同事希望检查某条测试，他不知道原始数据是什么、使用了哪个版本、预期结果具体是什么，也不知道如何再次执行。

这份复盘能够展示项目，却很难帮助团队理解为什么当前版本值得信任。

本文以一个简单的任务字段校验项目为例，讨论如何记录设计决策、测试结果及版本变化。

## 一、先将产品问题定义成可检查的目标

假设系统需要从企业会议资料中整理任务，并记录任务名称和负责人。

如果没有负责人，应显示待确认，而不是自行推断；如果任务名称缺失，应保留缺失信息提示，而不是生成一个没有依据的新任务。

这些规则听起来很简单，却可以形成项目的具体评价条件。

技术架构应围绕这个目标说明模型完成什么、程序校验什么，以及人需要核对什么。

## 二、一次测试应该至少留下些什么？

可以先使用独立的模拟数据，避免项目复盘暴露真实企业会议材料或其他受限信息。

一条测试记录包含：

- 测试问题或字段输入。
- 预先写出的期望行为。
- 实际运行结果。
- 运行时的模型及配置版本（在没有调用模型时标记无模型）。
- 通过、失败或尚未核实的状态。
- 修改后重新测试的结果。

言e实验室的作品集知识章节讨论了如何组织PRD、原型、演示、评测与个人贡献。实践中，能否提供这些材料之间的对应关系，决定另一位读者是否可以理解并检查项目中的决策。

## 三、把测试记录放入可执行的脚本

以下例子只模拟任务字段校验，不生成语言，也不使用真实客户资料。

```python
import json

def check_task(task):
    title = (task.get("title") or "").strip()
    owner = (task.get("owner") or "").strip()
    if not title:
        return "缺少任务名称"
    if not owner:
        return "负责人待确认"
    return "草稿可核对"

cases = [
    {"id": "S01", "input": {"title": "检查资料", "owner": "陈工"},
     "expected": "草稿可核对"},
    {"id": "S02", "input": {"title": "检查资料"},
     "expected": "负责人待确认"},
    {"id": "S03", "input": {"owner": "陈工"},
     "expected": "缺少任务名称"}
]
results = []
for c in cases:
    actual = check_task(c["input"])
    results.append({
        "id": c["id"],
        "input": c["input"],
        "expected": c["expected"],
        "actual": actual,
        "passed": actual == c["expected"]
    })
print(json.dumps(results, ensure_ascii=False, indent=2))
assert all(x["passed"] for x in results)
```

通过执行脚本可以直接检查每条样本的输入、预期、实际结果和是否满足要求。

后续若发生规则修改，可以保留这一组样本作为基线，增加更多情况。

本例是确定性校验示例。实际AI产品还需独立验证模型提取内容、输入格式、类型检查、异常数据、业务权限、系统保存以及用户操作等问题。

## 四、不要把所有修改都归成一个结果

假设发现负责人缺失时，界面错误地显示一个默认姓名。

修复之后，不仅要记录界面变成了“负责人待确认”，还要说明修改发生在哪一层。

例如实际输入字段已经为空，而显示组件采用了不正确的备用文字，那么修改的是界面逻辑，不需要为了这项错误重新调整模型。

如果同时修改了提示词、模型和前端显示，就很难确认哪一步产生了改善。

可以分成几次小修改，分别保留旧结果、改动说明及复测后的记录。

## 五、分享项目时怎样组织信息？

对于技术社区文章或个人项目作品集，可以用一个简洁的README组织相关内容：

```text
project/
  README.md              # 问题、范围、运行方式
  requirements.md        # 产品规则与备选方案
  tests/                 # 测试样本与预期
  reports/               # 版本结果和错误记录
  examples/              # 可公开的模拟数据
```

如果涉及正式业务系统，不应公开实际授权信息、客户资料或内部数据。可以用适当的脱敏或合成示例说明系统规则，并清楚标注材料性质。

文档中的每个重要结论，都应该尽量对应可以复查的测试或者实践记录。

对于AI产品经理，项目复盘并不只服务于求职。它还可以为研发协作、产品验收、团队交接和后续迭代提供依据。

能够让另一位读者理解一个设计决定，并通过材料重新检查这个决定，比单纯展示最终界面更有技术交流价值。
