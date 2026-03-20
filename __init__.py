"""
OpenViking Skill for OpenClaw

让 AI 能够保存和检索记忆
"""

import sys
sys.path.insert(0, '/home/admin/.openclaw/workspace/openviking-integration')

from openviking_plugin import (
    save_memory,
    enhance_prompt,
    get_openviking_context,
    OpenVikingMemoryPlugin,
)

__all__ = [
    'save_memory',
    'enhance_prompt',
    'get_openviking_context',
    'OpenVikingMemoryPlugin',
]
