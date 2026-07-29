"""
HelloAgents 智能体评估模块

本模块提供了完整的智能体评估框架,包括:
- BFCL (Berkeley Function Calling Leaderboard): 工具调用能力评估
- GAIA (General AI Assistants): 通用AI助手能力评估
- Data Generation: 数据生成质量评估（LLM Judge & Win Rate）

主要组件:
- benchmarks: 各种评估基准测试
  - bfcl: BFCL评估（包含专用metrics）
  - gaia: GAIA评估（包含专用metrics）
  - data_generation: 数据生成质量评估

可选依赖说明：
    uv sync --extra evaluation    # 评估系统（datasets, huggingface_hub, pandas, tqdm, gradio）

使用示例:
    >>> from hello_agents.evaluation import BFCLDataset, BFCLEvaluator
    >>> from hello_agents import SimpleAgent
    >>>
    >>> agent = SimpleAgent(name="TestAgent")
    >>> dataset = BFCLDataset(category="simple_python")
    >>> evaluator = BFCLEvaluator(dataset=dataset)
    >>> results = evaluator.evaluate(agent, max_samples=5)
    >>> print(f"准确率: {results['overall_accuracy']:.2%}")
"""

# ===========================================
# BFCL 评估（无额外依赖，始终可用）
# ===========================================
from hello_agents.evaluation.benchmarks.bfcl.dataset import BFCLDataset
from hello_agents.evaluation.benchmarks.bfcl.evaluator import BFCLEvaluator

# ===========================================
# GAIA 评估（huggingface_hub 在方法内懒加载，顶层安全）
# ===========================================
from hello_agents.evaluation.benchmarks.gaia.dataset import GAIADataset
from hello_agents.evaluation.benchmarks.gaia.evaluator import GAIAEvaluator

# ===========================================
# LLM Judge & Win Rate（无额外依赖，始终可用）
# ===========================================
from hello_agents.evaluation.benchmarks.data_generation.llm_judge import LLMJudgeEvaluator
from hello_agents.evaluation.benchmarks.data_generation.win_rate import WinRateEvaluator

# ===========================================
# AIME 数据集（需要 huggingface_hub）
# ===========================================
try:
    from hello_agents.evaluation.benchmarks.data_generation.dataset import AIDataset
    DATA_GENERATION_AVAILABLE = True
except ImportError as e:
    DATA_GENERATION_AVAILABLE = False

    class AIDataset:  # type: ignore[no-redef]
        def __init__(self, *args, **kwargs):
            raise ImportError(
                f"AIDataset 不可用（需要 huggingface_hub）: {e}\n"
                "请安装: uv sync --extra evaluation\n"
                "或手动安装: pip install huggingface_hub"
            )

__version__ = "0.1.0"

__all__ = [
    # 可用性标志
    "DATA_GENERATION_AVAILABLE",

    # Benchmark数据集
    "BFCLDataset",
    "GAIADataset",
    "AIDataset",

    # Benchmark评估器
    "BFCLEvaluator",
    "GAIAEvaluator",
    "LLMJudgeEvaluator",
    "WinRateEvaluator",
]

