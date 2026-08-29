<div align="center">

# DeepSeek Harness 安装配置教程

### Installation & Configuration Guide · 中文 / English

从安装到 API Key 配置，一步完成 DeepSeek Harness 接入。

[![注册并创建 API Key](https://img.shields.io/badge/注册并创建_API_Key-立即开始-4F46E5?style=for-the-badge&logo=keycdn&logoColor=white)](https://api.relayrouter.ai/register?aff=hnS0)
[![观看视频教程](https://img.shields.io/badge/视频教程-仓库内观看-111827?style=for-the-badge&logo=youtube&logoColor=white)](https://api.relayrouter.ai/register?aff=hnS0)

**API 注册入口 / API Registration:**  
**[https://api.relayrouter.ai/register?aff=hnS0](https://api.relayrouter.ai/register?aff=hnS0)**

</div>

---

## 项目简介 / Overview

本仓库提供 DeepSeek Harness 的安装、API Key 创建与模型配置教程，并附带完整中文视频。完成配置后，你可以通过兼容 OpenAI API 的服务调用 DeepSeek 等模型。

This repository provides a bilingual guide to installing DeepSeek Harness, creating an API key, and configuring a model endpoint. A complete Chinese video tutorial is included.

## 热门 AI 技能 / Trending AI Skills

这套技能文档聚焦当前 GitHub 最容易被复用的 AI 工程方向：Agent 编排、MCP 工具调用、RAG 知识库、统一模型 API，以及图像/视频/音频等多模态内容流水线。每篇文档都提供中英文说明、可复制模板和落地检查清单。

This skill collection focuses on highly reusable AI engineering patterns: agent orchestration, MCP tools, RAG knowledge bases, unified model APIs, and multimodal content pipelines. Every guide includes bilingual explanations, copy-ready templates, and an implementation checklist.

| 技能 / Skill | 你会得到什么 / Outcome |
| --- | --- |
| [AI Agent 工作流 / AI Agent Workflow](skills/01-ai-agent-workflow.md) | 任务拆解、工具调用、验证与人工确认 / Planning, tools, verification, approval |
| [MCP 工具接入 / MCP Tool Integration](skills/02-mcp-tool-integration.md) | 设计安全、可审计、可复用的工具契约 / Safe and auditable tool contracts |
| [RAG 知识库 / RAG Knowledge Base](skills/03-rag-knowledge-base.md) | 资料切分、检索、引用与评测 / Chunking, retrieval, citations, evaluation |
| [多模态流水线 / Multimodal Pipeline](skills/04-multimodal-content-pipeline.md) | 一次策划批量产出图像、视频、音频与文案 / One brief to many outputs |
| [统一模型 API / OpenAI-Compatible API](skills/05-openai-compatible-api.md) | API Key、模型切换、重试和成本控制 / Keys, routing, retries, cost control |

### 两个官方入口 / Official Entries

- 模型 API、注册和 API Key：[RelayRouter 注册入口](https://api.relayrouter.ai/register?aff=hnS0)
- 图像、视频、音频、文案、PPT 与智能体创作：[创源 AIGC](https://nanobananaultra.app/zh-CN?ref=4M7SDSF67Z)

> 以上入口链接是本仓库统一使用的专属链接。模型名称、价格、可用区域和功能会随平台实时更新，请以登录后的页面为准。

> These are the dedicated links used throughout this repository. Model names, pricing, regions, and features may change; always follow the current signed-in pages.

> 请勿将真实 API Key 上传到 GitHub、截图、聊天记录或公开日志。  
> Never commit your real API key to GitHub or expose it in screenshots and logs.

## 视频教程 / Video Tutorial

**[▶ 查看 DeepSeek Harness 安装配置教程](https://api.relayrouter.ai/register?aff=hnS0)**

仓库文件：`tutorials/DeepSeek-Harness-安装配置教程.mp4`

> 如果 GitHub 无法在线播放，请点击视频文件右上角的 **Download raw file** 下载后观看。  
> If GitHub cannot preview the video, use **Download raw file** and play it locally.

## 配置流程 / Setup Flow

```text
注册账号 → 进入控制台 → 创建 API Key → 复制密钥
    ↓
安装并打开 DeepSeek Harness
    ↓
填写 API Base URL + API Key + Model
    ↓
保存配置 → 发起测试对话 → 完成
```

```text
Create account → Open console → Create API key → Copy the key
    ↓
Install and launch DeepSeek Harness
    ↓
Set API Base URL + API Key + Model
    ↓
Save → Send a test prompt → Done
```

## 一、准备工作 / Prerequisites

- 一台可正常联网的 Windows、macOS 或 Linux 电脑
- DeepSeek Harness 安装包或已安装的客户端
- 可用的 API 账号和 API Key
- 建议使用最新版本的浏览器与客户端

You need a network-connected computer, the latest DeepSeek Harness client, and a valid API account with an API key.

## 二、注册账号 / Create an Account

1. 打开指定注册入口：  
   [立即注册并创建 API Key](https://api.relayrouter.ai/register?aff=hnS0)
2. 按页面提示填写账号信息并完成验证。
3. 注册成功后登录平台控制台。

English:

1. Open the dedicated registration link:  
   [Register and create an API key](https://api.relayrouter.ai/register?aff=hnS0)
2. Complete the account information and verification.
3. Sign in to the platform console.

## 三、创建 API Key / Create an API Key

1. 登录后进入左侧菜单中的 **API Key / 令牌管理**。
2. 点击 **创建令牌 / Create Token**。
3. 填写易于识别的名称，例如 `deepseek-harness`。
4. 根据使用需求选择模型分组、额度或有效期；不确定时可保持平台默认值。
5. 点击 **提交 / Create**。
6. 立即复制生成的 API Key，并保存到密码管理器或安全的本地环境变量中。

> API Key 通常只会完整显示一次。请不要将它写进 README、公开代码或前端页面。

English:

1. Open **API Key / Token Management** from the console sidebar.
2. Select **Create Token**.
3. Give it a recognizable name such as `deepseek-harness`.
4. Choose the required model group, quota, and expiration, or retain the defaults.
5. Select **Create**.
6. Copy the generated key immediately and keep it in a password manager or secure environment variable.

## 四、安装 DeepSeek Harness / Install DeepSeek Harness

1. 获取与你的操作系统匹配的 DeepSeek Harness 安装包。
2. 按安装向导完成安装并启动程序。
3. 首次启动后打开 **Settings / 设置**。
4. 找到 **Model Provider、API Provider** 或类似的模型服务配置区域。

English:

1. Download the DeepSeek Harness installer for your operating system.
2. Follow the installer and launch the application.
3. Open **Settings** after the first launch.
4. Locate **Model Provider**, **API Provider**, or the equivalent configuration section.

## 五、配置 API / Configure the API

在 DeepSeek Harness 的模型服务设置中填写：

| 配置项 / Field | 填写内容 / Value |
| --- | --- |
| Provider | OpenAI Compatible / 自定义 OpenAI 兼容服务 |
| API Key | 第三步创建的密钥 / The key created in Step 3 |
| Base URL | 以平台控制台当前显示的 API 地址为准 |
| Model | 从平台可用模型列表中选择 DeepSeek 模型 |

Recommended configuration:

```env
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_BASE_URL=https://your-api-base-url
DEEPSEEK_MODEL=your-deepseek-model
```

注意 / Notes:

- Base URL 与模型名称可能更新，请以登录后的控制台实时信息为准。
- API Key 输入后应被掩码显示；不要把真实密钥粘贴到公开位置。
- 如果客户端要求完整接口路径，请根据客户端说明决定是否需要追加 `/v1`。
- Model names and endpoint addresses may change. Always use the values currently shown in your console.

## 六、保存并验证 / Save and Verify

1. 保存配置并返回对话界面。
2. 新建会话，选择刚配置的 DeepSeek 模型。
3. 输入简单测试内容，例如：

```text
请用三句话介绍你自己。
Introduce yourself in three sentences.
```

4. 如果模型正常返回内容，说明连接成功。
5. 若失败，请检查 API Key、Base URL、模型名称、账户余额和网络状态。

## 七、常见问题 / Troubleshooting

### `401 Unauthorized` / 鉴权失败

- 检查 API Key 是否完整，前后是否有空格。
- 确认 Key 未被禁用或过期。
- 重新创建一个 Key 后再测试。

Check that the key is complete, active, and free of leading or trailing spaces.

### `404 Not Found` / 接口不存在

- 核对 Base URL 是否正确。
- 检查客户端是否自动追加 `/v1`，避免重复路径。
- 确认模型名称与控制台显示完全一致。

Verify the Base URL, `/v1` path handling, and the exact model identifier.

### `429 Too Many Requests` / 请求过多

- 降低并发或请求频率。
- 检查账户额度、模型限流和令牌配额。
- 稍后重试。

Reduce concurrency, review quota limits, and retry after a short wait.

### 无响应或连接超时 / Timeout

- 检查网络或代理设置。
- 增加客户端超时时间。
- 切换到当前可用的模型后重试。

## 安全建议 / Security Best Practices

- 使用环境变量保存密钥，不要硬编码到项目中。
- 为不同设备或项目创建独立 API Key。
- 设置合理的额度与有效期，定期轮换密钥。
- 一旦怀疑泄露，立即禁用旧 Key 并创建新 Key。

Use environment variables, separate keys per project, apply quota limits, rotate keys regularly, and revoke any compromised key immediately.

## 快速入口 / Quick Access

| 功能 / Action | 链接 / Link |
| --- | --- |
| 注册账号 / Register | [立即前往](https://api.relayrouter.ai/register?aff=hnS0) |
| 创建 API Key / Create API Key | [打开平台](https://api.relayrouter.ai/register?aff=hnS0) |
| 查看模型 / Browse Models | [进入控制台](https://api.relayrouter.ai/register?aff=hnS0) |
| 开始配置 / Start Setup | [访问平台](https://api.relayrouter.ai/register?aff=hnS0) |

---

<div align="center">

### Ready to connect DeepSeek Harness?

**[注册账号并创建 API Key →](https://api.relayrouter.ai/register?aff=hnS0)**

Install · Configure · Connect · Build

</div>
