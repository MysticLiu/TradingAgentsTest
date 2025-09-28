"""Example entry-point for running TradingAgents as a script.

The framework automatically pulls its configuration from
``tradingagents.default_config.DEFAULT_CONFIG`` which now defaults to Groq's
`gpt-oss-120b-128k` model. You can customise any value in the config dictionary
before creating the ``TradingAgentsGraph``.
"""

from tradingagents.graph.trading_graph import TradingAgentsGraph
from tradingagents.default_config import DEFAULT_CONFIG


def main() -> None:
    """Run a sample propagation with the default configuration."""

    config = DEFAULT_CONFIG.copy()
    # Example overrides:
    # config["deep_think_llm"] = "gpt-oss-mini"
    # config["quick_think_llm"] = "gpt-oss-mini"

    ta = TradingAgentsGraph(debug=True, config=config)

    # forward propagate
    _, decision = ta.propagate("NVDA", "2024-05-10")
    print(decision)

    # Memorize mistakes and reflect
    # ta.reflect_and_remember(1000) # parameter is the position returns


if __name__ == "__main__":
    main()
