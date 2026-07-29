"""
Data Generation Evaluation Module

评估数据生成质量的模块，包括：
- LLM Judge: 使用LLM作为评委评估生成质量
- Win Rate: 通过对比评估计算胜率

可选依赖：
    uv sync --extra evaluation    # AIDataset 需要 huggingface_hub
"""

# LLM Judge & Win Rate（无额外依赖）
from hello_agents.evaluation.benchmarks.data_generation.llm_judge import LLMJudgeEvaluator
from hello_agents.evaluation.benchmarks.data_generation.win_rate import WinRateEvaluator

# AIDataset（需要 huggingface_hub）
try:
    from hello_agents.evaluation.benchmarks.data_generation.dataset import AIDataset
    AIDATASET_AVAILABLE = True
except ImportError as e:
    AIDATASET_AVAILABLE = False

    class AIDataset:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"AIDataset 不可用（需要 huggingface_hub）: {e}\n"
                "请安装: uv sync --extra evaluation\n"
                "或手动安装: pip install huggingface_hub"
            )

__all__ = [
    "AIDATASET_AVAILABLE",
    "AIDataset",
    "LLMJudgeEvaluator",
    "WinRateEvaluator",
]

