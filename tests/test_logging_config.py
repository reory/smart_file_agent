import logging

from smart_file_agent.agent.logging_config import setup_logging


def test_setup_logging_configures_root_logger():
    """
    Test that setup_logging sets root log level to
    INFO and configures handler formatters.
    """

    # Reset logging so basicConfig can apply
    for handler in logging.root.handlers[:]:
        logging.root.removeHandler(handler)
    logging.root.setLevel(logging.WARNING)

    setup_logging()

    # Root logger should now be INFO
    assert logging.root.level == logging.INFO

    # A handler should exist
    assert logging.root.handlers, "Expected at least one handler"

    handler = logging.root.handlers[0]

    # Handler level should remain NOTSET
    assert handler.level == logging.NOTSET

    # Formatter should exist
    formatter = handler.formatter
    assert formatter is not None

    # Date format should match
    assert formatter.datefmt == "%H:%M:%S"



