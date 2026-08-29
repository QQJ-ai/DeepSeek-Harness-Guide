# AI Agent Workflow / AI 智能体工作流

> 一套可复用的「目标拆解 → 工具调用 → 结果校验 → 交付」方法，适合客服、内容运营、研究和内部自动化。

## 适合解决什么问题 / Use Cases

- 把一个复杂需求拆成多个可追踪的小任务
- 让模型调用搜索、文件处理、表格或业务 API
- 为输出增加校验、重试和人工确认节点
- 将一次性提示词沉淀为团队可复用流程

## 核心结构 / Core Pattern

```text
Goal
  ↓
Planner: identify tasks, constraints, and success criteria
  ↓
Executor: call the right model or tool for each task
  ↓
Verifier: check facts, format, permissions, and edge cases
  ↓
Human approval (optional)
  ↓
Deliverable
```

## 30 分钟搭建法 / 30-Minute Build

1. **定义目标 / Define the goal**
   - 写清输入、输出格式、时限和不能做的事。
   - Specify inputs, output format, deadline, and forbidden actions.
2. **拆分任务 / Break down tasks**
   - 先列出纯推理任务，再列出需要外部工具的任务。
   - Separate reasoning steps from tool-dependent steps.
3. **选择模型 / Choose a model**
   - 在 [RelayRouter 注册并创建 API Key](https://api.relayrouter.ai/register?aff=hnS0) 后，按控制台的实时模型列表选择适合的模型。
   - Register and create an API key at the [RelayRouter entry](https://api.relayrouter.ai/register?aff=hnS0), then choose a model from the current console list.
4. **加入验证 / Add verification**
   - 要求 Agent 输出检查清单、引用来源或结构化 JSON。
   - Require a checklist, citations, or structured JSON.
5. **设置人工确认 / Add approval**
   - 涉及发布、付款、删除或外发时，保留人工确认按钮。
   - Keep a human approval step before publishing, paying, deleting, or sending.

## 可复制的系统提示词 / Reusable System Prompt

```text
You are a task-oriented AI agent.
1. Restate the goal and success criteria.
2. Split the work into the smallest useful steps.
3. Ask for confirmation before irreversible external actions.
4. Use tools only when they are necessary and explain the intended input.
5. Verify the final result against the success criteria.
6. Return: summary, actions taken, unresolved risks, and next step.
```

## 质量检查 / Quality Checklist

- [ ] 输入和输出是否可测试？ / Are input and output testable?
- [ ] 工具失败时是否有重试或替代路径？ / Is there a retry or fallback?
- [ ] 是否限制了权限、额度和并发？ / Are permissions, budget, and concurrency limited?
- [ ] 是否对敏感数据做了脱敏？ / Is sensitive data redacted?
- [ ] 最终输出是否经过人工或规则校验？ / Is the result reviewed?

## 创作型 Agent 入口 / Creative Agent Entry

需要图像、视频、音频、文案或 PPT 的多步骤创作时，可从 [创源 AIGC](https://nanobananaultra.app/zh-CN?ref=4M7SDSF67Z) 开始，把选题、脚本、视觉和导出串成一个工作流。

For multi-step image, video, audio, copy, or slide creation, start with [创源 AIGC](https://nanobananaultra.app/zh-CN?ref=4M7SDSF67Z) and connect ideation, scripting, visuals, and export.

