# Day 01 – Ollama and Groq API Setup

## 1. Assignment Description
The objective of this assignment is to install and run Ollama, set up a Python virtual environment, configure Groq API, and interact with Large Language Models (LLMs) using Python.

## 2. Ollama Installation
- Installed Ollama on Windows.
- Verified installation using `ollama --version`.
- Downloaded and executed the `llama3.2` model.
- Tested the model using PowerShell.
- Explored Ollama REST API.

## 3. Groq API Setup
- Created a Python virtual environment.
- Activated the virtual environment.
- Upgraded pip.
- Installed `llm` and `llm-groq` packages.
- Configured the Groq API key.

## 4. Python Scripts Explanation

| File Name | Description |
|---|---|
| 1_groq_demo.py | Basic Groq API call using LLM library. |
| 2_groq_message_response.py | Demonstrates system prompts and independent API calls. |
| 3_groq_chat_history.py | Demonstrates multi-turn conversation using conversation history. |
| request_api.py | Connects to Groq REST API using Python requests. |
| groq_test.py | Tests the Groq API connection. |

## 5. Commands Used

```powershell
ollama --version
ollama run llama3.2
ollama list
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install llm
pip install llm-groq
python 1_groq_demo.py
python 2_groq_message_response.py
python 3_groq_chat_history.py
python request_api.py
```

## 6. Execution Results

- Ollama installation verified successfully.
- Local LLM model executed successfully.
- Python virtual environment created and activated.
- Groq API connection successful.
- Python scripts executed successfully.
- REST API returned HTTP Status Code: 200.
- AI-generated responses received successfully.

## 7. Output Screenshots

| Screenshot | Description |
|---|---|
| ollama-output.png | Ollama model execution |
| Groq_Demo.png | Basic Groq API response |
| Message_Response.png | System message response |
| Chat_History.png | Multi-turn conversation |
| Request_API.png | Groq REST API response |

## 8. Conclusion

Successfully completed Day 01 assignment by installing Ollama, configuring Groq API, setting up the Python environment, and executing Python scripts to interact with Large Language Models.
