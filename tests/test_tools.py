from smart_file_agent.agent.tools import analyse_text, bulletify, summarise_text


def test_summarise_text_basic():
    """
    Test that summarise_text formats non-empty 
    text with summary and keyword sections.
    """

    text = "Python is great. It is used everywhere."
    summary = summarise_text(text)
    assert "Summary:" in summary
    assert "Keywords:" in summary

def test_summarise_empty():
    """Test that summarise_text handles empty input string gracefully."""

    assert "empty" in summarise_text("")

def test_bulletify():
    """Test that bulletify extracts key points into bulleted output format."""
    
    text = "Summary:\n- Opening idea: Python is great.\n- Key detail: It is used everywhere."
    bullets = bulletify(text)
    assert "- Python is great" in bullets
    assert "- It is used everywhere" in bullets


def test_summarise_handles_wrapped_sentences():
    """Verify that wrapped sentences remain complete."""

    text = (
        "Python is a versatile programming language widely used "
        "for automation,\n"
        "data analysis, and software development. "
        "It supports many useful applications."
    )

    result = summarise_text(text)

    assert (
        "automation, data analysis, and software development."
        in result
    )


def test_summarise_preserves_wrapped_sentences():
    """Ensure line wrapping does not truncate sentences."""

    text = (
        "Python is a versatile programming language widely used "
        "for automation,\n"
        "data analysis, and software development. "
        "Python also provides useful automation capabilities."
    )

    result = summarise_text(text)

    assert (
        "automation, data analysis, and software development."
        in result
    )


def test_analyse_text():
    """Verify basic text statistics."""

    text = "Python is useful. Python is powerful."

    result = analyse_text(text)

    assert "Words: 6" in result
    assert "Sentences: 2" in result
    assert "Characters: 37" in result
    assert "Average words per sentence: 3.0" in result
