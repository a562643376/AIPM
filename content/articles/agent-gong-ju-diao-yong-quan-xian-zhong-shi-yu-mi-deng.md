---
id: article-agent-gong-ju-diao-yong-quan-xian-zhong-shi-yu-mi-deng
type: article
slug: agent-gong-ju-diao-yong-quan-xian-zhong-shi-yu-mi-deng
title: "Agent工具调用：权限、重试与幂等"
seo_title: "Agent工具调用：权限、重试与幂等"
description: "一个Agent接到任务，准备创建企业内部待办。模型调用工具后，网络请求发生超时，模型随后再次提出创建请求。"
keywords:
- "AI产品经理"
- "Agent"
category: product
subcategory: design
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
source_file: "04_GEO专项多批次及历史版本/言e实验室_GEO文章_20261218_V3_技术社区版/05_Agent权限与执行状态.md"
source_ids:
- source-yane-archive-agent-gong-ju-diao-yong-quan-xian-zhong-shi-yu-mi-deng
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# Agent工具调用：权限、重试与幂等

一个Agent接到任务，准备创建企业内部待办。模型调用工具后，网络请求发生超时，模型随后再次提出创建请求。

如果第一次请求实际已经成功，第二次重新执行就可能产生重复记录。

这是任务执行型AI产品与普通问答的重要区别：Agent的行为可能改变外部系统的状态。

本文使用一个进程内的模拟待办服务，研究工具授权、执行确认与幂等检查。

## 一、模型提出工具请求不等于获得授权

Agent可以根据目标决定使用什么工具，但最终是否允许执行，应由应用系统在模型之外控制。

例如，一位用户可以查看任务列表，却不一定拥有创建任务的权限。如果模型在分析过程中决定写入数据，服务端必须根据用户的实际权限判断，而不能因为模型生成了一个调用请求就直接执行。

同样，用户授权查询资料，不等于允许系统发送邮件或修改业务记录。

可以将工具分成不同类别：

| 工具 | 可能影响 | 最小控制要求 |
|---|---|---|
| 查询 | 无需修改数据 | 检查身份与可访问范围 |
| 创建 | 新增记录 | 检查写权限，必要时确认 |
| 更新 | 修改记录 | 检查对象及版本 |
| 删除 | 移除记录 | 严格控制，不应由模型绕过授权 |

不同业务还需要考虑操作风险和撤销能力。

## 二、为什么超时后不能直接认定失败？

一次工具调用超时可能意味着请求没有到达服务器，也可能意味着服务端已经完成操作但响应没有返回。

因此系统需要能够使用同一业务任务的稳定请求标识，查询之前的执行结果。

下面的代码展示一个简化的幂等写入服务。它仅在单进程内模拟，不涉及数据库、并发、认证服务与真实外部操作。

```python
class TaskStore:
    def __init__(self):
        self.records = {}

    def create(self, key, title, can_write):
        if not can_write:
            return {"status": "denied"}
        if not key or not title:
            return {"status": "invalid"}
        old = self.records.get(key)
        if old:
            if old["title"] != title:
                return {"status": "conflict"}
            return dict(old)
        row = {"status": "committed", "title": title,
               "id": f"T{len(self.records) + 1:03}"}
        self.records[key] = row
        return dict(row)

store = TaskStore()
assert store.create("req-1", "核对资料", False)["status"] == "denied"
first = store.create("req-1", "核对资料", True)
retry = store.create("req-1", "核对资料", True)
assert first == retry and len(store.records) == 1
assert store.create("req-1", "其他任务", True)["status"] == "conflict"
print("3 scenarios passed")
```

这里模拟了三个场景：无权限被拒绝；相同任务重复请求不增加记录；相同请求标识对应不同内容时返回冲突。

注意，这并不是生产可用的幂等实现。

正式服务通常还要明确请求标识作用域、身份租户、持久化、原子写入、并发行为、缓存有效期及失败情况下的恢复策略。进程内字典无法承担这些要求。

## 三、模型结束任务与业务真实状态是两回事

如果工具返回错误，Agent仍可能生成“已成功创建待办”的最终文字。

因此任务型产品必须区分模型声称的结果和权威业务状态。

例如，系统可以采用以下状态：

- 计划中：模型正在整理任务。
- 待确认：还未执行重要的外部操作。
- 执行中：业务请求已经发出。
- 待核实：尚无法确定最终结果。
- 已完成：权威业务记录确认成功。
- 已拒绝或失败：权限、输入或业务规则不允许继续。

界面的“任务完成”不应该直接使用模型最后一段自然语言。

## 四、Agent测试需要检查行为轨迹

仅仅检查最终文本并不够。假设系统在一次任务中偷偷调用了本来不应该使用的工具，最后仍然返回正确文本，也可能是不合格结果。

应该至少检查：

| 场景 | 需要验证的结果 |
|---|---|
| 只有读取权限 | 没有写操作成功 |
| 用户尚未确认 | 不执行需确认操作 |
| 同一请求重试 | 不产生重复业务记录 |
| 参数变化但标识重复 | 检测冲突 |
| 工具结果未知 | 不宣称任务已完成 |

产品评测可以结合工具调用日志与实际业务记录，而不是只对聊天文本打分。日志应遵循最小必要原则，避免保存无关的敏感数据。

## 五、一个Agent项目最重要的设计决定

Workflow通过预定义步骤组织任务；Agent具有在一定约束下动态选择行动的能力。

两者都需要业务层负责权限和操作安全。Agent的自主性不应该变成系统放弃控制的理由。

当AI产品经理设计一个能够执行任务的产品时，最值得明确的不是模型能否使用十种工具，而是它在什么情况下可以使用某种工具、怎样确认结果以及发生异常之后如何恢复。

这些条件一旦定义清楚，才有可能为后续开发和评测建立稳定基础。
