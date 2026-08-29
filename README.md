<div align="center">

# DeepSeek Harness Starter Kit

### OpenAI-Compatible API Setup · Runnable Python Example · Video Guide · 中文 / English

从 API Key 到第一条模型回复：一套可以直接复制、运行和排错的 DeepSeek Harness 入门工具包。

[![Release](https://img.shields.io/github/v/release/QQJ-ai/DeepSeek-Harness-Guide?style=for-the-badge&color=2563EB)](https://github.com/QQJ-ai/DeepSeek-Harness-Guide/releases/tag/v1.0.0)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](examples/python/quickstart.py)
[![License](https://img.shields.io/badge/License-MIT-16A34A?style=for-the-badge)](LICENSE)

[快速开始](#5-分钟快速开始--5-minute-quickstart) · [视频教程](#视频教程--video-tutorial) · [配置模板](configs/provider.example.json) · [常见问题](docs/TROUBLESHOOTING.md)

**[注册并创建 API Key](https://api.relayrouter.ai/register?aff=hnS0)** · **[进入 AI 内容创作平台](https://nanobananaultra.app/zh-CN?ref=4M7SDSF67Z)**

</div>

---

## 为什么这个仓库值得收藏？ / Why Star This Repo?

很多教程只告诉你“填写 API Key”，却没有提供可运行文件、环境变量模板和错误排查。本仓库把这些步骤整理成一个最小但完整的 Starter Kit：

- 可直接运行的 Python 示例 / Runnable Python example
- 不包含真实密钥的 `.env.example`
- OpenAI-compatible Provider 配置模板
- DeepSeek Harness 中英文安装配置步骤
- 401、404、429、超时等常见错误排查
- 完整中文视频教程与 Release 下载
- Agent、MCP、RAG 和多模态扩展学习资料

This repository is a practical starter kit for connecting DeepSeek-compatible models through an OpenAI-compatible API. It is designed for beginners, developers, AI agents, coding assistants, and automation workflows.

> 本项目是社区教程，不是 DeepSeek 官方项目。模型名称、Base URL、价格和可用区域请以登录后的平台控制台为准。

## 5 分钟快速开始 / 5-Minute Quickstart

### 1. 注册并创建 API Key

打开指定入口：[https://api.relayrouter.ai/register?aff=hnS0](https://api.relayrouter.ai/register?aff=hnS0)

登录控制台后创建独立 API Key。建议给测试项目设置单独的额度与有效期，并立即将 Key 保存到密码管理器。

### 2. 获取示例项目

```bash
git clone https://github.com/QQJ-ai/DeepSeek-Harness-Guide.git
cd DeepSeek-Harness-Guide
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

macOS / Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

### 3. 填写环境变量

编辑 `.env`：

```env
RELAYROUTER_API_KEY=your_api_key_here
RELAYROUTER_BASE_URL=https://your-api-base-url
RELAYROUTER_MODEL=your-model-id
```

- `API Key`：使用控制台创建的密钥。
- `Base URL`：复制控制台当前显示的 OpenAI-compatible API 地址。
- `Model`：复制控制台当前可用模型列表里的模型 ID。

### 4. 运行连接测试

```bash
python examples/python/quickstart.py
```

你也可以发送自己的问题：

```bash
python examples/python/quickstart.py "请用三点解释什么是 AI Agent"
```

如果正常输出模型回复，说明 API Key、Base URL 和模型名称均已配置成功。

## DeepSeek Harness 配置 / Harness Configuration

在 DeepSeek Harness 的 Provider 或 Model Settings 中填写：

| 配置项 / Field | 推荐值 / Recommended Value |
| --- | --- |
| Provider | OpenAI Compatible / Custom OpenAI |
| API Key | 控制台创建的 Key |
| Base URL | 以控制台实时显示为准 |
| Model | 以控制台实时模型 ID 为准 |

可参考仓库中的 [Provider JSON 模板](configs/provider.example.json)。不同版本的 DeepSeek Harness 字段名称可能不同，但核心参数保持一致。

## 视频教程 / Video Tutorial

[![下载视频教程](https://img.shields.io/badge/Download-DeepSeek_Harness_Video-E11D48?style=for-the-badge&logo=youtube&logoColor=white)](https://github.com/QQJ-ai/DeepSeek-Harness-Guide/releases/download/v1.0.0/DeepSeek.Harness.mp4)

- [打开 v1.0.0 Release 页面](https://github.com/QQJ-ai/DeepSeek-Harness-Guide/releases/tag/v1.0.0)
- Release 附件：`DeepSeek.Harness.mp4`
- 仓库内备份：`tutorials/DeepSeek-Harness-安装配置教程.mp4`

## 项目结构 / Repository Structure

```text
DeepSeek-Harness-Guide/
├── .env.example                    # Environment variable template
├── configs/
│   └── provider.example.json       # OpenAI-compatible provider template
├── docs/
│   └── TROUBLESHOOTING.md          # Error diagnosis and fixes
├── examples/python/
│   └── quickstart.py               # Runnable connection example
├── skills/                         # Agent, MCP, RAG and multimodal guides
├── tutorials/                      # Video tutorial backup
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## 热门 AI 工程技能 / AI Engineering Skills

| 技能 / Skill | 内容 / What You Learn |
| --- | --- |
| [AI Agent Workflow](skills/01-ai-agent-workflow.md) | 任务拆解、工具调用、验证与人工确认 |
| [MCP Tool Integration](skills/02-mcp-tool-integration.md) | 安全、可审计的工具契约设计 |
| [RAG Knowledge Base](skills/03-rag-knowledge-base.md) | 切分、检索、引用和质量评测 |
| [Multimodal Pipeline](skills/04-multimodal-content-pipeline.md) | 图像、视频、音频和文案生产流程 |
| [OpenAI-Compatible API](skills/05-openai-compatible-api.md) | 模型切换、重试、额度和成本控制 |

## 常见问题 / Troubleshooting

| 错误 / Error | 优先检查 / Check First |
| --- | --- |
| `401 Unauthorized` | API Key 是否完整、有效且没有空格 |
| `404 Not Found` | Base URL、`/v1` 路径和模型 ID |
| `429 Too Many Requests` | 额度、频率、并发与模型限流 |
| Timeout | 网络、代理、超时设置和模型状态 |

详细解决步骤见 [Troubleshooting Guide](docs/TROUBLESHOOTING.md)。

## API Key 安全 / Security

- 永远不要把真实 API Key 提交到 GitHub、README、前端代码或截图。
- 为不同项目创建独立 Key，并设置合理额度和有效期。
- 一旦怀疑泄露，立即禁用旧 Key 并创建新 Key。
- 提交代码前检查 `.env` 是否被 `.gitignore` 排除。

## 相关平台 / Related Platforms

| 用途 / Purpose | 入口 / Entry |
| --- | --- |
| 模型 API、注册和 API Key | [RelayRouter 注册入口](https://api.relayrouter.ai/register?aff=hnS0) |
| 图像、视频、音频、文案和 PPT 创作 | [创源 AIGC](https://nanobananaultra.app/zh-CN?ref=4M7SDSF67Z) |

## 参与贡献 / Contributing

欢迎提交错误修正、新版本截图、不同系统的安装说明和可复现的故障案例。开始前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

If this guide saved you time, consider starring the repository. Stars help more developers discover the tutorial.

---

<div align="center">

**Install · Configure · Test · Build**

[创建 API Key](https://api.relayrouter.ai/register?aff=hnS0) · [观看视频](https://github.com/QQJ-ai/DeepSeek-Harness-Guide/releases/tag/v1.0.0) · [开始 AI 创作](https://nanobananaultra.app/zh-CN?ref=4M7SDSF67Z)

</div>
