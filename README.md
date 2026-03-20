# OpenViking Skill

让 OpenClaw AI 具备长期记忆能力。

## 安装位置

```
~/.openclaw/skills/openviking/
```

## 文件结构

```
openviking/
├── SKILL.md              # 技能说明（AI 阅读）
├── __init__.py           # Python 模块
└── README.md             # 本文档
```

## 快速使用

### 保存记忆

```python
from openviking import save_memory

save_memory("""
【项目】OpenClaw
- AI 助手框架
- 支持 WebChat, QQBot, 钉钉
""")
```

### 检索记忆

```python
from openviking import OpenVikingPlugin

plugin = OpenVikingPlugin()
memories = plugin.query_memories("OpenClaw 支持什么")
```

### 增强回答

```python
from openviking import enhance_prompt

response = enhance_prompt("用户问题", "原始回答")
```

## 记忆标签

- `【项目】` - 项目信息
- `【决策】` - 技术决策
- `【配置】` - 配置信息
- `【技术栈】` - 技术选型
- `【方案】` - 解决方案
- `【笔记】` - 一般笔记

## 依赖

- OpenViking 集成插件：`/home/admin/.openclaw/workspace/openviking-integration/`

## 更多文档

- [完整使用指南](../../workspace/openviking-integration/README.md)
- [快速开始](../../workspace/openviking-integration/QUICKSTART.md)
