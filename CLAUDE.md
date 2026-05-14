# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

这是一个基于 Obsidian 双链 + 多专才 Agent 协作的百万字级网文创作系统。四个 Agent（Muse、Architect、Writer、Reader）通过两个 Workflow 协作完成从灵感到终稿的全流程创作。

## 硬性数字规定

| 参数 | 规定值 |
|------|--------|
| 全书大卷数 | 7卷 |
| 每卷章数 | 20章 |
| 每章目标字数 | 10000字 |
| 全书目标总字数 | 140万字 |
| 核心谜团洋葱层数 | 4层 |
| 暗线条数 | 2条 |
| 跨卷线条数 | 2条 |
| 主角团人数 | 4人（含主角） |
| 重要配角数 | 6人 |
| 反派体系人数 | 4人 |
| 势力数量 | 4个 |
| 每卷事件组数 | 4个 |
| 每事件组覆盖章数 | 5章 |
| 每事件组场景数 | 15个 |
| 每章场景数 | 3个 |
| 每卷回收伏笔数 | 3个 |
| 每卷新埋伏笔数 | 4个（小钩子2个+中期伏笔1个+闲棋1个） |
| 每场景多重功能 | ≥2项 |
| 卷末钩子数 | 3个（动作+智力+情感） |
| 书纲字数 | 10000字 |
| 单卷卷纲字数 | 4000字 |
| 单事件组细纲字数 | 2000字 |
| 单场景章纲字数 | 500字 |

## 目录结构

```
你的小说Vault/
├── raw/                              # 人类原始输入（灵感、梗概、项目配置）
│   ├── 项目配置.md
│   ├── 梗概.md                       # idea_to_synopsis 生成
│   └── 灵感-*.md                     # Muse Agent 生成
│
├── wiki/                             # 结构化创作卡片（Agent 读写）
│   ├── 书级总纲/
│   │   └── 全景图.md                 # 书纲 Workflow 产出
│   ├── 网络/                         # 四大核心网络文件
│   │   ├── 人物关系网.md
│   │   ├── 伏笔依赖网.md
│   │   ├── 势力制衡网.md
│   │   └── 信息差矩阵.md
│   ├── 卷宗/
│   │   ├── 第1卷详细设计.md          # volume_design 产出
│   │   ├── 第1卷细纲.md              # 细纲 产出
│   │   ├── 第1卷总结.md              # volume_summary 产出
│   │   └── ...
│   ├── 章节/                         # 章节化后的成品
│   │   ├── 第1章.md
│   │   └── ...
│   ├── 人物/                         # 人物卡
│   │   ├── 主角.md
│   │   └── ...
│   ├── 情节/                         # 场景卡
│   │   ├── 场景-01.md
│   │   └── ...
│   ├── 结构/                         # 大纲卡、伏笔卡
│   │   ├── 大纲卡.md
│   │   └── ...
│   ├── 世界观/                       # 设定卡
│   │   └── ...
│   └── 风格/                         # 风格指南、技能约束
│       ├── 风格指南.md
│       ├── 技能约束.md
│       └── 硬约束.md
│
├── chapters/                         # 成品区（按卷分目录）
│   ├── 卷1/
│   ├── 卷2/
│   └── ...
│
├── feedback/                         # 读者评判报告
│   ├── L0-场景XX-轻量检查.md
│   ├── L1-第X组场景报告.md
│   ├── L2-第N卷审查报告.md
│   └── L3-终审报告.md
│
├── reference_library/                # 参考素材库
│   ├── skills/                       # 所有 Skill 卡
│   ├── materials/                    # 原始素材
│   ├── templates/                    # Skill 卡模板
│   └── README.md
│
├── .claude/                          # Claude Code 配置
│   └── prompts/
│       ├── muse.md
│       ├── architect.md
│       ├── writer.md
│       └── reader.md
│
├── docs/                             # 设计文档
├── 仪表盘.md                         # Dataview 仪表盘
├── cost-log.md                       # 成本追踪日志
├── CLAUDE.md                         # 系统总控
└── README.md                         # 项目说明
```

## Agent 角色

### Muse（灵感生成 Agent）
- 位置：`.claude/prompts/muse.md`
- 职责：生成创意灵感，使用跨体裁概念嫁接和经典结构反向两种机制
- 产出：`raw/灵感-*.md`

