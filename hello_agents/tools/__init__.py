"""工具系统

可选依赖：
    uv sync --extra search       # SearchTool
    uv sync --extra memory       # MemoryTool
    uv sync --extra rag          # RAGTool
    uv sync --extra protocols    # MCPTool, A2ATool, ANPTool
    uv sync --extra evaluation   # BFCLEvaluationTool, GAIAEvaluationTool, LLMJudgeTool, WinRateTool
    uv sync --extra rl           # RLTrainingTool
"""

from .base import Tool, ToolParameter
from .registry import ToolRegistry, global_registry

# 高级功能（无额外依赖）
from .chain import ToolChain, ToolChainManager, create_research_chain, create_simple_chain
from .async_executor import AsyncToolExecutor, run_parallel_tools, run_batch_tool, run_parallel_tools_sync, run_batch_tool_sync

# ===========================================
# 基础工具（无额外依赖）
# ===========================================
from .builtin.calculator import CalculatorTool
from .builtin.note_tool import NoteTool
from .builtin.terminal_tool import TerminalTool

# ===========================================
# 搜索工具（需要 tavily / google-search-results）
# ===========================================
try:
    from .builtin.search_tool import SearchTool
    SEARCH_TOOL_AVAILABLE = True
except ImportError as e:
    SEARCH_TOOL_AVAILABLE = False
    class SearchTool:
        def __init__(self, *args, **kwargs):
            raise ImportError(f"SearchTool 不可用: {e}\n请安装: uv sync --extra search")

# ===========================================
# 记忆工具（需要 qdrant-client）
# ===========================================
try:
    from .builtin.memory_tool import MemoryTool
    MEMORY_TOOL_AVAILABLE = True
except ImportError as e:
    MEMORY_TOOL_AVAILABLE = False
    class MemoryTool:
        def __init__(self, *args, **kwargs):
            raise ImportError(f"MemoryTool 不可用: {e}\n请安装: uv sync --extra memory")

# ===========================================
# RAG 工具（需要 transformers, torch, markitdown）
# ===========================================
try:
    from .builtin.rag_tool import RAGTool
    RAG_TOOL_AVAILABLE = True
except ImportError as e:
    RAG_TOOL_AVAILABLE = False
    class RAGTool:
        def __init__(self, *args, **kwargs):
            raise ImportError(f"RAGTool 不可用: {e}\n请安装: uv sync --extra rag")

# ===========================================
# 协议工具（需要 fastmcp, a2a-sdk）
# ===========================================
try:
    from .builtin.protocol_tools import MCPTool, A2ATool, ANPTool
    PROTOCOL_TOOLS_AVAILABLE = True
except ImportError as e:
    PROTOCOL_TOOLS_AVAILABLE = False
    class MCPTool:
        def __init__(self, *args, **kwargs):
            raise ImportError(f"MCPTool 不可用: {e}\n请安装: uv sync --extra protocols")
    class A2ATool:
        def __init__(self, *args, **kwargs):
            raise ImportError(f"A2ATool 不可用: {e}\n请安装: uv sync --extra protocols")
    class ANPTool:
        def __init__(self, *args, **kwargs):
            raise ImportError(f"ANPTool 不可用: {e}\n请安装: uv sync --extra protocols")

# ===========================================
# 评估工具（需要 huggingface_hub, datasets）
# ===========================================
try:
    from .builtin.bfcl_evaluation_tool import BFCLEvaluationTool
    from .builtin.gaia_evaluation_tool import GAIAEvaluationTool
    from .builtin.llm_judge_tool import LLMJudgeTool
    from .builtin.win_rate_tool import WinRateTool
    EVALUATION_TOOLS_AVAILABLE = True
except ImportError as e:
    EVALUATION_TOOLS_AVAILABLE = False
    class BFCLEvaluationTool:
        def __init__(self, *args, **kwargs):
            raise ImportError(f"BFCLEvaluationTool 不可用: {e}\n请安装: uv sync --extra evaluation")
    class GAIAEvaluationTool:
        def __init__(self, *args, **kwargs):
            raise ImportError(f"GAIAEvaluationTool 不可用: {e}\n请安装: uv sync --extra evaluation")
    class LLMJudgeTool:
        def __init__(self, *args, **kwargs):
            raise ImportError(f"LLMJudgeTool 不可用: {e}\n请安装: uv sync --extra evaluation")
    class WinRateTool:
        def __init__(self, *args, **kwargs):
            raise ImportError(f"WinRateTool 不可用: {e}\n请安装: uv sync --extra evaluation")

# ===========================================
# RL 训练工具（需要 trl, transformers, torch）
# ===========================================
try:
    from .builtin.rl_training_tool import RLTrainingTool
    RL_TOOL_AVAILABLE = True
except ImportError as e:
    RL_TOOL_AVAILABLE = False
    class RLTrainingTool:
        def __init__(self, *args, **kwargs):
            raise ImportError(f"RLTrainingTool 不可用: {e}\n请安装: uv sync --extra rl")

__all__ = [
    # 可用性标志
    "SEARCH_TOOL_AVAILABLE",
    "MEMORY_TOOL_AVAILABLE",
    "RAG_TOOL_AVAILABLE",
    "PROTOCOL_TOOLS_AVAILABLE",
    "EVALUATION_TOOLS_AVAILABLE",
    "RL_TOOL_AVAILABLE",

    # 基础工具系统
    "Tool",
    "ToolParameter",
    "ToolRegistry",
    "global_registry",

    # 内置工具
    "SearchTool",
    "CalculatorTool",
    "MemoryTool",
    "RAGTool",
    "NoteTool",
    "TerminalTool",

    # 协议工具
    "MCPTool",
    "A2ATool",
    "ANPTool",

    # 评估工具
    "BFCLEvaluationTool",
    "GAIAEvaluationTool",
    "LLMJudgeTool",
    "WinRateTool",

    # RL训练工具
    "RLTrainingTool",

    # 工具链功能
    "ToolChain",
    "ToolChainManager",
    "create_research_chain",
    "create_simple_chain",

    # 异步执行功能
    "AsyncToolExecutor",
    "run_parallel_tools",
    "run_batch_tool",
    "run_parallel_tools_sync",
    "run_batch_tool_sync",
]
