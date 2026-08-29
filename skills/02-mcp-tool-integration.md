# MCP Tool Integration / MCP 工具接入

> MCP（Model Context Protocol）让模型以统一方式发现和调用外部工具，是当前 AI Agent 项目中最值得掌握的工程能力之一。

## 你将学会什么 / What You Learn

- 用清晰的工具名称、描述和参数约束降低误调用
- 将文件、数据库、内部 API 封装成可审计工具
- 处理超时、权限、幂等和错误返回
- 为工具调用增加日志和人工确认

## 工具设计模板 / Tool Contract

```json
{
  "name": "search_orders",
  "description": "Find orders by customer or date. Read-only.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "customer_id": {"type": "string"},
      "date_from": {"type": "string", "format": "date"},
      "date_to": {"type": "string", "format": "date"}
    },
    "required": ["customer_id"]
  }
}
```

## 接入步骤 / Integration Steps

1. **定义边界 / Define the boundary**：每个工具只做一件事，并标注读写权限。
2. **定义输入 / Define inputs**：使用 JSON Schema，限制枚举、长度和日期格式。
3. **定义返回值 / Define output**：成功和失败都返回结构化字段，例如 `ok`、`data`、`error_code`。
4. **保护副作用 / Protect side effects**：删除、付款、发布等动作必须要求确认或二次令牌。
5. **观测调用 / Observe calls**：记录请求 ID、耗时、状态和脱敏后的参数。

## 错误处理 / Error Handling

| 场景 / Case | 推荐处理 / Recommendation |
| --- | --- |
| 超时 / Timeout | 设置上限并返回可重试错误 / Add a deadline and return a retryable error |
| 权限不足 / Forbidden | 立即停止，不要让模型反复重试 / Stop immediately |
| 参数错误 / Bad input | 返回字段级错误 / Return field-level errors |
| 重复执行 / Duplicate | 使用幂等键 / Use an idempotency key |
| 外部服务故障 / Upstream failure | 降级到只读或人工处理 / Fall back to read-only or human handling |

## 最小验收清单 / Acceptance Checklist

- [ ] 工具描述能让模型准确判断何时使用
- [ ] 只读工具与写入工具有明显区分
- [ ] 所有写入动作可追踪、可撤销或可人工确认
- [ ] API Key 使用环境变量保存，不进入仓库
- [ ] 失败时返回用户可理解的提示

需要统一的模型入口时，先在 [RelayRouter 注册并创建 API Key](https://api.relayrouter.ai/register?aff=hnS0)，再按控制台显示的 OpenAI-compatible 配置接入你的 Agent。

For a unified model endpoint, [register and create an API key with RelayRouter](https://api.relayrouter.ai/register?aff=hnS0), then use the OpenAI-compatible settings shown in the console.

