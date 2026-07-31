# 项目上下文

更新日期：2026-07-31

## 项目目标

构建一个清晰、精简、可持续演进的 Agent 基础项目，通过 OpenAI 兼容接口连接模型服务。

## 当前架构

```text
环境变量
  └── Settings
        └── AsyncOpenAI 客户端
              └── OpenAIChatCompletionsModel
                    └── Agent + Tools + 系统提示词模板
                          └── Runner + CLI
                                └── SessionRecorder
                                      ├── runtime.jsonl
                                      ├── conversation.jsonl
                                      └── index.html
```

- `config.py`：读取并校验模型配置。
- `agent.py`：创建模型客户端和 Agent。
- `tools.py`：定义可供 Agent 调用的本地工具。
- `template_manager.py`：统一加载系统提示词和 HTML 模板。
- `session_recorder.py`：分离运行事实与对话日志，并生成静态 HTML。
- `cli.py`：维护当前进程内的对话历史、命令行交互和 Session 生命周期。

## 当前约束

- 模型服务必须兼容 OpenAI Chat Completions 接口。
- 必需配置为 `LLM_BASE_URL`、`LLM_API_KEY`、`LLM_MODEL`。
- 系统提示词由 `templates/system_prompt.md` 统一管理。
- 每次运行在 `data/sessions/<session_id>/` 生成运行日志、对话日志和 HTML。
- 运行日志记录系统提示词 SHA-256 指纹，不复制完整提示词。
- 日志会持久保存，但对话历史仍只在进程内使用，尚不支持恢复 Session。
- 当前仅包含无副作用的本地时间工具。
- `data/` 由 Git 忽略；模型密钥不得进入 Git、日志或 `.codex/`。

## 已验证基线

- `./scripts/setup.sh` 可创建环境并安装依赖。
- `./scripts/test.sh` 当前通过 5 个单元测试。
- 缺少模型配置时，CLI 会列出具体缺失项并安全退出。
- 已通过真实模型接口完成普通问答和 `current_time` 工具调用验证。
- 本地 `.env` 已确认被 Git 忽略，验证过程未输出或提交密钥。
- 真实 Session `20260731T152426-e3355313` 已生成两类 JSONL 和独立 HTML，
  且敏感字段扫描通过。

## 变更同步规则

当模块职责、配置项、启动方式、外部依赖或已验证能力发生变化时，同步更新本文件。
