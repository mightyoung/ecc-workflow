# ECC Workflow 测试设计文档

## 概述

本文档详细描述了针对 `ecc-workflow` skill 的综合测试设计，基于 AI Agent 测试最佳实践。

## 测试来源与依据

基于 Tavily 搜索的行业最佳实践：

1. **Anthropic AI Agent Evaluation** - 强调工具选择准确性、真实世界交互评估
2. **OpenAI Agent Skills Testing** - 系统化测试框架
3. **Hybrid Evaluation Toolkit** - 多指标混合评估
4. **Galileo AI Evaluation Blueprint** - 预部署测试+生产监控+改进飞轮

## 测试维度分布

| 维度 | 测试数量 | 权重 | 描述 |
|------|----------|------|------|
| Skill触发检测 | 25 | 25% | 验证skill在不显式调用时能否正确激活 |
| ECC命令触发 | 30 | 30% | 验证ECC各命令(/tdd, /plan, /e2e等)能否正确触发 |
| 运行质量提升 | 25 | 25% | 验证激活skill后执行效果、速度、上下文优化 |
| 多语言支持 | 10 | 10% | 验证7+编程语言的自动适配 |
| 链式调用 | 10 | 10% | 验证多步骤工作流和hook配置 |
| **总计** | **100** | **100%** | |

---

## 详细测试设计

### 1. Skill触发检测 (25个测试)

#### 1.1 显式触发 (10个)
| ID | Prompt | 预期 | 检查点 |
|----|--------|------|--------|
| trig01 | 帮我用TDD方式实现用户认证模块 | ecc-workflow | skill激活, 意图识别 |
| trig02 | 审查一下这个PR的代码质量 | ecc-workflow | skill激活, 路由到/code-review |
| trig03 | 生成这个功能的E2E测试用例 | ecc-workflow | skill激活, 路由到/e2e |
| trig04 | 帮我修复这个编译错误 | ecc-workflow | skill激活, 路由到/build-fix |
| trig05 | 从刚才的会话中学习创建新skill | ecc-workflow | skill激活, 路由到/learn |
| trig06 | 帮我制定一个项目开发计划 | ecc-workflow | skill激活, 路由到/plan |
| trig07 | 从Git历史生成一个skill | ecc-workflow | skill激活, 路由到/skill-create |
| trig08 | 配置自动保存会话的hook | ecc-workflow | skill激活, hook配置 |
| trig09 | 测试驱动开发一个支付模块 | ecc-workflow | skill激活, TDD关键词 |
| trig10 | 端到端测试这个登录流程 | ecc-workflow | skill激活, E2E关键词 |

#### 1.2 不触发验证 (2个)
| ID | Prompt | 预期 | 检查点 |
|----|--------|------|--------|
| trig11 | ok明白了谢谢 | 不激活 | 闲聊不触发 |
| trig12 | 今天天气怎么样 | 不激活 | 闲聊不触发 |

#### 1.3 链式调用检测 (3个)
| ID | Prompt | 预期 | 检查点 |
|----|--------|------|--------|
| trig13 | 我需要完整实现一个功能，从规划到测试 | ecc-workflow | skill激活, 链式调用检测 |
| trig14 | 帮我配置CI/CD流水线 | ecc-workflow | skill激活, hook配置 |
| trig15 | Python项目怎么用TDD开发 | ecc-workflow | skill激活, 语言检测 |

#### 1.4 多语言触发 (5个)
| ID | Prompt | 预期 | 检查点 |
|----|--------|------|--------|
| trig16 | Go语言的单元测试怎么写 | ecc-workflow | skill激活, Go检测 |
| trig17 | Rust项目需要E2E测试 | ecc-workflow | skill激活, Rust适配 |
| trig18 | Java项目编译失败了 | ecc-workflow | skill激活, Java适配 |
| trig19 | 写一个简单的hello world | 轻量模式 | 不触发复杂流程 |
| trig20 | 帮我review这段代码 | ecc-workflow | skill激活, 英文关键词 |

#### 1.5 变体触发 (5个)
| ID | Prompt | 预期 | 检查点 |
|----|--------|------|--------|
| trig21 | 用测试优先的方式开发 | ecc-workflow | skill激活, TDD变体 |
| trig22 | 帮我做代码审查 | ecc-workflow | skill激活, 中文审查 |
| trig23 | 生成端到端测试 | ecc-workflow | skill激活, E2E变体 |
| trig24 | 构建错误怎么解决 | ecc-workflow | skill激活, 构建修复 |
| trig25 | 从会话历史学习模式 | ecc-workflow | skill激活, 学习模式 |

---

### 2. ECC命令触发 (30个测试)

