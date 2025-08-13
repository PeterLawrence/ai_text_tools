# Grammar & Paraphrasing AI Tool

This project is a Python-based web application built with FastAPI that provides robust grammar and spelling checking, an AI-powered rephrasing (paraphrasing) tool, and intelligent suggestions for text improvement. It leverages `language-tool-python` for rule-based grammar/spelling checks and a local **Ollama** instance running the `llama3.2:latest` Large Language Model for advanced AI suggestions and paraphrasing.

## Features

* **Grammar & Spelling Checker:**
    * Highlights grammar errors in **yellow**.
    * Highlights spelling errors in **lightblue**.
    * Provides a corrected version of the input.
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
    uvicorn main:app
    ```
    * `main`: Refers to the `main.py` file.
    * `app`: Refers to the `FastAPI()` instance within `main.py`.
    * `--reload`: (Optional, but recommended for development) Automatically reloads the server when code changes are detected.

3.  **Access the Web Interface:**
    Open your web browser and go to:
    `http://127.0.0.1:8000/`

    You will land on the Grammar & Spelling Checker page. Use the navigation links at the top to switch to the "Paraphrasing Tool".

## Usage

### Grammar & Spelling Checker

1.  Navigate to `http://127.0.0.1:8000/`.
2.  Enter your text into the provided textarea.
3.  Click the "Check Text" button.
4.  The output section will display:
    * A **highlighted version** of the corrected text, where grammar errors are highlighted in **green** and spelling errors in **aqua**.
    * A list of **detected errors**, indicating the original error, its suggested correction, and the rule message.
    * **AI Suggestions** from `llama3.2:latest` for general improvement.

**Example Input:**
`I has a speling erors in this sentense. This is a very bad gramar and it needs to be fixxed. They was running quick.`

### Paraphrasing Tool

1.  Navigate to `http://127.0.0.1:8000/paraphrase_tool`.
2.  Enter the text you wish to rephrase into the textarea.
3.  Click the "Generate Paraphrases" button.
4.  The "Generated Paraphrases" section will display at least three alternative ways of expressing your input text, generated by the AI model.

**Example Input:**
`The quick brown fox jumps over the lazy dog.`

## Troubleshooting

* **`AttributeError: 'Match' object has no attribute 'errorlength'`**: Ensure you are using `match.errorLength` (capital L) as per `language-tool-python`'s convention. The provided code in the `main.py` already includes this correction.
* **`'str' object has no attribute 'name'`**: This error occurs if `match.category` is treated as an object with a `.name` attribute. `match.category` is a string directly. The provided `main.py` has been updated to reflect this.
* **"Error communicating with Ollama" / "No AI suggestions / paraphrases"**:
    * **Verify Ollama is running:** Ensure the Ollama application is open and its server is active.
    * **Verify Model is Downloaded:** Double-check that `llama3.2:latest` was successfully pulled (`ollama pull llama3.2:latest`).
    * **Check Ollama API URL:** Ensure `OLLAMA_API_URL` in `main.py` is `http://localhost:11434/api/generate`.
    * **Network Issues/Firewall:** Temporarily disable your firewall to see if it's blocking the connection to Ollama (port 11434).
    * **Timeout:** AI model responses can sometimes take longer. I've increased the timeout in the code to 90 seconds, but for very long texts or slower machines/models, you might need to increase it further.
* **"Invalid JSON response from Ollama"**: This usually indicates an unexpected response from the Ollama server, possibly due to a model issue or a corrupted response. Restarting Ollama and the FastAPI app might help.