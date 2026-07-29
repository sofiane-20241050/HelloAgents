"""HelloAgents记忆系统模块

按照第8章架构设计的分层记忆系统：
- Memory Core Layer: 记忆核心层
- Memory Types Layer: 记忆类型层
- Storage Layer: 存储层
- Integration Layer: 集成层

可选依赖说明：
    uv sync --extra memory    # 记忆存储（qdrant, neo4j, spacy, scikit-learn）
    uv sync --extra rag       # RAG 检索（transformers, torch, sentence-transformers 等）
"""

# ===========================================
# 基础组件（无额外依赖，始终可用）
# ===========================================
from .base import MemoryItem, MemoryConfig, BaseMemory
from .storage.document_store import DocumentStore, SQLiteDocumentStore
from .types.working import WorkingMemory

# ===========================================
# 嵌入相关（有 TF-IDF 回退，可用但不完整）
# ===========================================
try:
    from .types.semantic import SemanticMemory
    SEMANTIC_AVAILABLE = True
except ImportError as e:
    SEMANTIC_AVAILABLE = False

    class SemanticMemory:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"语义记忆不可用: {e}\n"
                "请安装: uv sync --extra memory"
            )

# ===========================================
# 向量/图存储相关（需要 qdrant-client, neo4j）
# ===========================================
try:
    from .types.episodic import EpisodicMemory
    from .types.perceptual import PerceptualMemory
    VECTOR_MEMORY_AVAILABLE = True
except ImportError as e:
    VECTOR_MEMORY_AVAILABLE = False

    class EpisodicMemory:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"情节记忆不可用（需要 qdrant-client）: {e}\n"
                "请安装: uv sync --extra memory"
            )

    class PerceptualMemory:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"感知记忆不可用（需要 qdrant-client）: {e}\n"
                "请安装: uv sync --extra memory"
            )

# ===========================================
# 记忆管理器（聚合所有记忆类型）
# ===========================================
try:
    from .manager import MemoryManager
    MEMORY_MANAGER_AVAILABLE = True
except ImportError as e:
    MEMORY_MANAGER_AVAILABLE = False

    class MemoryManager:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"MemoryManager 不可用: {e}\n"
                "请安装: uv sync --extra memory"
            )

__all__ = [
    # 可用性标志
    "SEMANTIC_AVAILABLE",
    "VECTOR_MEMORY_AVAILABLE",
    "MEMORY_MANAGER_AVAILABLE",

    # Core Layer
    "MemoryManager",

    # Memory Types
    "WorkingMemory",
    "EpisodicMemory",
    "SemanticMemory",
    "PerceptualMemory",

    # Storage Layer
    "DocumentStore",
    "SQLiteDocumentStore",

    # Base
    "MemoryItem",
    "MemoryConfig",
    "BaseMemory"
]