### Architect（架构师 Agent）
- 位置：`.claude/prompts/architect.md`
- 职责：梗概扩写、书纲生成、卷纲设计、细纲生成、章纲生成、网络文件维护
- 核心心法：米二创作五诀（无闲笔、信息差博弈、代价前置、群像引擎、卷末多层钩子）
- 产出：`raw/梗概.md`、`wiki/书级总纲/全景图.md`、`wiki/卷宗/`、`wiki/情节/`

### Writer（作家 Agent）
- 位置：`.claude/prompts/writer.md`
- 职责：根据章纲创作场景初稿
- 五大写作原则：成为人物、每句有功能、沉默有力、拒绝AI腔、对话是博弈
- 产出：场景卡中的 `## 初稿` 部分

### Reader（读者 Agent）
- 位置：`.claude/prompts/reader.md`
- 职责：四级评判（L0/L1/L2/L3）
- 评判准则：直觉驱动，不分析技巧，只报告感受
- 产出：`feedback/` 目录下的评判报告

## 工作流

### Workflow 1：纲生成 Workflow

1. **[Muse] 灵感生成** → 生成3个创意，等待人类选择
2. **[Architect] idea_to_synopsis** → 将灵感扩展为梗概，写入 `raw/梗概.md`
3. **[Architect] 书纲生成（三组分组确认）**
   - 第一组：核心谜团 + 明暗线 + 主线五节点
   - 第二组：世界观 + 跨卷线 + 初始化网络文件 + 初始化 `wiki/生成状态.md`
   - 第三组：人物群像 + 大卷框架
4. **[Architect] 逐卷生成卷纲和细纲** → 按卷号顺序，每卷先 volume_design 再 thread_design
5. **[Architect] 细纲就绪检查** → 确认全部7卷完成

### Workflow 2：写作评审 Workflow

以事件组为最小执行单位（全书共28个事件组）：

1. **[Architect] 生成章纲** → 基于细纲的15个场景节点，逐一生成章纲
2. **[Writer] 场景写作 + [Reader] L0 轻量检查** → 15个场景逐个执行
3. **[Architect] 章节化** → 每3个场景合并为1章，共5章
4. **[Reader] L1 事件组深度评判** → S级问题阻塞，A/B/C级记录
5. **人类抽检**（可选）
6. 每卷结束后：[Reader] L2 卷级评判 + [Architect] 卷宗总结
7. 全书完成后：[Reader] L3 全书终审

## 纲级约束关系

- **书纲 → 卷纲**：书纲定义不可偏离边界（核心谜团洋葱层数、主线五节点、暗线揭示时机、人物弧光轨迹）
- **卷纲 → 细纲**：卷纲定义事件组核心事件和情感曲线，细纲展开为场景序列
- **细纲 → 章纲**：细纲定义场景核心内容、多重功能、情感强度、因果钩子、信息差变化，章纲展开为可执行指令

## Skills 体系

### Architect Skills
- **常驻基础**：`master_blueprint`（书纲）、`volume_design`（卷纲）、`thread_design`（细纲）、`chapter_directing`（章纲）
- **进阶手动**：`naming_subtext`（命名暗线法）、`philosophy_integration`（哲思熔铸法）

### Writer Skills
- **语言风格**（人类激活前不自主使用）：`mier_language_style`（米二式）、`jiangnan_language_style`（江南式）

### Reader Skills
- **米二式自审三法**：倒推法、视角切换法、信息差额法

## Dataview 格式铁律

- 所有数值字段只输出纯数字，例如 `word_count: 4320`，严禁 `"4320字"`
- 所有枚举字段必须从指定词汇表中选择，不得自创状态词
- 不适用的字段留空或写 `null`，不可写 `"待定"`

## 关键文件

- `wiki/生成状态.md`：纲生成 Workflow 的全局状态追踪
- `wiki/网络/人物关系网.md`：人物关系 `[[角色A]] ← 关系类型 → [[角色B]]`
- `wiki/网络/伏笔依赖网.md`：伏笔依赖链 `[[伏笔A]] → 依赖 → [[伏笔B]]`
- `wiki/网络/势力制衡网.md`：势力目标/手段/底线
- `wiki/网络/信息差矩阵.md`：信息差表格

## Obsidian 双链规范

- 使用 `[[wikilink]]` 格式引用其他笔记
- 人物引用：`[[人物名]]`
- 伏笔引用：`[[伏笔-XX]]`
- 场景引用：`[[场景-XXX]]`
- 设定引用：`[[设定卡名]]`
