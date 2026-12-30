# 🗄️ Smart File Agent

![Python Version](https://img.shields.io/badge/python-3.12-blue)
![Last Commit](https://img.shields.io/github/last-commit/reory/smart_file_agent?cacheSeconds=60)
![Repo Size](https://img.shields.io/github/repo-size/reory/smart_file_agent?cacheSeconds=60)
![License](https://img.shields.io/badge/License-MIT-green)

![Python](https://img.shields.io/badge/Python-3.12-blue)

A tiny, educational demonstration of an agentic AI pipeline built entirely in Python.
No LLMs. No extrnal AI APIs. No cloud services.

Smart File Agent v3.0 supports both terminal Markdown output
and standalone HTML reports, generated entirely using Python's standard library.

---

## 📑 Table of Contents

- [Why Was This Built](#-why-was-this-built)
- [Design Philosophy](#-design-philosophy)
- [Agent Pipeline](#-agent-pipeline)
- [Screenshots](#-screenshots)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Running the Agent](#️-running-the-agent)
- [HTML Reports](#-html-reports)
- [Supported Prompts](#-supported-prompts)
- [How It Works](#️-how-it-works)
- [Example Output](#-example-output)
- [Testing](#-testing)
- [Roadmap Features](#️-roadmap-features)


---

## 🧠 Why Was This Built

Smart File Agent is a miniature implementation of an agentic AI workflow.

The project demonstrates how modern AI systems are commonly structured:

- File ingestion
- Analyse Request 
- Execute Tools
- Persistent Memory
- Track Reasoning
- Markdown Output

Unlike production AI systems, Smart File Agent intentionally avoids external AI APIs and large frameworks. The focus is on understanding the architecture rather than hiding the logic behind a model.

---

## 🎯 Design Philosophy

Many AI tutorials jump directly to calling a model API.

This project takes the opposite approach.

The goal is to demonstrate:

- How an agent receives information
- How requests are analysed
- How plans are created
- How tools are selected
- How outputs are generated

Everything is intentionally small, readable, and educational.

The system uses simple rule-based reasoning rather than a large language model.

---

## 🔄 Agent Pipeline

The Smart File Agent follows a straightforward processing workflow:

```text
File
  │
  ▼
Ingestion
  │
  ▼
Request Analysis
  │
  ▼
Planning
  │
  ▼
Tool Execution
  │
  ▼
Structured Output
```

Current processing modes:

- Standard summary
- Bullet-point summary
- Text analysis

---

## 📸 Screenshots

Smart File Agent v2 architecture showing the complete processing pipeline from file ingestion and request analysis through tool execution, memory persistence, reasoning traces, and structured output.

![Logic flow of the Smart File Agent](smart_file_agent/agent/screenshots/agentic_system.png)

---

## 📁 Project Structure

```plaintext
smart_file_agent/
├── smart_file_agent/
│   ├── __init__.py
│   ├── main.py
│   └── agent/
│       ├── __init__.py
│       ├── agent_core.py
│       ├── ingestion.py
│       ├── logging_config.py
│       ├── memory.py
│       ├── output.py
│       ├── processing.py
│       ├── tool_registry.py
│       └── tools.py
│
├── tests/
│   ├── test_agent_core.py
│   ├── test_ingestion.py
│   ├── test_logging_config.py
│   ├── test_main.py
│   ├── test_memory.py
│   ├── test_output.py
│   ├── test_processing.py
│   ├── test_tool_registry.py
│   ├── test_tools.py
│   └── test_tools_hypothesis.py
│
├── CONTRIBUTING.md
├── LICENSE.md
├── pyproject.toml
└── README.md
```

---

## 📦 Installation

This project uses **uv** for dependency management.

Install dependencies:

```bash
uv sync
```

---

## ▶️ Running the Agent

From the project root:

```bash
uv run python -m smart_file_agent.main
```

You will be prompted for:

```text
Enter file path:
```

and

```text
What would you like to do?
```

Example:

```text
Enter file path: test_document.txt
What would you like to do? bulletify
```

### Using Your Own Documents

Smart File Agent allows users to process their own local
UTF-8 text documents.

When prompted, enter the path to a document on your computer.

Example:

```text
Enter file path: path/to/your/document.txt
What would you like to do? summarise this
```

---

## 🌐 HTML Reports

Smart File Agent v3.0 allows users to choose how they want to
view their document-processing results.

Two output formats are available:

1. **Terminal (Markdown)** - Displays results directly in the terminal.
2. **HTML Report** - Generates a standalone HTML document and opens
   it automatically in the default web browser.

### Choosing an Output Format

Run the application:

```bash
uv run python -m smart_file_agent.main
```

Enter a document path and processing request.

After processing, the agent displays:

```text
Choose output format:
1. Terminal (Markdown)
2. HTML Report
Enter your choice (1/2, default: 1):
```

Press **Enter** or select `1` to display the original terminal output.

Select `2` to generate and open an HTML report.

### HTML Report Features

Each HTML report includes:

- 🤖 A friendly robot mascot
- 📄 Document filename and processing mode
- 📝 Formatted summaries, bullet points, or text analysis
- 🧠 Expandable reasoning traces
- ⏱️ Tool execution timings
- 🎨 Responsive styling
- 🌙 Automatic light and dark modes
- 🔒 Escaped document content for safer HTML rendering

### Report File Naming

HTML reports are saved locally in the directory where the
application is executed.

Filenames include the original document name and processing mode.

For example:

```text
test_document_standard_summary_report.html
test_document_bullet_summary_report.html
test_document_text_analysis_report.html
```

If a report already exists, the agent adds a numerical suffix:

```text
test_document_bullet_summary_report_1.html
test_document_bullet_summary_report_2.html
```

This preserves previously generated reports during normal
sequential use.

### Pure Python Implementation

HTML reports are generated using Python's standard library.

No external web frameworks, CSS libraries, JavaScript
dependencies, cloud services, or AI APIs are required.

Reports are self-contained and can be opened locally
without an internet connection.

---

## 💬 Supported Prompts

The agent currently supports natural-language requests such as
The request analyser determines which execution mode should be used.

### Summaries

```text
summarise this
```

```text
give me a summary
```

```text
summarise the file
```

```text
what is this file about
```

### Bullet Summaries

```text
bulletify
```

```text
give me bullet points
```

```text
turn this into bullets
```

```text
bullet summary please
```

### 📊 Text Analysis

Analyse a document using Python's built-in text-processing
capabilities.

```text
analyse this
```

```text
analyse this document
```

```text
analyze this file
```

```text
analyse the text
```

The agent returns:

- Word count
- Sentence count
- Character count
- Average words per sentence
- Five frequently occurring keywords

---

## ⚙️ How It Works

### 🔧 Tool Registry

The agent uses a lightweight Python dictionary to register
and execute text-processing tools.

Tools are selected dynamically by name, allowing new
capabilities to be added without modifying the agent's
execution logic.

The registry uses only Python's standard library.

### 📊 Text Analysis

The agent provides rule-based document analysis using
Python's standard library.

It calculates word counts, approximate sentence counts, character counts, average words per sentence, and frequently occurring keywords.

Sentence counts are approximate and depend on punctuation
and document formatting.

### 📥 Ingestion Layer

**ingestion.py**

Responsibilities:

- Load files
- Extract metadata
- Provide fuzzy filename matching
- Handle file-related errors

---

### 🧠 Processing Layer

**processing.py**

Responsibilities:

- Analyse user intention
- Determine operating mode
- Build execution plans

---

### 🛠️ Tool Layer

**tools.py**

Current tools:

- `summarise_text()` - Generates heuristic summaries.
- `bulletify()` - Converts summaries into bullet points.
- `extract_keywords()` - Extracts frequently occurring keywords.
- `analyse_text()` - Calculates document statistics.

These tools perform the actual transformations on the input content.

---

### 🤖 Agent Core

**agent_core.py**

Responsibilities:

- Execute the processing pipeline
- Track reasoning steps
- Execute tools
- Record timing information
- Build trace output

---

### 📝 Output Layer

**output.py**

The output layer converts structured agent results into
user-readable formats.

Current formatters:

- `format_markdown()` - Generates terminal Markdown output.
- `format_html()` - Generates standalone HTML reports.

HTML reports include embedded CSS, escaped document content,
and expandable reasoning traces.

**main.py** handles output-format selection, local HTML
file creation, and opening reports in the default browser.

---

## 🧾 Example Output

```text
============================================================

AGENT OUTPUT

============================================================

Summary of project_notes.txt

Mode: bullet_summary

Steps: extract_text, summarise, bulletify

- Opening idea: ...
- Key detail: ...
- Keywords: ...

============================================================
```

---

## 🧪 Testing

Run the full test suite:

```bash
uv run pytest
```

Run test coverage:

```bash
uv run pytest --cov
```

The project includes:

- pytest
- pytest-cov
- hypothesis

Example coverage run:

```bash
uv run pytest --cov=smart_file_agent
```

---

## 🛣️ Roadmap Features

- [x] Agent orchestration pipeline
- [x] Reasoning traces
- [x] Timing metrics
- [x] Fuzzy file matching
- [x] Structured markdown output
- [x] Property-based testing with Hypothesis
- [x] Memory system
- [x] Tool registry
- [x] Additional text-processing tools
- [x] Export formats beyond Markdown (HTML reports)
- [ ] Word document ingestion (.docx) using Python's standard library
- [ ] Lightweight HTTP API (Python standard library)

---

Built by **Roy Peters** 😁
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Roy%20Peters-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/roy-p-74980b382/)

