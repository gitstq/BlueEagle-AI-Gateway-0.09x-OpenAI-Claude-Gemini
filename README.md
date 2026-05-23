<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

### One API, All Models. 0.09x Cost, 100% Native Pool.
### 一个API，接入全部模型。仅官方价格9%，100%原生号池。

[![Official Site](https://img.shields.io/badge/官网-ahg.codes-blue?style=flat-square&logo=global)](https://ahg.codes)
[![Price](https://img.shields.io/badge/价格-0.09x_Official-success?style=flat-square)](https://ahg.codes)
[![Recharge](https://img.shields.io/badge/充值比例-1%3A1_CNY%3AUSD-orange?style=flat-square)](https://ahg.codes)
[![Native Pool](https://img.shields.io/badge/号池-100%25_Native-9cf?style=flat-square)](https://ahg.codes)
[![OpenAI Compatible](https://img.shields.io/badge/兼容-OpenAI_API-green?style=flat-square&logo=openai)](https://ahg.codes)
[![Free Trial](https://img.shields.io/badge/测试-免费注册送额度-purple?style=flat-square)](https://ahg.codes)

**[🌐 官方网站](https://ahg.codes) | [🚀 立即注册](https://ahg.codes) | [📖 使用文档](https://ahg.codes)**

</div>

---

## 📖 项目简介 | About

**蓝鹰AI网关（BlueEagle AI Gateway）** 是一个全球顶尖大模型统一API网关，提供一站式接入所有主流AI模型的能力。

**BlueEagle AI Gateway** is a unified API gateway for the world's leading AI models — access GPT-4o, Claude 4, Gemini 2.5 and more through a single OpenAI-compatible endpoint.

> 💡 **核心亮点**：充值比例 **1:1**（充1元=1美元官方额度），消耗倍率仅 **0.09x**（官方价格的9%），使用100%原生官方号池，零代码迁移。
>
> 💡 **Core Highlight**: **1:1** CNY-to-USD recharge ratio, only **0.09x** of official pricing, 100% native official account pool, zero-code migration.

---

## ✨ 核心优势 | Key Advantages

| 优势 | 说明 |
|------|------|
| 💰 **0.09x 超低倍率** | 仅为官方定价的9%，GPT-4o单次对话低至几分钱 |
| 💵 **1:1 充值比例** | 充1元人民币 = 1美元官方额度，无汇率损耗 |
| 🏦 **100%原生官方号池** | 无掺假、无共享、无二次中转，直连官方API |
| 🔄 **智能负载均衡** | 多账号智能分发 + 毫秒级自动故障切换 |
| 🔌 **OpenAI完全兼容** | 只需改 `base_url`，零代码迁移，支持所有OpenAI SDK |
| 🎁 **免费测试额度** | 注册即送测试额度，体验后再决定充值 |
| ♾️ **额度永久有效** | 按量计费，用多少付多少，余额永不清零 |
| 🛡️ **高可用保障** | 99.9% SLA，企业级稳定性 |

| Advantage | Description |
|-----------|-------------|
| 💰 **0.09x Ultra-Low Rate** | Only 9% of official pricing — GPT-4o costs pennies per call |
| 💵 **1:1 Recharge Ratio** | 1 CNY = 1 USD official credit, zero FX loss |
| 🏦 **100% Native Pool** | No mixing, no sharing, no relay — direct official API |
| 🔄 **Smart Load Balancing** | Multi-account distribution + millisecond failover |
| 🔌 **OpenAI Compatible** | Just change `base_url`, zero code migration |
| 🎁 **Free Trial Credits** | Sign up and get free credits to test |
| ♾️ **Credits Never Expire** | Pay-as-you-go, balance never expires |
| 🛡️ **99.9% SLA** | Enterprise-grade reliability |

---

## 📋 支持模型 | Supported Models

| 提供商 | 模型 | 状态 |
|--------|------|------|
| **OpenAI** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-4, GPT-3.5-Turbo, o1, o1-mini, o3-mini, DALL·E 3 | ✅ 已支持 |
| **Anthropic** | Claude 4 Opus, Claude 4 Sonnet, Claude 3.5 Sonnet, Claude 3.5 Haiku, Claude 3 Opus | ✅ 已支持 |
| **Google** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 1.5 Pro | ✅ 已支持 |
| **Antigravity** | Antigravity系列模型 | ✅ 已支持 |
| **DeepSeek** | DeepSeek V3, DeepSeek R1 | 🔜 即将支持 |
| **通义千问** | Qwen-Max, Qwen-Plus | 🔜 即将支持 |
| **Meta** | Llama 3, Llama 3.1 | 🔜 即将支持 |

> 📌 持续更新中，更多模型即将上线！访问 [https://ahg.codes](https://ahg.codes) 查看最新模型列表。
>
> 📌 More models coming soon! Visit [https://ahg.codes](https://ahg.codes) for the latest list.

---

## 🚀 快速开始 | Quick Start

### 前置条件 | Prerequisites

1. 前往 [https://ahg.codes](https://ahg.codes) 注册账号
2. 获取你的 API Key（注册即送免费测试额度）
3. 将 `base_url` 设置为 `https://ahg.codes/v1`

### 方式一：cURL

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Hello, BlueEagle!"}
    ],
    "temperature": 0.7
  }'
```

### 方式二：Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"  # 只需改这一行
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": "Hello, BlueEagle!"}
    ],
    temperature=0.7
)

print(response.choices[0].message.content)
```

### 方式三：Node.js

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',
  baseURL: 'https://ahg.codes/v1'  // 只需改这一行
});

const response = await client.chat.completions.create({
  model: 'gpt-4o',
  messages: [
    { role: 'user', content: 'Hello, BlueEagle!' }
  ],
  temperature: 0.7
});

console.log(response.choices[0].message.content);
```

### 方式四：Claude 模型调用

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

# 直接使用Claude模型，同样兼容OpenAI格式
response = client.chat.completions.create(
    model="claude-4-sonnet",
    messages=[
        {"role": "user", "content": "Hello from Claude via BlueEagle!"}
    ]
)

print(response.choices[0].message.content)
```

> 📖 更多示例代码请查看 [`examples/`](./examples/) 目录。

---

## 💰 充值与计费 | Pricing & Billing

### 计费说明

| 项目 | 说明 |
|------|------|
| **充值比例** | 1元人民币 = 1美元官方额度 |
| **消耗倍率** | 0.09x（官方价格的9%） |
| **计费方式** | 按量计费，用多少付多少 |
| **额度有效期** | 永久有效，不清零 |
| **最低充值** | 无最低限制 |

### 费用示例

以 **GPT-4o** 为例（官方定价：$5/1M input tokens, $15/1M output tokens）：

| 使用量 | 官方费用 | 蓝鹰AI网关费用 | 节省 |
|--------|----------|----------------|------|
| 1M input tokens | $5.00 (≈¥36) | **¥0.45** | **98.7%** |
| 1M output tokens | $15.00 (≈¥108) | **¥1.35** | **98.7%** |
| 日常使用（约100次对话/天） | ≈$15/月 (≈¥108) | **≈¥1.35/月** | **98.7%** |

> 💡 **实际到手价格 = 官方价格 × 0.09**，因为1元=1美元额度，所以直接按官方美元价格的9%以人民币支付。

---

## ⚔️ 竞品对比 | Comparison

| 特性 | 蓝鹰AI网关 | 官方直连 | 其他中转站 |
|------|-----------|----------|-----------|
| **价格倍率** | **0.09x** ✅ | 1x | 0.3x ~ 0.8x |
| **充值比例** | **1:1 (CNY:USD)** ✅ | 1:7+ | 1:5 ~ 1:8 |
| **号池质量** | **100%原生官方** ✅ | 100%官方 | 混合/共享/掺假 |
| **模型覆盖** | GPT + Claude + Gemini + ... | 单一厂商 | 部分模型 |
| **负载均衡** | 多账号智能均衡 | 单账号 | 无/简单轮询 |
| **故障切换** | 毫秒级自动切换 | 无 | 手动/无 |
| **OpenAI兼容** | ✅ 完全兼容 | — | 部分兼容 |
| **免费测试** | ✅ 注册即送 | 部分有 | 通常无 |
| **额度有效期** | **永不清零** ✅ | 按月计费 | 30天~90天 |

---

## 📞 联系与支持 | Contact & Support

- 🌐 **官方网站**：[https://ahg.codes](https://ahg.codes)
- 📧 **邮箱**：通过官网联系
- 💬 **技术支持**：注册后通过官网获取

---

## ⚠️ 免责声明 | Disclaimer

本项目为 **蓝鹰AI网关** 的宣传介绍仓库，旨在帮助开发者了解和使用该服务。

- 本仓库中展示的价格、模型列表等信息可能随时间变化，请以官网 [https://ahg.codes](https://ahg.codes) 为准
- 使用本服务时，请遵守相关AI模型的使用条款和当地法律法规
- 本仓库不存储任何用户数据，所有API调用均通过官方加密通道传输

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个 Star！**

**If this project helps you, please give it a ⭐!**

**[🚀 立即开始使用 | Start Now](https://ahg.codes)**

</div>
