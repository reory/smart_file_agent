import pytest

from smart_file_agent.agent.tool_registry import (
    TOOL_REGISTRY,
    execute_tool,
)


def test_registry_contains_expected_tools():
    """Verify that the required tools are registered."""
    assert "summarise" in TOOL_REGISTRY
    assert "bulletify" in TOOL_REGISTRY


def test_execute_summarise():
    """Verify that the summarise tool executes."""
    result = execute_tool(
        "summarise",
        "Python is a programming language used for automation.",
    )

    assert isinstance(result, str)
    assert "Summary:" in result


def test_execute_bulletify():
    """Verify that the bulletify tool executes."""
    result = execute_tool(
        "bulletify",
        "Summary:\n- Python is useful.",
    )

    assert "- Python is useful" in result


def test_unknown_tool_raises_error():
    """Verify that unknown tools are rejected."""
    with pytest.raises(ValueError, match="Unknown tool"):
        execute_tool("nonexistent_tool", "Some text")


def test_registry_contains_analyse_text():
    """Verify that the text analysis tool is registered."""

    assert "analyse_text" in TOOL_REGISTRY