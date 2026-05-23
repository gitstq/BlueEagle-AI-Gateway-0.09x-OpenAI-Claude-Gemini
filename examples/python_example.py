"""
BlueEagle AI Gateway - Python 示例
蓝鹰AI网关 Python 调用示例

支持模型：GPT-4o, Claude 4, Gemini 2.5 等
官方文档：https://ahg.codes
"""

from openai import OpenAI

# ============================================
# 配置 | Configuration
# ============================================
API_KEY = "YOUR_API_KEY"  # 替换为你的API Key | Replace with your API key
BASE_URL = "https://ahg.codes/v1"

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)


# ============================================
# 示例1：基础对话 | Basic Chat
# ============================================
def basic_chat():
    """基础对话示例"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "你是一个有帮助的AI助手。"},
            {"role": "user", "content": "你好，请介绍一下蓝鹰AI网关的核心优势。"}
        ],
        temperature=0.7,
        max_tokens=1000
    )
    print("GPT-4o 回复：")
    print(response.choices[0].message.content)
    print(f"\n消耗 tokens: {response.usage.total_tokens}")


# ============================================
# 示例2：Claude 模型调用 | Claude Model
# ============================================
def claude_chat():
    """Claude 模型调用示例"""
    response = client.chat.completions.create(
        model="claude-4-sonnet",
        messages=[
            {"role": "user", "content": "Write a short poem about AI."}
        ],
        temperature=0.8
    )
    print("Claude 4 Sonnet 回复：")
    print(response.choices[0].message.content)


# ============================================
# 示例3：Gemini 模型调用 | Gemini Model
# ============================================
def gemini_chat():
    """Gemini 模型调用示例"""
    response = client.chat.completions.create(
        model="gemini-2.5-pro",
        messages=[
            {"role": "user", "content": "Explain quantum computing in simple terms."}
        ],
        temperature=0.5
    )
    print("Gemini 2.5 Pro 回复：")
    print(response.choices[0].message.content)


# ============================================
# 示例4：流式输出 | Streaming
# ============================================
def streaming_chat():
    """流式输出示例"""
    print("流式输出 (GPT-4o)：")
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "用中文写一首关于春天的诗。"}
        ],
        stream=True
    )
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n")


# ============================================
# 示例5：多轮对话 | Multi-turn Conversation
# ============================================
def multi_turn_chat():
    """多轮对话示例"""
    messages = [
        {"role": "system", "content": "你是一个专业的翻译助手。"},
        {"role": "user", "content": "请将以下句子翻译成英文：人工智能正在改变世界。"},
    ]

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        temperature=0.3
    )

    assistant_reply = response.choices[0].message.content
    print(f"AI: {assistant_reply}")

    # 继续对话
    messages.append({"role": "assistant", "content": assistant_reply})
    messages.append({"role": "user", "content": "现在请翻译成日文。"})

    response2 = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        temperature=0.3
    )
    print(f"AI: {response2.choices[0].message.content}")


# ============================================
# 主函数 | Main
# ============================================
if __name__ == "__main__":
    print("=" * 50)
    print("🦅 蓝鹰AI网关 Python 示例")
    print("   BlueEagle AI Gateway Python Examples")
    print("=" * 50)
    print()

    # 运行示例（取消注释以运行）
    # basic_chat()
    # claude_chat()
    # gemini_chat()
    # streaming_chat()
    # multi_turn_chat()

    print("请取消注释上方函数调用来运行对应示例。")
    print("Uncomment the function calls above to run examples.")
    print(f"\n获取API Key: https://ahg.codes")
