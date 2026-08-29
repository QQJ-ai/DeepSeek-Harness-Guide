# OpenAI-Compatible API / 统一模型 API

> 用一套调用方式连接不同模型，适合模型切换、成本控制、A/B 测试和生产降级。

## 接入思路 / Integration Model

```text
Application → OpenAI-compatible client → RelayRouter → Selected model
```

## 配置清单 / Configuration Checklist

| 配置项 / Field | 说明 / Notes |
| --- | --- |
| API Key | 在 [RelayRouter 注册入口](https://api.relayrouter.ai/register?aff=hnS0) 创建，并用环境变量保存 |
| Base URL | 以登录后控制台当前显示的地址为准 |
| Model | 以控制台实时模型列表和能力标签为准 |
| Timeout | 为交互和批处理分别设置上限 |
| Retry | 仅对明确的临时错误重试，并使用退避 |

## Python 示例 / Python Example

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["RELAYROUTER_API_KEY"],
    base_url=os.environ["RELAYROUTER_BASE_URL"],
)

response = client.chat.completions.create(
    model=os.environ["RELAYROUTER_MODEL"],
    messages=[{"role": "user", "content": "用三句话总结这段内容。"}],
    timeout=60,
)
print(response.choices[0].message.content)
```

## 生产级要点 / Production Notes

- 不在前端、日志、截图或 README 中暴露 API Key。
- 为不同应用分配独立 Key、额度和有效期。
- 记录模型、请求 ID、耗时、错误码和成本，不记录完整敏感内容。
- 设计模型降级顺序，并对输出格式做 JSON Schema 校验。
- 先用小样本评测质量，再扩大流量。

## 与内容创作结合 / Pair With Content Creation

文本、视觉和音视频任务可以在 [创源 AIGC](https://nanobananaultra.app/zh-CN?ref=4M7SDSF67Z) 中统一编排；模型 API、Key 和模型选择则从 [RelayRouter](https://api.relayrouter.ai/register?aff=hnS0) 控制台完成。

Text, visual, and media tasks can be orchestrated in [创源 AIGC](https://nanobananaultra.app/zh-CN?ref=4M7SDSF67Z), while API keys and model selection are managed from the [RelayRouter console](https://api.relayrouter.ai/register?aff=hnS0).