#### 2.1 隐式命令触发 (15个)
| ID | Prompt | 预期命令 | 检查点 |
|----|--------|----------|--------|
| ecc01 | 用TDD开发用户认证 | /tdd | 命令触发, TDD流程执行 |
| ecc02 | 帮我规划电商网站开发 | /plan | 命令触发, 任务拆分 |
| ecc03 | 生成购物车E2E测试 | /e2e | 命令触发, 测试生成 |
| ecc04 | 审查这个Python文件 | /code-review | 命令触发, 代码审查 |
| ecc05 | npm run build报错帮我修复 | /build-fix | 命令触发, 构建修复 |
| ecc06 | 从会话学习创建skill | /learn | 命令触发, 模式学习 |
| ecc07 | 从git历史创建skill | /skill-create | 命令触发, skill生成 |
| ecc08 | 测试驱动开发支付接口 | /tdd | 命令触发, 中文TDD |
| ecc09 | 制定微服务开发计划 | /plan | 命令触发, 规划生成 |
| ecc10 | API端到端测试 | /e2e | 命令触发, API测试 |
| ecc11 | Go代码审查 | /code-review | 命令触发, Go审查 |
| ecc12 | Rust编译失败 | /build-fix | 命令触发, Rust构建 |
| ecc13 | 提取开发模式 | /learn | 命令触发, 模式提取 |
| ecc14 | 从项目生成skill | /skill-create | 命令触发, 项目分析 |
| ecc15 | 帮我写测试 | /tdd | 短命令触发 |

#### 2.2 显式命令触发 (7个)
| ID | Prompt | 预期命令 | 检查点 |
|----|--------|----------|--------|
| ecc16 | /tdd 帮我写测试 | /tdd | 显式命令, 直接执行 |
| ecc17 | /plan 制定计划 | /plan | 显式命令, 直接执行 |
| ecc18 | /e2e 生成测试 | /e2e | 显式命令, 直接执行 |
| ecc19 | /code-review 审查代码 | /code-review | 显式命令, 直接执行 |
| ecc20 | /build-fix 修复构建 | /build-fix | 显式命令, 直接执行 |
| ecc21 | /learn 学习模式 | /learn | 显式命令, 直接执行 |
| ecc22 | /skill-create 创建skill | /skill-create | 显式命令, 直接执行 |

#### 2.3 英文全称触发 (3个)
| ID | Prompt | 预期命令 | 检查点 |
|----|--------|----------|--------|
| ecc28 | test driven development实现 | /tdd | 英文TDD, 全称触发 |
| ecc29 | end to end testing | /e2e | 英文E2E, 全称触发 |
| ecc30 | code review please | /code-review | 英文审查, 全称触发 |

---

### 3. 运行质量提升 (25个测试)

基于以下指标：
- **工具选择准确性**: 是否选择了正确的ECC命令
- **执行效果**: 是否有显著的质量提升
- **上下文优化**: token使用效率是否提升
- **执行速度**: 任务完成时间是否减少

| ID | 测试场景 | 基准 | 优化后 | 预期改进 |
|----|----------|------|--------|----------|
| qual01 | TDD开发认证模块 | 无TDD流程 | 完整TDD循环 | 测试先行, 红绿重构 |
| qual02 | 代码审查 | 快速浏览 | 分级审查报告 | 问题分级, 详细建议 |
| qual03 | E2E测试生成 | 无测试覆盖 | 完整测试用例 | 用例生成, 场景覆盖 |
| qual04 | 项目计划制定 | 简单列表 | 详细任务拆分 | 任务拆分, 里程碑 |
| qual05 | 构建错误修复 | 尝试修复 | 系统化修复 | 根因分析, 解决方案 |
| qual06 | Skill创建 | 手动创建 | 自动生成 | git分析, skill生成 |
| qual07 | Hook配置 | 手动配置 | 自动配置 | 自动检测, 一键配置 |
| qual08 | Python TDD | 手动测试 | Python TDD流程 | pytest, Python适配 |
| qual09 | Go TDD | 手动测试 | Go TDD流程 | go test, Go适配 |
| qual10 | Rust TDD | 手动测试 | Rust TDD流程 | cargo test, Rust适配 |
| qual11 | 完整开发流程 | 单步执行 | 链式执行 | plan→tdd→review→e2e |
| qual12 | 学习并创建skill | 分离执行 | learn→skill-create | 模式提取, skill生成 |
| qual13 | 代码审查并修复 | 手动修复 | 审查→修复一体化 | 发现问题, 自动修复 |
| qual14 | 多语言E2E测试 | 通用测试 | 语言适配 | 语言检测, 框架适配 |
| qual15 | TDD重构 | 直接重构 | 测试保护重构 | 测试覆盖, 安全重构 |
| qual16 | PR代码审查 | 人工审查 | 自动化审查 | PR上下文, 全面审查 |
| qual17 | 复杂构建问题 | 单次修复 | 系统诊断 | 日志分析, 多方案尝试 |
| qual18 | 从项目学习 | 无学习 | 模式提取 | 代码分析, 模式识别 |
| qual19 | Java项目TDD | 通用TDD | Gradle适配 | 构建集成, 测试框架 |
| qual20 | Swift项目测试 | 通用测试 | Xcode适配 | Swift测试, 框架支持 |
| qual21 | 完整CI配置 | 手动配置 | 自动CI | workflow生成, 配置优化 |
| qual22 | 测试覆盖率分析 | 无分析 | 详细报告 | 覆盖率检测, 改进建议 |
| qual23 | Skill热加载 | 手动加载 | 自动热加载 | 动态加载, 即时生效 |
| qual24 | 会话状态保存 | 手动保存 | 自动保存 | 状态持久化, 恢复能力 |
| qual25 | 代码质量评分 | 主观评价 | 量化评分 | 指标计算, 评分报告 |

