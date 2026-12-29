# Handles query analysis, planning, and LLM reasoning.
import logging

logger = logging.getLogger(__name__)


def analyse_request(user_prompt: str) -> str:
    """Analyse a user prompt to determine the summary mode."""

    logger.info(f"Analysing user request: {user_prompt}")

    prompt = user_prompt.lower()

    if "bullet" in prompt:
        return "bullet_summary"
    
    if "analyse" in prompt or "analyze" in prompt:
        return "text_analysis"

    return "standard_summary"


def plan_steps(mode: str) -> list[str]:
    """Determine the list of execution steps for a given summary mode."""
    
    if mode == "bullet_summary":
        return ["extract_text", "summarise", "bulletify"]

    if mode == "text_analysis":
        return ["extract_text", "analyse_text"]

    return ["extract_text", "summarise"]