# Self Involve Agent

一个清晰、精简的 Python Agent 项目骨架。项目基于 OpenAI Agents SDK，并通过
OpenAI 兼容的 Chat Completions 接口连接自定义模型服务。

## 项目结构

```text
.
├── scripts/
│   ├── setup.sh          # 创建虚拟环境并安装依赖
│   ├── run.sh            # 启动交互式 Agent
│   └── test.sh           # 运行测试
├── .codex/
│   ├── PROJECT.md        # Agent 可读取的项目上下文
│   └── OPTIMIZATION.md   # 持续优化方向与验证记录
├── AGENTS.md             # AI-native 迭代约定
├── src/self_involve_agent/
│   ├── agent.py          # 创建模型客户端和 Agent
│   ├── cli.py            # 命令行入口与对话循环
│   ├── config.py         # 环境变量配置
│   ├── session_recorder.py # Session 日志与 HTML 生成
│   ├── template_manager.py # 统一模板加载
│   ├── templates/
│   │   ├── system_prompt.md # 系统提示词
│   │   └── session.html     # Session 展示模板
│   └── tools.py          # Agent 工具
└── tests/
```

## 快速开始

1. 安装依赖：

   ```bash
   ./scripts/setup.sh
   ```

2. 创建本地配置：

   ```bash
   cp .env.example .env
   ```

3. 在 `.env` 中填写模型服务配置：

   ```dotenv
   LLM_BASE_URL=https://your-provider.example/v1
   LLM_API_KEY=your-api-key
   LLM_MODEL=your-model-name
   ```

4. 启动 Agent：

   ```bash
   ./scripts/run.sh
   ```

输入 `exit` 或 `quit` 结束对话。

## Session 记录

每次启动都会创建独立目录：

```text
data/sessions/<session_id>/
├── runtime.jsonl       # 运行开始、轮次、耗时、结果类型和错误类型
├── conversation.jsonl  # 用户和助手的对话内容
└── index.html          # 使用统一模板生成的 Session 页面
```

CLI 启动时会输出当前 `session_id` 和 HTML 路径。`data/` 只保存本地运行数据，
已加入 `.gitignore`。运行开始事件会记录系统提示词的 SHA-256 指纹，用于追溯
Session 实际使用的提示词版本，但不会复制完整提示词。

## 测试

```bash
./scripts/test.sh
```

密钥只应保存在本地 `.env` 中；该文件已加入 `.gitignore`。

## AI-native 迭代

仓库使用 `AGENTS.md` 向代码 Agent 提供持久规则，并使用 `.codex/PROJECT.md`
维护当前项目事实、`.codex/OPTIMIZATION.md` 持续记录有证据支持的优化方向。
每次迭代都应完成目标定义、最小实现、脚本验证和上下文同步闭环。
