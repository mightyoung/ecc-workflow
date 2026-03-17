---
name: ecc-workflow
description: |
  整合 everything-claude-code (ECC) 工作流的自动化 skill。
  当用户想要使用 Claude Code 进行 TDD 开发、代码审查、E2E 测试、构建修复、
  学习模式或 skill 创建时自动触发。
  特别适用于需要自动化工作流、多语言后端支持、hook 配置的场景。
  使用这个 skill 当用户提到: /tdd, /plan, /e2e, /code-review, /build-fix,
  /learn, /skill-create, TDD, 代码审查, E2E测试, 学习模式,
  或者需要自动配置 hooks 和 skills 的场景。
---

# ECC Workflow - Everything Claude Code 工作流自动化

## 概述

这个 skill 整合了 everything-claude-code 的核心命令和工作流，提供统一的自动化入口。

## 核心功能

### 1. 意图识别与路由

基于用户输入自动识别意图并路由到对应的 ECC 命令：

| 用户意图 | 路由到 | 说明 |
|---------|--------|------|
| TDD, 测试驱动, 写测试 | `/tdd` | TDD 开发工作流 |
| 规划, 计划, 拆分任务 | `/plan` | 实施规划 |
| E2E, 端到端测试 | `/e2e` | E2E 测试生成与运行 |
| 代码审查, review, 审查 | `/code-review` | 代码质量审查 |
| 构建错误, 编译失败 | `/build-fix` | 构建错误修复 |
| 学习, 从会话中学习 | `/learn` | 模式提取与学习 |
| 创建 skill, skill 创建 | `/skill-create` | 从 git 历史生成 skill |
| 持续集成, CI | `hook` 配置 | 自动 hook 设置 |

### 2. 工作流链式调用

支持多步骤链式执行：

```markdown
## 链式调用模式

### 开发流程链
1. 规划 → TDD → 代码审查 → E2E
2. 规划 → TDD → 构建修复 → E2E

### 学习流程链
1. 学习模式 → Skill 创建 → Skill 热加载
2. 会话保存 → 模式提取 → Skill 优化
```

### 3. Hook 自动配置

根据任务类型自动配置 hooks：

| 场景 | Hook 类型 | 配置 |
|------|----------|------|
| 每次会话开始 | session-start | 自动加载项目上下文 |
| 每次会话结束 | session-end | 自动保存会话状态 |
| 提交前 | pre-commit | 代码质量检查 |
| 提交后 | post-commit | 自动更新文档 |
| 工具使用前 | pre-tool-use | 输入验证 |
| 工具使用后 | post-tool-use | 自动格式化 |

### 4. Skill 热加载

支持动态加载和更新 skills：

```markdown
## Skill 管理命令

- `/skill-create` - 从 git 历史创建 skill
- `/skill-health` - 检查 skill 健康状态
- `instinct-import` - 导入 skill
- `instinct-export` - 导出 skill
```

### 5. 多语言后端支持

自动检测项目语言并使用对应的命令：

| 语言 | 构建命令 | 测试命令 | 审查命令 |
|------|---------|---------|---------|
| Python | `python-build` | `python-testing` | `python-review` |
| Go | `go-build` | `go-test` | `go-review` |
| Rust | `rust-build` | `rust-test` | `rust-review` |
| C++ | `cpp-build` | `cpp-test` | `cpp-review` |
| Java | `gradle-build` | `java-testing` | `java-review` |
| Kotlin | `kotlin-build` | `kotlin-testing` | `kotlin-review` |
| Swift | `swift-build` | `swift-testing` | `swift-review` |

## 使用方式

### 基础用法

**触发 TDD 工作流：**
```
用户: 帮我用 TDD 方式实现用户认证模块
→ 路由到: /tdd
→ 执行 TDD 流程
```

**触发代码审查：**
```
用户: 帮我审查一下这个 PR
→ 路由到: /code-review
→ 执行代码审查流程
```

**链式调用：**
```
用户: 我需要完整实现一个功能，从规划到测试
→ 检测到多步骤需求
→ 链式执行: /plan → /tdd → /code-review → /e2e
```

### 自动检测场景

**Hook 配置：**
```
用户: 帮我配置自动保存会话的 hook
→ 检测到 hook 配置需求
→ 自动配置 session-start/session-end hooks
```

**Skill 热加载：**
```
用户: 从刚才的会话中学习创建一个 skill
→ 检测到学习需求
→ 链式执行: /learn → /skill-create
```

## 命令映射参考

### 核心命令 (commands/)

| 命令文件 | 功能 | 触发关键词 |
|---------|------|----------|
| `tdd.md` | TDD 工作流 | TDD, 测试驱动 |
| `plan.md` | 实施规划 | 规划, 计划 |
| `e2e.md` | E2E 测试 | E2E, 端到端 |
| `code-review.md` | 代码审查 | 审查, review |
| `build-fix.md` | 构建修复 | 构建错误, 编译失败 |
| `learn.md` | 模式学习 | 学习, 从会话学习 |
| `skill-create.md` | Skill 创建 | 创建 skill |

### Hook 类型 (hooks/)

| Hook 文件 | 触发时机 | 功能 |
|----------|---------|------|
| `session-start` | 会话开始 | 加载上下文 |
| `session-end` | 会话结束 | 保存状态 |
| `pre-commit` | 提交前 | 质量检查 |
| `post-commit` | 提交后 | 更新文档 |

## 配置选项

### 运行时配置

通过环境变量控制：

```bash
# Hook 配置级别
ECC_HOOK_PROFILE=minimal|standard|strict

# 禁用特定 hooks
ECC_DISABLED_HOOKS=session-start,pre-tool-use

# 指定包管理器
CLAUDE_PACKAGE_MANAGER=npm|pnpm|yarn|bun
```

### 项目级别配置

在项目根目录创建 `.eccrc`：

```json
{
  "hooks": {
    "enabled": ["session-start", "session-end"],
    "disabled": []
  },
  "commands": {
    "defaultLanguage": "auto"
  },
  "workflows": {
    "defaultChain": ["plan", "tdd", "code-review", "e2e"]
  }
}
```

## 故障排查

### 常见问题

**Q: 命令不触发**
- 检查是否安装了 everything-claude-code plugin
- 确认命令格式正确: `/tdd` 而不是 `tdd`

**Q: Hook 不生效**
- 检查 `~/.claude/settings.json` 中的 hook 配置
- 验证 hook 脚本路径正确

**Q: Skill 热加载失败**
- 确认 skill 格式符合规范
- 检查 skill 路径是否在配置中

## 延伸阅读

- [everything-claude-code 官方文档](https://github.com/affaan-m/everything-claude-code)
- [CLAUDE.md 配置指南](./CLAUDE.md)
- [Hook 运行时控制](./hooks/README.md)
