#!/bin/bash
# ============================================
# BlueEagle AI Gateway - cURL 示例
# 蓝鹰AI网关 cURL 调用示例
#
# 支持模型：GPT-4o, Claude 4, Gemini 2.5 等
# 官方文档：https://ahg.codes
# ============================================

# 配置 | Configuration
API_KEY="YOUR_API_KEY"  # 替换为你的API Key | Replace with your API key
BASE_URL="https://ahg.codes/v1"

echo "🦅 蓝鹰AI网关 cURL 示例 | BlueEagle AI Gateway cURL Examples"
echo "============================================================"
echo ""

# ============================================
# 示例1：GPT-4o 基础对话
# ============================================
echo ">>> 示例1: GPT-4o 基础对话"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Hello, BlueEagle!"}
    ],
    "temperature": 0.7
  }' | python3 -m json.tool 2>/dev/null || echo "请安装 python3 或直接查看原始JSON输出"

echo ""
echo "============================================================"
echo ""

# ============================================
# 示例2：Claude 4 Sonnet
# ============================================
echo ">>> 示例2: Claude 4 Sonnet"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-4-sonnet",
    "messages": [
      {"role": "user", "content": "Write a haiku about technology."}
    ],
    "temperature": 0.8
  }' | python3 -m json.tool 2>/dev/null || echo "请安装 python3 或直接查看原始JSON输出"

echo ""
echo "============================================================"
echo ""

# ============================================
# 示例3：Gemini 2.5 Pro
# ============================================
echo ">>> 示例3: Gemini 2.5 Pro"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "What is the future of AI?"}
    ],
    "temperature": 0.5
  }' | python3 -m json.tool 2>/dev/null || echo "请安装 python3 或直接查看原始JSON输出"

echo ""
echo "============================================================"
echo ""

# ============================================
# 示例4：流式输出
# ============================================
echo ">>> 示例4: GPT-4o 流式输出 (Streaming)"
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "用中文写一首关于春天的诗。"}
    ],
    "stream": true
  }'

echo ""
echo "============================================================"
echo ""
echo "获取API Key: https://ahg.codes"
