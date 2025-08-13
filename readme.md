# Grammar & Paraphrasing AI Tool

This project is a Python-based web application built with FastAPI that provides robust grammar and spelling checking, an AI-powered rephrasing (paraphrasing) tool, and intelligent suggestions for text improvement. It leverages `language-tool-python` for rule-based grammar/spelling checks and a local **Ollama** instance running the `llama3.2:latest` Large Language Model for advanced AI suggestions and paraphrasing.

## Features

* **Grammar & Spelling Checker:**
    * Highlights grammar errors in **yellow**.
    * Highlights spelling errors in **lightblue**.
    * Provides a corrected, plain-text version of the input.
    * Lists all detected errors with their messages and suggested corrections.
* **AI Suggestions:**
    * Utilizes the `llama3.2:latest` model via Ollama to offer contextual suggestions for improving clarity, conciseness, and overall quality of the text.
* **Paraphrasing Tool:**
    * Generates at least three distinct alternative rephrases for a given text using the `llama3.2:latest` model.
    * Presents paraphrases in a clear, list format on a separate webpage.

## Technologies Used

* **FastAPI:** A modern, fast (high-performance) web framework for building APIs with Python 3.7+.
* **Uvicorn:** An ASGI server for running FastAPI applications.
* **`language-tool-python`:** A Python wrapper for LanguageTool, a powerful open-source grammar, style, and spell checker.
* **Ollama:** A framework for running large language models locally.
* **`llama3.2:latest` (via Ollama):** The AI model used for generating suggestions and paraphrases.
* **`requests`:** Python HTTP library for making requests to the Ollama API.
* **Jinja2:** Templating engine used by FastAPI to render HTML pages.
* **HTML/CSS/JavaScript:** For the responsive and interactive frontend.

## Setup and Installation

Follow these steps to get the application up and running on your local machine.

### Prerequisites

1.  **Python 3.7+:**
    * Download and install from [python.org](https://www.python.org/downloads/).
    * Verify installation: `python --version` or `python3 --version`
2.  **pip (Python Package Installer):**
    * Usually comes with Python. Verify: `pip --version` or `pip3 --version`
3.  **Ollama:**
    * Download and install the Ollama desktop application or command-line tool from [ollama.com](https://ollama.com/).
    * Ensure the Ollama server is running in the background.
4.  **`llama3.2:latest` Model:**
    * Open your terminal or command prompt and pull the model:
        ```bash
        ollama pull llama3.2:latest
        ```
    * You can test it by running `ollama run llama3.2:latest` and typing some text, then `Ctrl+C` to exit.

### Project Setup

1.  **Clone the Repository (or create files manually):**
    If you're getting this code as a set of files, create a project directory (e.g., `ai_text_tools`) and place `main.py` directly inside it. Then, create a subdirectory named `templates` and place `index.html` and `paraphrase.html` inside `templates`.

    ```
    ai_text_tools/
    ├── main.py
    └── templates/
        ├── index.html
        └── paraphrase.html
    ```

2.  **Install Python Dependencies:**
    Navigate into your `ai_text_tools` project directory in your terminal/command prompt:

    ```bash
    cd ai_text_tools
    pip install fastapi uvicorn language-tool-python requests Jinja2 pydantic
    ```

## Running the Application

1.  **Ensure Ollama is Running:**
    Make sure the Ollama application or server is active in the background.

2.  **Start the FastAPI Server:**
    From your `ai_text_tools` directory, run:

    ```bash
    uvicorn main:app --reload
    ```
    * `main`: Refers to the `