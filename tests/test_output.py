from smart_file_agent.agent.output import format_html, format_markdown


def test_format_markdown_outputs_expected_structure():
    """
    Test that format_markdown generates 
    expected headers, metadata, and summary content.
    """
    
    output = {
        "metadata": {"name": "file.txt"},
        "mode": "standard_summary",
        "steps": ["extract_text", "summarise"],
        "summary": "Summary:\n- Hello",
        "trace": [],
    }

    md = format_markdown(output)

    assert md.startswith("# Summary of file.txt")
    assert "**Mode:** standard_summary" in md
    assert "extract_text, summarise" in md
    assert "Hello" in md


def test_format_html_generates_report():
    """Verify that HTML reports contain expected content."""

    output = {
        "metadata": {"name": "example.txt"},
        "mode": "standard_summary",
        "steps": ["extract_text", "summarise"],
        "summary": "Summary:\n- Python is useful.",
        "trace": [],
    }

    html = format_html(output)

    assert "<!DOCTYPE html>" in html
    assert "Smart File Agent" in html
    assert "example.txt" in html
    assert "standard_summary" in html
    assert "Python is useful." in html
    assert "🤖" in html


def test_format_html_escapes_user_content():
    """Ensure user-supplied HTML is escaped."""

    output = {
        "metadata": {"name": "<script>alert(1)</script>.txt"},
        "mode": "standard_summary",
        "steps": ["summarise"],
        "summary": "<script>alert('hello')</script>",
        "trace": [],
    }

    html = format_html(output)

    assert "&lt;script&gt;" in html
    assert "<script>" not in html

