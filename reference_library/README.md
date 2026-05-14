# 参考素材库

本目录包含创作过程中使用的所有参考资料。

## 目录结构

```
reference_library/
├── skills/           # 所有 Skill 卡
│   ├── 基础技能（常驻）
│   │   ├── 悬念分层管理.md
│   │   ├── 情绪循环设计.md
│   │   ├── 配角记忆点工程.md
│   │   ├── 世界观碎片化释放.md
│   │   ├── 对话潜台词密度.md
│   │   └── 反套路设计.md
│   ├── Architect 技能
│   │   ├── master_blueprint.md
│   │   ├── volume_design.md
│   │   ├── thread_design.md
│   │   ├── chapter_directing.md
│   │   └── idea_to_synopsis.md
│   ├── Writer 语言风格技能
│   │   ├── mier_language_style.md
│   │   └── jiangnan_language_style.md
│   ├── 进阶手动技能
│   │   ├── naming_subtext.md
│   │   ├── philosophy_integration.md
│   │   ├── 江南式衰小孩共鸣.md
│   │   └── 东晋式暧昧与后宫塑造.md
│   └── skill_card_template.md
├── materials/        # 原始素材（Agent 不调用）
│   ├── 网文片段/
│   └── 名著片段/
└── templates/        # 卡片模板
    ├── character_card_template.md
    ├── scene_card_template.md
    ├── chapter_card_template.md
    ├── foreshadowing_card_template.md
    └── volume_summary_card_template.md
```

## 使用说明

- **skills/**：Agent 在执行任务时会读取对应的 Skill 文件
- **materials/**：供人类参考，Agent 不会主动调用
- **templates/**：Architect 在创建卡片时使用对应的模板
