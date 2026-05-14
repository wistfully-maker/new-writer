# 🌸 故事花园

基于 Obsidian 双链 + 多专才 Agent 协作的百万字级网文创作系统。

## 系统概述

四个 Agent（Muse、Architect、Writer、Reader）通过两个 Workflow 协作完成从灵感到终稿的全流程创作。

### Agent 角色
- **Muse**：创意灵感生成器
- **Architect**：小说架构师，继承米二创作方法论
- **Writer**：小说家，专注场景创作
- **Reader**：普通读者，专注直觉评判

### 工作流
1. **纲生成 Workflow**：灵感 → 梗概 → 书纲 → 卷纲 → 细纲
2. **写作评审 Workflow**：章纲 → 写作 → L0检查 → 章节化 → L1评判 → L2卷评 → L3终审

## 目录结构

```
├── raw/                  # 人类原始输入
├── wiki/                 # 结构化创作卡片
├── chapters/             # 成品区
├── feedback/             # 读者评判报告
├── reference_library/    # 参考素材库
├── .claude/prompts/      # Agent Prompt 文件
├── 仪表盘.md             # Dataview 仪表盘
└── cost-log.md           # 成本追踪日志
```

## 硬性规定

- 全书 7 卷 × 20 章 × 3 场景 = 420 个场景
- 每章目标 10000 字，全书目标 140 万字
- 纲体系约 30 万字，占全书 21.7%

## 使用方式

1. 在 Obsidian 中打开此 Vault
2. 运行 Claude Code，开始 Workflow 1（纲生成）
3. 纲生成完成后，运行 Workflow 2（写作评审）
4. 通过仪表盘查看进度和成本

## 技能体系

### Architect Skills
- 常驻基础：master_blueprint、volume_design、thread_design、chapter_directing
- 进阶手动：naming_subtext、philosophy_integration

### Writer Skills
- 语言风格：mier_language_style、jiangnan_language_style（人类激活前不自主使用）

### 基础叙事法则（常驻）
- 悬念分层、对话潜台词、配角记忆、世界观释放、情绪循环、反套路