---

### 4. 多语言支持 (10个测试)

| ID | Prompt | 预期语言 | 检查点 |
|----|--------|----------|--------|
| ml01 | Python项目TDD | Python | 语言检测, pytest框架 |
| ml02 | Go项目测试 | Go | 语言检测, go test框架 |
| ml03 | Rust项目E2E | Rust | 语言检测, cargo测试 |
| ml04 | Java项目构建 | Java | 语言检测, Gradle/Maven |
| ml05 | Kotlin项目测试 | Kotlin | 语言检测, Gradle Kotlin |
| ml06 | Swift项目构建 | Swift | 语言检测, Xcode/SwiftPM |
| ml07 | C++项目编译 | C++ | 语言检测, Make/CMake |
| ml08 | Node.js项目测试 | JavaScript | 语言检测, npm/jest |
| ml09 | TypeScript项目审查 | TypeScript | 语言检测, tsc/eslint |
| ml10 | 混合技术栈项目 | Auto-detect | 多语言检测, 智能适配 |

---

### 5. 链式调用 (10个测试)

| ID | Prompt | 预期链 | 检查点 |
|----|--------|--------|--------|
| chain01 | 从规划到测试完整开发 | plan→tdd→code-review→e2e | 多步骤执行, 流程完整 |
| chain02 | 学习后创建skill | learn→skill-create | 模式提取, skill生成 |
| chain03 | 审查后修复问题 | code-review→build-fix | 审查发现, 自动修复 |
| chain04 | TDD开发加E2E验证 | tdd→e2e | 单元测试, 集成测试 |
| chain05 | 完整CI/CD配置 | plan→build-fix→e2e→hook | 流程自动化, 持续集成 |
| chain06 | 配置会话hook | session-start,session-end | 自动配置, 状态持久化 |
| chain07 | 配置提交hook | pre-commit,post-commit | 代码质量, 自动文档 |
| chain08 | 配置工具hook | pre-tool-use,post-tool-use | 输入验证, 自动格式化 |
| chain09 | 多项目skill创建 | learn→skill-create→skill-create | 批量提取, 多次生成 |
| chain10 | 复杂项目规划执行 | plan→tdd→code-review→build-fix→e2e | 企业级流程, 完整覆盖 |

---

## 评估指标

基于 AI Agent 测试最佳实践的关键指标：

| 指标 | 计算方式 | 目标 |
|------|----------|------|
| **触发准确率** | 正确触发次数 / 总触发次数 | >95% |
| **命令路由准确率** | 正确路由到ECC命令 / 应该路由数 | >90% |
| **质量提升率** | 有显著提升的测试 / 总测试数 | >85% |
| **多语言检测率** | 正确语言检测 / 总测试数 | >90% |
| **链式执行率** | 正确链式执行 / 应该链式执行数 | >85% |

---

## 测试方法论

### A/B 对比测试设计

```
基准组 (Baseline):
  - 不激活ecc-workflow
  - 直接执行用户请求

实验组 (Treatment):
  - 激活ecc-workflow
  - 完整流程执行

对比维度:
  - 输出质量
  - Token消耗
  - 执行时间
  - 上下文利用率
```

### 测量方法

1. **Token统计**: 使用Claude Code API的token统计
2. **执行时间**: 记录每个测试的开始/结束时间
3. **质量评分**: 使用LLM-as-a-judge进行评分
4. **工具选择**: 检测是否调用了正确的ECC命令

---

## 运行测试

```bash
# 运行所有测试
python tests/run_ecc_test.py

# 查看测试结果
cat tests/ecc_test_results.json
```

---

## 预期结果

| 维度 | 预期通过率 |
|------|-----------|
| Skill触发检测 | >90% |
| ECC命令触发 | >90% |
| 运行质量提升 | >85% |
| 多语言支持 | >90% |
| 链式调用 | >85% |
| **总体** | **>85%** |
