"""内置工具模块

HelloAgents框架的内置工具集合，包括：
- SearchTool: 网页搜索工具
- CalculatorTool: 数学计算工具
- MemoryTool: 记忆工具
- RAGTool: 检索增强生成工具
- NoteTool: 结构化笔记工具（第9章）
- TerminalTool: 命令行工具（第9章）
- MCPTool: MCP 协议工具（第10章）
- A2ATool: A2A 协议工具（第10章）
- ANPTool: ANP 协议工具（第10章）
- BFCLEvaluationTool: BFCL评估工具（第12章）
- GAIAEvaluationTool: GAIA评估工具（第12章）
- LLMJudgeTool: LLM Judge评估工具（第12章）
- WinRateTool: Win Rate评估工具（第12章）

可选依赖：
    uv sync --extra search       # SearchTool
    uv sync --extra memory       # MemoryTool
    uv sync --extra rag          # RAGTool
    uv sync --extra protocols    # MCPTool, A2ATool, ANPTool
    uv sync --extra evaluation   # BFCLEvaluationTool, GAIAEvaluationTool, LLMJudgeTool, WinRateTool
"""

# ===========================================
# 基础工具（无额外依赖，始终可用）
# ===========================================
from .calculator import CalculatorTool
from .note_tool import NoteTool
from .terminal_tool import TerminalTool

# ===========================================
# 搜索工具（需要 tavily / google-search-results）
# ===========================================
try:
    from .search_tool import SearchTool
    SEARCH_TOOL_AVAILABLE = True
except ImportError as e:
    SEARCH_TOOL_AVAILABLE = False

    class SearchTool:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"SearchTool 不可用: {e}\n"
                "请安装: uv sync --extra search"
            )

# ===========================================
# 记忆工具（需要 qdrant-client）
# ===========================================
try:
    from .memory_tool import MemoryTool
    MEMORY_TOOL_AVAILABLE = True
except ImportError as e:
    MEMORY_TOOL_AVAILABLE = False

    class MemoryTool:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"MemoryTool 不可用: {e}\n"
                "请安装: uv sync --extra memory"
            )

# ===========================================
# RAG 工具（需要 transformers, torch, markitdown）
# ===========================================
try:
    from .rag_tool import RAGTool
    RAG_TOOL_AVAILABLE = True
except ImportError as e:
    RAG_TOOL_AVAILABLE = False

    class RAGTool:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"RAGTool 不可用: {e}\n"
                "请安装: uv sync --extra rag"
            )

# ===========================================
# 协议工具（需要 fastmcp, a2a-sdk）
# ===========================================
try:
    from .protocol_tools import MCPTool, A2ATool, ANPTool
    PROTOCOL_TOOLS_AVAILABLE = True
except ImportError as e:
    PROTOCOL_TOOLS_AVAILABLE = False

    class MCPTool:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"MCPTool 不可用: {e}\n"
                "请安装: uv sync --extra protocols"
            )

    class A2ATool:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"A2ATool 不可用: {e}\n"
                "请安装: uv sync --extra protocols"
            )

    class ANPTool:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"ANPTool 不可用: {e}\n"
                "请安装: uv sync --extra protocols"
            )

# ===========================================
# 评估工具（需要 huggingface_hub, datasets）
# ===========================================
try:
    from .bfcl_evaluation_tool import BFCLEvaluationTool
    from .gaia_evaluation_tool import GAIAEvaluationTool
    from .llm_judge_tool import LLMJudgeTool
    from .win_rate_tool import WinRateTool
    EVALUATION_TOOLS_AVAILABLE = True
except ImportError as e:
    EVALUATION_TOOLS_AVAILABLE = False

    class BFCLEvaluationTool:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"BFCLEvaluationTool 不可用: {e}\n"
                "请安装: uv sync --extra evaluation"
            )

    class GAIAEvaluationTool:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"GAIAEvaluationTool 不可用: {e}\n"
                "请安装: uv sync --extra evaluation"
            )

    class LLMJudgeTool:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"LLMJudgeTool 不可用: {e}\n"
                "请安装: uv sync --extra evaluation"
            )

    class WinRateTool:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"WinRateTool 不可用: {e}\n"
                "请安装: uv sync --extra evaluation"
            )

__all__ = [
    # 可用性标志
    "SEARCH_TOOL_AVAILABLE",
    "MEMORY_TOOL_AVAILABLE",
    "RAG_TOOL_AVAILABLE",
    "PROTOCOL_TOOLS_AVAILABLE",
    "EVALUATION_TOOLS_AVAILABLE",

    # 基础工具
    "CalculatorTool",
    "NoteTool",
    "TerminalTool",

    # 可选工具
    "SearchTool",
    "MemoryTool",
    "RAGTool",
    "MCPTool",
    "A2ATool",
    "ANPTool",
    "BFCLEvaluationTool",
    "GAIAEvaluationTool",
    "LLMJudgeTool",
    "WinRateTool",
]