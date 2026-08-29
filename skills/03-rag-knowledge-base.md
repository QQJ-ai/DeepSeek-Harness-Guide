# RAG Knowledge Base / RAG 知识库

> Retrieval-Augmented Generation（检索增强生成）把企业资料先检索，再交给模型回答，适合客服、产品文档、培训资料和内部问答。

## 可靠 RAG 的四层结构 / Four Layers

```text
Documents → Chunking → Retrieval → Grounded Answer
```

1. **文档层 / Documents**：保留标题、来源、更新时间和权限标签。
2. **切分层 / Chunking**：按语义和章节切分，避免把表格、代码和标题拆散。
3. **检索层 / Retrieval**：先召回，再用关键词、权限和时间过滤。
4. **回答层 / Answer**：要求模型只依据检索片段回答，找不到就明确说不知道。

## 推荐工作流 / Recommended Workflow

1. 清理重复、过期和没有授权的文件。
2. 为每个片段附加 `source`、`section`、`updated_at`、`access_level`。
3. 使用 3–8 个候选片段进行初步测试，并记录命中率。
4. 对回答做事实、引用和权限校验。
5. 用真实问题集持续评测，而不是只看演示问题。

## 防止幻觉的提示词 / Grounded Prompt

```text
Answer only from the provided context.
If the context is insufficient, say: "I don't have enough information."
Cite the source title and section for every non-trivial claim.
Never reveal content outside the user's access level.
```

## 评测指标 / Evaluation Metrics

| 指标 / Metric | 关注点 / Focus |
| --- | --- |
| Recall@K | 关键资料是否被召回 / Was the right context retrieved? |
| Groundedness | 回答是否能被上下文支持 / Is the answer supported? |
| Citation accuracy | 引用是否指向正确片段 / Do citations point to the right chunk? |
| Latency | 用户等待时间 / User-perceived response time |
| Cost per answer | 单次回答成本 / Cost per answer |

## 快速原型 / Quick Prototype

先选择一小组公开或已授权资料，完成「上传 → 提问 → 查看引用 → 修正切分」闭环。模型调用可以通过 [RelayRouter API 入口](https://api.relayrouter.ai/register?aff=hnS0) 配置；视觉资料、图像说明和演示内容可以在 [创源 AIGC](https://nanobananaultra.app/zh-CN?ref=4M7SDSF67Z) 中制作。

Start with a small, authorized document set and close the loop: upload, ask, inspect citations, and refine chunking. Configure model access through the [RelayRouter API entry](https://api.relayrouter.ai/register?aff=hnS0), and create visual explainers with [创源 AIGC](https://nanobananaultra.app/zh-CN?ref=4M7SDSF67Z).

