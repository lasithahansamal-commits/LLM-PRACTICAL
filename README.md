\# PUSL3205 – Large Language Models and Generative AI



\## Practical Portfolio – Lab 05 and Lab 06



\### Project Overview



This repository contains practical implementations of a Retrieval-Augmented Generation (RAG) pipeline and an AI agent developed using locally hosted language models.



\## Lab 05 – RAG Pipeline



The RAG system retrieves relevant information from university documents and uses a large language model to generate context-based responses.



\### Technologies Used



\- Python 3.12

\- Ollama

\- Llama 3.2 (3B)

\- Qwen3 Embedding (0.6B)

\- LangChain

\- ChromaDB

\- Streamlit

\- PyMuPDF



\### Main Features



\- PDF document ingestion

\- Text chunking

\- Vector embeddings

\- Persistent vector storage

\- Semantic information retrieval

\- Streamlit user interface



\### Main Files



\- `ingest.py` – Document ingestion

\- `rag\_pipeline.py` – Retrieval and response generation

\- `app.py` – Streamlit interface



\## Lab 06 – AI Agents



This practical explores AI agents capable of interacting with external tools, retrieving information and maintaining persistent memory.



\### Implemented Features



\- Calculator integration

\- Date and time retrieval

\- Notepad integration

\- File management

\- System information retrieval

\- SQLite-based persistent memory

\- University knowledge retrieval

\- Google Calendar integration



\### Practical Parts



\- `part\_a\_agent.py`

\- `part\_b\_agent.py`

\- `part\_c\_agent.py`

\- `part\_d\_agent.py`



Additional implementation details are available in `README\_Lab06.md`.



\## Installation



Create and activate a Python virtual environment:



```powershell

py -3.12 -m venv rag\_env

.\\rag\_env\\Scripts\\Activate.ps1

pip install -r requirements.txt

```



Install the required Ollama models:



```powershell

ollama pull llama3.2:3b

ollama pull qwen3-embedding:0.6b

```



\## Running the Applications



RAG application:



```powershell

streamlit run app.py

```



AI agent:



```powershell

python agent.py

```



\## Security and Privacy



Google OAuth credentials, authentication tokens, local databases and virtual environment files are excluded from the repository using `.gitignore`.



Users must configure their own Google Calendar credentials and provide appropriate source documents locally.



\## Limitations



\- Local CPU processing may increase response time.

\- Small language models may generate inaccurate responses.

\- Retrieved calendar information may be incorrectly interpreted by the language model.

\- RAG response quality depends on document quality and retrieval accuracy.



\## Conclusion



These practical exercises demonstrate document retrieval, local language model integration, tool-based AI agents, persistent memory and external API integration.



This repository was developed for academic and educational purposes.

