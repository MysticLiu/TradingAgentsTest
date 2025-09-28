import os

PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "."))
HOME_DIR = os.getenv(
    "TRADINGAGENTS_HOME",
    os.path.join(os.path.expanduser("~"), ".tradingagents"),
)
RESULTS_DIR = os.getenv(
    "TRADINGAGENTS_RESULTS_DIR", os.path.join(HOME_DIR, "results")
)
DATA_DIR = os.getenv("TRADINGAGENTS_DATA_DIR", os.path.join(HOME_DIR, "data"))
DATA_CACHE_DIR = os.getenv(
    "TRADINGAGENTS_CACHE_DIR", os.path.join(HOME_DIR, "cache")
)

LLM_PROVIDER = os.getenv("TRADINGAGENTS_LLM_PROVIDER", "groq")
DEEP_THINK_LLM = os.getenv(
    "TRADINGAGENTS_DEEP_THINK_LLM", "gpt-oss-120b-128k"
)
QUICK_THINK_LLM = os.getenv(
    "TRADINGAGENTS_QUICK_THINK_LLM", "gpt-oss-120b-128k"
)
BACKEND_URL = os.getenv("TRADINGAGENTS_BACKEND_URL", "https://api.groq.com/openai/v1")
EMBEDDING_MODEL = os.getenv(
    "TRADINGAGENTS_EMBEDDING_MODEL", "text-embedding-3-small"
)


for path in (HOME_DIR, RESULTS_DIR, DATA_DIR, DATA_CACHE_DIR):
    os.makedirs(path, exist_ok=True)


if not os.getenv("OPENAI_API_KEY") and os.getenv("GROQ_API_KEY"):
    os.environ["OPENAI_API_KEY"] = os.getenv("GROQ_API_KEY")


DEFAULT_CONFIG = {
    "project_dir": PROJECT_DIR,
    "results_dir": RESULTS_DIR,
    "data_dir": DATA_DIR,
    "data_cache_dir": DATA_CACHE_DIR,
    # LLM settings
    "llm_provider": LLM_PROVIDER,
    "deep_think_llm": DEEP_THINK_LLM,
    "quick_think_llm": QUICK_THINK_LLM,
    "backend_url": BACKEND_URL,
    "embedding_model": EMBEDDING_MODEL,
    # Debate and discussion settings
    "max_debate_rounds": 1,
    "max_risk_discuss_rounds": 1,
    "max_recur_limit": 100,
    # Tool settings
    "online_tools": True,
}
