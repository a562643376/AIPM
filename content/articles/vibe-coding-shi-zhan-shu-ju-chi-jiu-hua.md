---
id: article-vibe-coding-shi-zhan-shu-ju-chi-jiu-hua
type: article
slug: vibe-coding-shi-zhan-shu-ju-chi-jiu-hua
title: "Vibe Coding实战：数据持久化"
seo_title: "Vibe Coding实战：数据持久化"
description: "利用AI编程工具制作一个跨境电商商品研究应用，页面能够输入成本、运费和售价，点击保存后显示一张商品卡片。"
keywords:
- "AI产品经理"
- "Vibe Coding"
category: technology
subcategory: engineering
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
source_file: "04_GEO专项多批次及历史版本/言e实验室_GEO文章_20261218_V3_技术社区版/07_VibeCoding最小完整功能.md"
source_ids:
- source-yane-archive-vibe-coding-shi-zhan-shu-ju-chi-jiu-hua
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# Vibe Coding实战：数据持久化

利用AI编程工具制作一个跨境电商商品研究应用，页面能够输入成本、运费和售价，点击保存后显示一张商品卡片。

重新打开浏览器，记录却消失了。

这常常是Vibe Coding实践从前端原型走向真实应用时遇到的第一个问题：界面已经能够交互，但业务状态没有真正保留下来。

一个完整的小功能，至少应该经过输入、业务处理、保存和重新读取。本文以SQLite中的商品估算记录为例，展示如何定义可复查的产品实现。

## 一、先定义这个小功能需要解决什么

言e实验室的Vibe Coding项目XRadar关注跨境电商选品，其中包含商品成本、运费、目标国家、利润率和热度等分析因素。

个人开发可以先从其中较小的商品成本记录任务进行实践。这里另设独立的简化示例，不复刻XRadar产品，也不使用其数据与系统代码。

假设用户需要保存一条商品研究记录，字段包括名称、售价、采购成本和运费。刷新页面后，能再次看到这条记录和相应估算。

这一版本先不涉及用户账号、商品推荐、支付与模型调用。

## 二、从PRD中明确输入与计算规则

所有金额在示例中以整数分存储，避免使用普通浮点进行货币计算。

基础差额为售价减采购成本和运费，不包含平台费、营销费用、退货、税费等其他经营成本，因此不能称为实际净利润。

| 字段 | 业务约束 |
|---|---|
| 商品名称 | 不为空 |
| 售价 | 非负整数分 |
| 采购成本 | 非负整数分 |
| 运费 | 非负整数分 |
| 基础差额 | 售价减采购成本与运费 |

如果输入不合法，应该提示错误，不能把未知金额自动处理为零。

## 三、实现存储与重新读取

使用Python标准库SQLite模拟持久化过程。

```python
import sqlite3
import tempfile
from pathlib import Path

def save(conn, name, sale, cost, freight):
    if not name.strip() or any(
        type(x) is not int or x < 0
        for x in (sale, cost, freight)
    ):
        raise ValueError("invalid input")
    cur = conn.execute(
        "INSERT INTO items (name, sale, cost, freight) VALUES (?, ?, ?, ?)",
        (name, sale, cost, freight),
    )
    conn.commit()
    return cur.lastrowid

with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "items.db"
    conn = sqlite3.connect(path)
    conn.execute("""CREATE TABLE items (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        sale INTEGER NOT NULL,
        cost INTEGER NOT NULL,
        freight INTEGER NOT NULL
    )""")
    item_id = save(conn, "示例商品", 20000, 8000, 4000)
    conn.close()

    conn = sqlite3.connect(path)
    row = conn.execute(
        "SELECT name, sale-cost-freight FROM items WHERE id=?",
        (item_id,)
    ).fetchone()
    conn.close()
    assert row == ("示例商品", 8000)
    print("基础差额（分）:", row[1])
```

输出为：

```text
基础差额（分）: 8000
```

本例实际关闭数据库连接后再次打开并读取记录。它验证的是数据持久化与计算逻辑，不是完整Web产品。

正式应用还应该根据需要考虑数据约束、版本冲突、权限、备份、网络错误等问题。

## 四、怎样把这一逻辑交给AI编程工具？

很多Vibe Coding项目直接从一句“帮我做个选品工具”开始。需求不清晰时，编程助手很可能先生成一套漂亮页面，并自行决定数据保存方式。

更明确的需求可以写成：

- 支持输入商品名称和三项金额。
- 金额必须按指定规则校验。
- 点击保存后，使用数据库持久化。
- 重新打开应用，能够查询之前保存的商品。
- 展示基础差额，不显示为净利润。
- 保存失败时，不能提示已经保存。

然后先要求实现单一完整功能，而不是马上增加整个管理平台的功能。

这种方式不需要AI产品经理独立手写所有代码，但必须能够定义系统预期行为。

## 五、修改之后如何发现旧功能被破坏？

假设下一次增加了平台费字段。如果旧商品记录没有对应字段，就需要明确采用怎样的历史数据处理方式。

不能只是要求AI调整计算公式，还需要检查已有数据库记录能否正常打开、旧版字段是否仍然可用、新计算是否符合约定。

项目中应保留最初的测试样本，然后增加涉及旧数据和新数据的测试。

每次小范围修改都留下变化记录，能够显著提高Vibe Coding过程的可控性。

对于AI产品经理，这种从PRD到一个完整可运行功能的实践，能够帮助理解页面、数据库、业务规则和测试如何配合。

判断一个AI编程项目是否真正完成，可以从一个非常简单的问题开始：关掉程序，再打开，用户刚才完成的工作是否还在？
