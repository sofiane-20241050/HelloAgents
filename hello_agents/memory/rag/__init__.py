"""RAG (检索增强生成) 模块

合并了 GraphRAG 能力：
- loader：文件加载/分块（含PDF、语言标注、去重）
- embedding/cache：嵌入与SQLite缓存，默认哈希回退
- vector search：Qdrant召回
- rank/merge：融合排序与片段合并

可选依赖说明：
    uv sync --extra memory    # 基础记忆（qdrant-client）
    uv sync --extra rag       # RAG 检索（transformers, torch, sentence-transformers, markitdown, pypdf）
"""

# ===========================================
# 文档处理（无额外依赖，始终可用）
# ===========================================
from .document import Document, DocumentProcessor

# ===========================================
# 嵌入模型（有 TF-IDF 回退）
# ===========================================
try:
    from ..embedding import (
        EmbeddingModel,
        LocalTransformerEmbedding,
        TFIDFEmbedding,
        create_embedding_model,
        create_embedding_model_with_fallback,
    )
    RAG_EMBEDDING_AVAILABLE = True
except ImportError as e:
    RAG_EMBEDDING_AVAILABLE = False

    class EmbeddingModel:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"嵌入模型不可用: {e}\n"
                "请安装: uv sync --extra rag"
            )

    class LocalTransformerEmbedding:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"LocalTransformerEmbedding 不可用: {e}\n"
                "请安装: uv sync --extra rag"
            )

    class TFIDFEmbedding:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"TFIDFEmbedding 不可用: {e}\n"
                "请安装: uv sync --extra memory"
            )

    def create_embedding_model(*args, **kwargs):
        raise ImportError(
            f"create_embedding_model 不可用: {e}\n"
            "请安装: uv sync --extra rag"
        )

    def create_embedding_model_with_fallback(*args, **kwargs):
        raise ImportError(
            f"create_embedding_model_with_fallback 不可用: {e}\n"
            "请安装: uv sync --extra rag"
        )

# ===========================================
# RAG Pipeline（需要 qdrant-client + markitdown）
# ===========================================
try:
    from .pipeline import (
        load_and_chunk_texts,
        build_graph_from_chunks,
        index_chunks,
        embed_query,
        search_vectors,
        rank,
        merge_snippets,
        rerank_with_cross_encoder,
        expand_neighbors_from_pool,
        compute_graph_signals_from_pool,
        merge_snippets_grouped,
        search_vectors_expanded,
        compress_ranked_items,
        tldr_summarize,
    )
    RAG_PIPELINE_AVAILABLE = True
except ImportError as e:
    RAG_PIPELINE_AVAILABLE = False

    def _missing_pipeline_func(*args, **kwargs):
        raise ImportError(
            f"RAG Pipeline 不可用: {e}\n"
            "请安装: uv sync --extra rag\n"
            "或: pip install qdrant-client markitdown"
        )

    load_and_chunk_texts = _missing_pipeline_func
    build_graph_from_chunks = _missing_pipeline_func
    index_chunks = _missing_pipeline_func
    embed_query = _missing_pipeline_func
    search_vectors = _missing_pipeline_func
    rank = _missing_pipeline_func
    merge_snippets = _missing_pipeline_func
    rerank_with_cross_encoder = _missing_pipeline_func
    expand_neighbors_from_pool = _missing_pipeline_func
    compute_graph_signals_from_pool = _missing_pipeline_func
    merge_snippets_grouped = _missing_pipeline_func
    search_vectors_expanded = _missing_pipeline_func
    compress_ranked_items = _missing_pipeline_func
    tldr_summarize = _missing_pipeline_func

# 兼容旧类名（历史代码中可能从此处导入）
SentenceTransformerEmbedding = LocalTransformerEmbedding
HuggingFaceEmbedding = LocalTransformerEmbedding

__all__ = [
    # 可用性标志
    "RAG_EMBEDDING_AVAILABLE",
    "RAG_PIPELINE_AVAILABLE",

    # 嵌入模型
    "EmbeddingModel",
    "LocalTransformerEmbedding",
    "SentenceTransformerEmbedding",  # 兼容别名
    "HuggingFaceEmbedding",          # 兼容别名
    "TFIDFEmbedding",
    "create_embedding_model",
    "create_embedding_model_with_fallback",

    # 文档
    "Document",
    "DocumentProcessor",

    # Pipeline
    "load_and_chunk_texts",
    "build_graph_from_chunks",
    "index_chunks",
    "embed_query",
    "search_vectors",
    "rank",
    "merge_snippets",
    "rerank_with_cross_encoder",
    "expand_neighbors_from_pool",
    "compute_graph_signals_from_pool",
    "merge_snippets_grouped",
    "search_vectors_expanded",
    "compress_ranked_items",
    "tldr_summarize",
]
