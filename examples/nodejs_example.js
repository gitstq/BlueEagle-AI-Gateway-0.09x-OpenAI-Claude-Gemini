/**
 * BlueEagle AI Gateway - Node.js 示例
 * 蓝鹰AI网关 Node.js 调用示例
 *
 * 支持模型：GPT-4o, Claude 4, Gemini 2.5 等
 * 官方文档：https://ahg.codes
 */

import OpenAI from 'openai';

// ============================================
// 配置 | Configuration
// ============================================
const API_KEY = 'YOUR_API_KEY'; // 替换为你的API Key | Replace with your API key
const BASE_URL = 'https://ahg.codes/v1';

const client = new OpenAI({
  apiKey: API_KEY,
  baseURL: BASE_URL,
});

// ============================================
// 示例1：基础对话 | Basic Chat
// ============================================
async function basicChat() {
  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: '你是一个有帮助的AI助手。' },
      { role: 'user', content: '你好，请介绍一下蓝鹰AI网关的核心优势。' },
    ],
    temperature: 0.7,
    max_tokens: 1000,
  });

  console.log('GPT-4o 回复：');
  console.log(response.choices[0].message.content);
  console.log(`\n消耗 tokens: ${response.usage.total_tokens}`);
}

// ============================================
// 示例2：Claude 模型调用 | Claude Model
// ============================================
async function claudeChat() {
  const response = await client.chat.completions.create({
    model: 'claude-4-sonnet',
    messages: [
      { role: 'user', content: 'Write a short poem about AI.' },
    ],
    temperature: 0.8,
  });

  console.log('Claude 4 Sonnet 回复：');
  console.log(response.choices[0].message.content);
}

// ============================================
// 示例3：Gemini 模型调用 | Gemini Model
// ============================================
async function geminiChat() {
  const response = await client.chat.completions.create({
    model: 'gemini-2.5-pro',
    messages: [
      { role: 'user', content: 'Explain quantum computing in simple terms.' },
    ],
    temperature: 0.5,
  });

  console.log('Gemini 2.5 Pro 回复：');
  console.log(response.choices[0].message.content);
}

// ============================================
// 示例4：流式输出 | Streaming
// ============================================
async function streamingChat() {
  console.log('流式输出 (GPT-4o)：');
  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'user', content: '用中文写一首关于春天的诗。' },
    ],
    stream: true,
  });

  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content;
    if (content) {
      process.stdout.write(content);
    }
  }
  console.log('\n');
}

// ============================================
// 主函数 | Main
// ============================================
async function main() {
  console.log('='.repeat(50));
  console.log('🦅 蓝鹰AI网关 Node.js 示例');
  console.log('   BlueEagle AI Gateway Node.js Examples');
  console.log('='.repeat(50));
  console.log();

  // 运行示例（取消注释以运行）
  // await basicChat();
  // await claudeChat();
  // await geminiChat();
  // await streamingChat();

  console.log('请取消注释上方函数调用来运行对应示例。');
  console.log('Uncomment the function calls above to run examples.');
  console.log(`\n获取API Key: https://ahg.codes`);
}

main().catch(console.error);
