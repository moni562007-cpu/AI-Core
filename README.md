AI-Core – AI Training Journey

About

This repository contains my daily AI training assignments, practical exercises, Python programs, and project outputs.

Day 1 – Ollama & Groq LLM Integration

Objective

Learn local LLM setup and interact with Large Language Models using Groq API.

Implementation

- Installed Ollama on Windows.
- Ran Llama 3.2:1B model locally.
- Created Python virtual environment.
- Installed "llm" and "llm-groq".
- Implemented basic Groq API calls.
- Practiced system prompts and message responses.
- Implemented multi-turn chat history.
- Used Requests for direct Groq REST API calls.

Files

- "1_groq_demo.py"
- "2_groq_message_response.py"
- "3_groq_chat_history.py"
- "request_api.py"
- "groq_test.py"

Day 2 – Support-Ticket Classifier

Objective

Test AI support-ticket classification using different prompting techniques.

Implementation

- Zero-Shot Prompting
- Few-Shot Prompting
- JSON Template Prompting
- Tested five customer support tickets.

Results

Method| Score
Zero-Shot| 5/5
Few-Shot| 5/5
Valid JSON| 5/5

Limitations

- Prompt Injection
- Format Drift

Day 3 – RAG TOP_K Comparison

Objective

Compare Keyword Retrieval and Vector Retrieval using different TOP_K values.

Implementation

- Created five policy documents (POL-01 to POL-05).
- Implemented Keyword Retrieval.
- Implemented Vector Retrieval.
- Tested TOP_K = 1.
- Tested TOP_K = 2.
- Compared retrieval results.
- Tested all five policies.
- Performed separate POL-01-only testing.
- Evaluated retrieved documents and generated responses.

Files

- "README.md"
- "Run1_All_Five_Policies.txt"
- "TOP_K = 1.txt"
- "TOP_K = 2.txt"
- "Task5_Run2_POL01_Only.txt"

Day 4 – Retrieval-Augmented Generation (RAG)

Objective

Understand document chunking, embeddings, keyword retrieval, vector retrieval, and grounded LLM responses.

Implementation

- Loaded Qwen2.5-1.5B-Instruct.
- Generated No-RAG baseline responses.
- Implemented Naive Fixed-Character Chunking.
- Implemented Section-Aware Chunking.
- Created five policy chunks (POL-01 to POL-05).
- Generated embeddings using all-MiniLM-L6-v2.
- Implemented Keyword Retrieval.
- Implemented Vector Retrieval.
- Compared Top-K = 1 results.
- Tested grounded LLM responses.

Technologies & Tools

- Python
- Ollama
- Groq API
- Google Colab
- PyTorch
- Hugging Face Transformers
- Sentence Transformers
- Qwen2.5
- all-MiniLM-L6-v2

Conclusion

This repository documents my hands-on learning journey in Artificial Intelligence, Large Language Models, Prompt Engineering, and Retrieval-Augmented Generation.
