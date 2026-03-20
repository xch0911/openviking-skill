#!/usr/bin/env python3
"""测试 OpenViking 技能"""

import sys
sys.path.insert(0, '/home/admin/.openclaw/skills')

from openviking import save_memory, enhance_prompt, OpenVikingMemoryPlugin

print("🧪 测试 OpenViking 技能...\n")

# 测试 1: 保存记忆
print("📝 测试 1: 保存记忆")
result = save_memory("【测试】OpenViking 技能已安装")
print(f"   结果：{'✅ 成功' if result else '❌ 失败'}\n")

# 测试 2: 查询记忆
print("🔍 测试 2: 查询记忆")
plugin = OpenVikingMemoryPlugin()
memories = plugin.query_memories("OpenViking 技能", limit=3)
print(f"   找到 {len(memories)} 条记忆:")
for i, m in enumerate(memories, 1):
    print(f"   {i}. {m[:80]}...")
print()

# 测试 3: 增强 prompt
print("✨ 测试 3: 增强 prompt")
enhanced = enhance_prompt("OpenViking 技能", "什么是 OpenViking 技能？")
print(f"   增强后:\n{enhanced[:200]}...")
print()

print("✅ 技能测试完成!")
