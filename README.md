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

## 测试

```bash
./scripts/test.sh
```

密钥只应保存在本地 `.env` 中；该文件已加入 `.gitignore`。

## AI-native 迭代

仓库使用 `AGENTS.md` 向代码 Agent 提供持久规则，并使用 `.codex/PROJECT.md`
维护当前项目事实、`.codex/OPTIMIZATION.md` 持续记录有证据支持的优化方向。
每次迭代都应完成目标定义、最小实现、脚本验证和上下文同步闭环。
