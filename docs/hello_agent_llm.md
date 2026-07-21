
# HelloAgents 核心 LLM 层架构解析

整体结构是从外向内的三层设计：

```
HelloAgentsLLM (llm.py)        ← 统一接口，用户直接使用的入口
    ↓ 委托
BaseLLMAdapter (ABC)           ← 抽象基类，定义 invoke/stream/tool 三件套
    ↓ 实例化
OpenAIAdapter / AnthropicAdapter / GeminiAdapter  ← 各厂商的具体实现
```

---

## 1. llm_response.py — 统一响应对象

定义了 4 个 dataclass，作为所有适配器调用的出口标准化：

| 类 | 作用 |
|---|---|
| `ToolCall` | 工具调用：id / name / arguments |
| `LLMResponse` | 普通调用返回：content + usage + latency + reasoning_content（thinking model） |
| `LLMToolResponse` | 工具调用返回：content + tool_calls 列表 + usage |
| `StreamStats` | 流式调用结束后的统计信息 |

**核心思想**：不管底层调用哪个 API，返回给上层的数据结构完全一致。`LLMResponse.__str__()` 直接返回 content，保证向后兼容。

---

## 2. llm_adapters.py — 适配器模式

`BaseLLMAdapter` 是一个抽象基类，定义了三个抽象方法：

- `invoke()` — 一次性获取完整回复
- `stream_invoke()` — 流式返回文本片段生成器
- `invoke_with_tools()` — 工具调用（Function Calling）

外加一个 `create_client()` 抽象方法，子类负责创建各自的 SDK 客户端。

三个具体适配器：

| 适配器 | 检测条件 | 特点 |
|---|---|---|
| `OpenAIAdapter` | 默认 | 直接调用 OpenAI SDK；处理 thinking model（o1 / deepseek-reasoner）的 reasoning_content 字段 |
| `AnthropicAdapter` | base_url 含 anthropic.com | 消息格式转换：system 消息独立、tool_use / tool_result 块、schema 转换 |
| `GeminiAdapter` | base_url 含 googleapis.com | 角色映射（assistant → model）、Content / Part 结构适配 |

`create_adapter()` 工厂函数（第 860 行）：根据 base_url 自动选择适配器，其他情况默认用 OpenAI 适配器（因为兼容 DeepSeek、Qwen、Kimi、智谱等所有 OpenAI 格式接口）。

---

## 3. llm.py — 统一客户端 HelloAgentsLLM

这是用户直接使用的入口类，封装了适配器的细节。

**初始化**（第 28 行）：

- 参数优先级：传入 > 环境变量（`LLM_MODEL_ID` / `LLM_API_KEY` / `LLM_BASE_URL` / `LLM_TIMEOUT`）
- 自动创建适配器（`create_adapter`）

**四种调用模式**：

| 方法 | 同步/异步 | 流式 | 用途 |
|---|---|---|---|
| `think()` | 同步 | 是 | 主要方法，流式打印 + yield |
| `invoke()` | 同步 | 否 | 获取完整 LLMResponse |
| `invoke_with_tools()` | 同步 | 否 | 工具调用，返回 LLMToolResponse |
| `ainvoke()` | 异步 | 否 | 线程池包装同步 invoke |
| `astream_invoke()` | 异步 | 是 | 真正的异步流式（走 adapter 的 async 实现） |
| `ainvoke_with_tools()` | 异步 | 否 | 线程池包装同步 invoke_with_tools |

`think()` 和 `stream_invoke()` 的区别：`think()` 是面向用户的叫法（带打印），`stream_invoke()` 是保持向后兼容的别名。

**Thinking Model 支持**：在 `BaseLLMAdapter._is_thinking_model()` 中检测 reasoner / o1 / o3 / thinking 关键字，适配器和客户端都会额外提取 reasoning_content。

---

## 4. message.py — 消息系统

简单的 `Message` 类（继承 Pydantic BaseModel）：

- 角色类型：`user` / `assistant` / `system` / `tool` / `summary`
- `to_dict()` 输出 OpenAI API 格式
- `to_text()` 格式化为 `[role] content` 用于上下文构建

---

## 5. lifecycle.py — 生命周期事件系统

定义了 12 种事件类型（`EventType`），覆盖 Agent 完整生命周期：

```
AGENT_START → STEP_START → LLM_START → LLM_CHUNK → LLM_FINISH → STEP_FINISH → AGENT_FINISH
                                                ↓
                                          TOOL_CALL → TOOL_RESULT
                                          TOOL_ERROR
                                          THINKING / REFLECTION / PLAN
```

`AgentEvent` 是所有事件的统一数据结构，`LifecycleHook` 是异步钩子函数签名，`ExecutionContext` 是执行过程中传递的上下文（步骤计数、token 累计等）。

---

## 6. agent.py — Agent 基类

`Agent` 是一个抽象基类，核心方法 `run(input_text)` 需要子类实现。它集成了大量能力：

- **上下文工程**：HistoryManager + ObservationTruncator + TokenCounter，支持智能摘要压缩
- **可观测性**：TraceLogger，JSONL + HTML 输出
- **工具管理**：ToolRegistry 集成，`_build_tool_schemas()` 构建 JSON Schema
- **会话持久化**：SessionStore，支持保存 / 加载 / 列出
- **子代理机制**：`run_as_subagent()` 上下文隔离模式
- **内置工具**：TaskTool（子代理）、TodoWriteTool、DevLogTool 的自动注册
- **异步生命周期**：`arun()` + `arun_stream()` + 事件钩子系统

---

## 7. config.py — 配置管理

基于 Pydantic BaseModel，覆盖几乎所有功能的配置项：上下文窗口大小、压缩阈值、trace 开关、会话持久化、子代理配置、熔断器、流式输出等。

---

## 8. exceptions.py — 异常体系

简单的分层异常类：

```
HelloAgentsException
├── LLMException
├── AgentException
├── ToolException
└── ConfigException
```

---

## 总结

> HelloAgents 的核心设计是**适配器模式 + 统一接口**，通过 `HelloAgentsLLM` 屏蔽底层 LLM 差异，通过 `Agent` 基类封装上下文管理、工具调用、可观测性等通用能力，子类只需实现 `run()` 方法即可得到一套完整的 Agent 框架。
