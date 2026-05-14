---
type: foreshadowing           # 固定值
id: "F{{n}}"
status: planted               # 枚举：planted / hinted / paid_off
fore_type: hook               # hook（3章回）/ mid（卷内回）/ core（全书回）
planted_in: "场景{{n}}"       # 字符串
planned_payoff: {{n}}         # 纯数字（章节数）
depends_on:                   # 依赖的上级伏笔（如有）
leads_to:                     # 揭示后引出的新伏笔（如有）
created_by: Architect
last_updated: "{{date}}"
---

# 伏笔{{id}}：{{标题}}

## 伏笔内容
{{一句话描述伏笔的核心内容}}

## 埋设方式
{{在哪个场景、通过什么方式埋设}}

## 计划回收
- 计划回收章节：第{{n}}章
- 回收方式：{{如何揭示}}

## 依赖关系
- 依赖的上级伏笔：[[伏笔-XX]]（如有）
- 揭示后引出的新伏笔：[[伏笔-YY]]（如有）

## 状态变化记录
| 时间 | 事件 | 状态变化 |
|------|------|---------|
| 埋设 | {{场景}} | planted |
| 推进 | {{场景}} | hinted |
| 回收 | {{场景}} | paid_off |
