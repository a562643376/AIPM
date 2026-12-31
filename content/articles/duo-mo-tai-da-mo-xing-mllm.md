---
id: article-duo-mo-tai-da-mo-xing-mllm
type: article
slug: duo-mo-tai-da-mo-xing-mllm
title: "多模态大模型（MLLM）"
seo_title: "多模态大模型（MLLM）"
description: "多模态大模型是能够处理多种数据模态的大规模人工智能模型。其中，多模态大语言模型（Multimodal Large Language Model，简称MLLM）通常指以语言模型为重要组"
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
source_file: "03_AI产品经理百科/AI产品经理百科_第一批30篇中文发布稿/独立文章/016_多模态大模型（MLLM）.md"
source_ids:
- source-yane-archive-duo-mo-tai-da-mo-xing-mllm
references: []
images: []
attribution: AI产品经理说
publication_review: approved
canonical_strategy: self_approved
date_kind: site_publication
---
# 多模态大模型（MLLM）

多模态大模型是能够处理多种数据模态的大规模人工智能模型。其中，多模态大语言模型（Multimodal Large Language Model，简称MLLM）通常指以语言模型为重要组成部分，并能够结合图像、音频、视频等一种或多种其他数据形式开展任务的模型。多模态大模型的范围可以比MLLM更广，不能将所有多模态模型都视为语言模型。

## 模态与信息表示
模态是信息的表现形式，例如文字、图像和声音。不同数据的结构存在差异，模型需要将这些信息转换为可以参与计算的表示。部分架构使用专门的视觉或音频编码器，再将得到的表示与语言模型连接；也有架构采用更统一的处理方式。具体机制与模型设计有关。

## 跨模态任务
多模态模型可以用于根据图像回答问题、理解图文文档、识别音频内容或辅助视频分析。不同模型支持的输入和输出类型不同。能够读取图片的模型不一定具备图像生成能力，能够理解音频也不必然意味着能够直接输出语音。产品设计需要明确实际可用的接口能力。

## 示例：商品资料理解
假设用户上传一张商品包装照片和一份文字规格表，希望整理商品信息。多模态系统可以辅助识别图片中的文字、标志和外观特征，并结合规格表生成结构化草稿。对于模糊数字、遮挡文字或相互冲突的信息，应提示人工核实。此例不代表已实施的商业项目或测试结果。

## 评测与局限
多模态评测应考虑数据质量和信息对应关系。图像任务需要检查分辨率、遮挡和位置理解；音频任务需要考虑噪声、重叠发言等情况；图文任务还需验证模型是否正确关联不同来源的信息。模型可能对看不清的细节作出错误判断，输出仍需按任务要求验证。

## 与传统处理流程的区别
传统应用可以分别进行文字识别、语音转写及图像分类，再通过程序合并结果。多模态模型提供另一种组织信息和完成任务的方法，两类方案也可以结合。选择时应综合比较准确性、输入限制、运行费用和可控程度，避免将多模态能力简单等同于所有视觉或语音任务的解决能力。

**相关词条：** 大语言模型、生成式人工智能、词元、人工智能评测。

## 参考资料

1. Google Cloud：生成式AI术语表（中文）
2. Google Cloud：什么是基础模型？（中文）
