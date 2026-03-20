# OpenViking Skill - AI 记忆管理

OpenViking 是一个智能记忆管理系统，让 AI 能够记住重要信息并在需要时检索。

## 🎯 功能

- **保存记忆** - 记录项目信息、技术决策、配置等
- **检索记忆** - 根据问题自动找到相关记忆
- **增强上下文** - 在回答问题时自动注入相关记忆

## 📚 使用方式

### 1. 保存记忆

当你想记住重要信息时：

```python
from openviking_plugin import save_memory

save_memory("""
【标签】简要描述
详细内容...
""")
```

**示例：**
```python
# 保存项目信息
save_memory("""
【项目】OpenClaw
- 类型：AI 助手框架
- 支持渠道：WebChat, QQBot, 钉钉，企业微信
- Gateway 端口：13504
""")

# 保存技术决策
save_memory("""
【决策】使用 OpenViking 管理记忆
日期：2026-03-20
原因：支持语义检索，简单易用
""")

# 保存配置信息
save_memory("""
【配置】VikingDB
region: cn-beijing
AK: AKLWXBHzvQAAAAkVkJLTmC7f94a22bd9490
""")
```

### 2. 检索记忆

当需要查找相关信息时：

```python
from openviking_plugin import OpenVikingMemoryPlugin

plugin = OpenVikingMemoryPlugin()
memories = plugin.query_memories("关键词", limit=5)
```

### 3. 增强回答

在回答用户问题前，自动注入相关记忆：

```python
from openviking_plugin import enhance_prompt

enhanced = enhance_prompt(user_question, original_prompt)
# enhanced 包含相关记忆 + 原始问题
```

## 🏷️ 记忆标签规范

使用【标签】格式分类记忆：

- **【项目】** - 项目基本信息
- **【决策】** - 重要技术决策
- **【配置】** - 系统配置信息
- **【技术栈】** - 使用的技术和工具
- **【解决方案】** - 问题的解决方法
- **【笔记】** - 一般性笔记

## 💡 最佳实践

### ✅ 什么时候保存记忆

- 项目启动时的背景信息
- 重要的技术决策和原因
- 系统配置和参数
- 解决复杂问题后的经验总结
- 用户明确说"记住这个"

### ❌ 什么时候不保存

- 临时对话内容
- 敏感信息（密码、密钥）
- 过长的内容（>1000 字）
- 很快就会过时的信息

### 📝 好的记忆格式

```python
# ✅ 结构化、有标签
save_memory("""
【技术栈】OpenClaw
- Python: 3.11.13
- OpenViking: 0.2.9
- 向量数据库：VikingDB
""")

# ❌ 无结构、无标签
save_memory("OpenClaw 用 Python 3.11 和 OpenViking")
```

## 🔧 代码位置

- 插件代码：`/home/admin/.openclaw/workspace/openviking-integration/openviking_plugin.py`
- 记忆数据：`~/.openviking/memories/openclaw-coding/`

## 📖 更多文档

- [快速开始](../../workspace/openviking-integration/QUICKSTART.md)
- [完整文档](../../workspace/openviking-integration/README.md)
- [使用示例](../../workspace/openviking-integration/example_usage.py)

---

## 🚀 快速示例

```python
# 1. 保存记忆
save_memory("【项目】OpenClaw 是 AI 助手框架")

# 2. 查询记忆
plugin = OpenVikingMemoryPlugin()
memories = plugin.query_memories("OpenClaw 是什么")

# 3. 增强回答
enhanced = enhance_prompt("OpenClaw 是什么", "OpenClaw 是什么")
```

---

_技能版本：1.0 | 创建时间：2026-03-20_
