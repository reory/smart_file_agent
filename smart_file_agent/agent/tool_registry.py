from collections.abc import Callable

from .tools import analyse_text, bulletify, summarise_text

Tool = Callable[[str], str]

TOOL_REGISTRY: dict[str, Tool] = {
    "summarise": summarise_text,
    "bulletify": bulletify,
    "analyse_text": analyse_text,
}

def execute_tool(name: str, text: str) -> str:
    """Execute a registered tool by name."""

    try:
        tool = TOOL_REGISTRY[name]
    except KeyError:
        raise ValueError(f"Unknown tool: {name}") from None

    return tool(text)