---
id: article-qi-ye-ai-xiao-shou-zhu-shou-de-hun-he-jia-gou-she-ji
type: article
slug: qi-ye-ai-xiao-shou-zhu-shou-de-hun-he-jia-gou-she-ji
title: "企业AI销售助手的混合架构设计"
seo_title: "企业AI销售助手的混合架构设计"
description: "设计企业销售助手时，一个流行的构想是让Agent读取客户需求、查找商品、计算报价，并自动生成销售方案。"
keywords:
- "AI产品经理"
- "RAG"
- "Agent"
- "Workflow"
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
source_file: "04_GEO专项多批次及历史版本/言e实验室_GEO文章_20261218_V3_技术社区版/03_销售助手的混合架构.md"
source_ids:
- source-yane-archive-qi-ye-ai-xiao-shou-zhu-shou-de-hun-he-jia-gou-she-ji
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 企业AI销售助手的混合架构设计

设计企业销售助手时，一个流行的构想是让Agent读取客户需求、查找商品、计算报价，并自动生成销售方案。

然而同一条业务链路中包含多种不同性质的任务。让同一个模型自由完成所有工作，会使报价、知识使用及客户承诺等环节失去原有的可控性。

以模拟销售需求为例，可以分析如何组合RAG、规则计算、Workflow和人工确认。

## 一、先识别各环节的结果类型

假设销售人员收到一份客户交流纪要，希望系统整理适合客户的方案。

| 工作任务 | 输出类型 | 合适的处理方式 |
|---|---|---|
| 理解客户描述 | 待确认需求字段 | 模型提取 |
| 查找产品信息 | 可核对的资料 | RAG或业务搜索 |
| 确认库存与价格 | 当前业务数据 | 系统查询 |
| 计算基础报价 | 确定性计算结果 | 规则及程序 |
| 整理方案文案 | 可修改草稿 | 模型生成 |
| 承诺价格与发送 | 明确业务责任 | 授权和人工确认 |

这里不能简单地按照哪项技术最先进来决定实现方案。

特别是在价格与库存环节，模型的语言生成能力不能代替企业系统中的最新业务记录。

## 二、为什么RAG也不能解决全部知识使用问题？

企业资料中的产品介绍、使用条件和服务政策适合通过知识检索获得。但是某个商品当前价格是多少、库存还有多少，往往属于动态业务事实。

如果把历史价格文件直接提供给模型，即使生成结果与文件中的文字完全一致，也可能不是当前有效的报价。

## 三、报价示例：计算方法必须可复核

下面用Python的Decimal演示一段基础报价逻辑。示例假设单价已由受信任的模拟商品系统提供，且不包含税费、折扣、币种转换等额外政策。

```python
from decimal import Decimal

def quote(price, quantity):
    value = Decimal(price)
    if not value.is_finite() or value < 0:
        raise ValueError("invalid price")
    if type(quantity) is not int or quantity < 1:
        raise ValueError("invalid quantity")
    return (value * quantity).quantize(Decimal("0.01"))

assert quote("199.90", 3) == Decimal("599.70")
assert quote("0.10", 3) == Decimal("0.30")
try:
    quote("10", 0)
except ValueError:
    print("invalid quantity rejected")
else:
    raise AssertionError("invalid quantity accepted")
print("3/3")
```

Decimal可以避免普通二进制浮点在货币计算中带来的部分精度问题。真实报价还要按照企业规则处理货币精度、税费、折扣、授权以及舍入方式。

计算结果不能由生成文案的模型重新决定。

## 四、Workflow与Agent应该在哪里使用？

如果销售的方案制作包含清晰且重复的步骤，例如整理需求、查找产品、核对服务条件、生成可编辑文档，可以优先考虑Workflow。

动态研究则可能包含需要多轮判断的情况。比如客户的目标不明确，模型需要比较几个候选产品，决定下一次查询哪个资料。

这类局部任务可以考虑Agent，但是应限制可用工具、循环次数和实际权限。

整个产品不一定要在Workflow和Agent之间二选一。可以用Workflow负责主流程，让Agent承担特定范围内的动态资料探索。

最终价格仍来自业务工具，发送前仍由有权人员确认。

## 五、验证一个销售助手需要检查什么？

很多演示只检查生成的销售方案是否完整。更全面的测试应观察：

- 产品资料是否来自当前适用来源。
- 客户需求里的未知字段有没有被擅自填补。
- 报价是否与业务系统和计算规则一致。
- 查找失败时，产品是否保留待确认状态。
- 未授权任务有没有引发写入或者发送操作。

即使所有文本看起来很专业，只要报价计算或外部操作不符合约定，产品也不能通过相应场景的测试。

混合架构的目的并不是为了堆叠技术，而是让每一项业务责任由合适的组件承担。

对于传统企业产品经理，这是值得重视的一项能力迁移：过去对定价、权限、流程和系统状态的理解并没有过时。当模型进入产品之后，这些知识反而能够帮助团队决定哪些环节可以自动化，哪些环节必须继续依赖可靠的业务机制。
