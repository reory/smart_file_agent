# Simple CLI entry point. (Command Line Interface)

import logging
import webbrowser
from pathlib import Path

from smart_file_agent.agent.agent_core import run_agent
from smart_file_agent.agent.output import format_html, format_markdown

from .agent.logging_config import setup_logging

logger = logging.getLogger(__name__)

setup_logging()


def main():
    """Process a file using the agent and display the results."""

    logger.info("CLI started")

    file_path = input("Enter file path: ").strip()
    prompt = input("What would you like to do? ").strip()

    print()
    
    try:
        output = run_agent(file_path, prompt)

        # Let the user choose how to view the results
        print("\nChoose output format:")
        print("1. Terminal (Markdown)")
        print("2. HTML Report")

        choice = input(
            "Enter your choice (1/2, default: 1): "
        ).strip()

        if choice == "2":
            # Generate HTML report
            html = format_html(output)

            source_name = Path(output["metadata"]["name"]).stem
            mode= output["mode"]

            # Include processing mode in the filename
            base_name = f"{source_name}_{mode}_report"

            report_path = Path(f"{base_name}.html")

            # Find an available filename
            counter = 1

            while report_path.exists():
                report_path = Path(f"{base_name}_{counter}.html")
                counter += 1
            
            # Save HTML file
            report_path.write_text(html, encoding="utf-8")

            logger.info("HTML report saved successfully")

            print(f"\n🤖 HTML report created: {report_path.resolve()}")

            # Open in default browser
            webbrowser.open(report_path.resolve().as_uri())

        else:
            # Preserve existing terminal output
            md = format_markdown(output)
    
            logger.info("Agent returned output successfully")
            print("\n" + "="*60)
            print("AGENT OUTPUT")
            print("="*60 + "\n")
            print(md)
            print("\n" + "="*60 + "\n")
    
    except FileNotFoundError as e:
        print("\n❗ Operation cancelled.")
        print(str(e))
        print("Please try again with a valid file.\n")


if __name__ == "__main__":
    main()