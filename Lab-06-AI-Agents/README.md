\# Lab 06 – Student AI Agent



\## Module

PUSL3205 – Large Language Models and Generative AI



\## Project Overview

This project implements a local AI agent capable of

desktop automation, persistent memory, retrieval-augmented

generation (RAG), and Google Calendar integration.



\## Technologies Used

\- Python 3.12

\- Ollama

\- Llama 3.2 (3B)

\- LangChain

\- SQLite

\- ChromaDB

\- Qwen3 Embedding Model

\- PyAutoGUI

\- Google Calendar API

\- OAuth 2.0



\## Part A – Desktop AI Agent

The agent supports:

\- Opening Windows Calculator

\- Opening Notepad

\- Retrieving the current date and time

\- Searching workspace files

\- Creating text files

\- Retrieving system information



\## Part B – Persistent Memory

SQLite is used to store and retrieve information

across different conversations.



\## Part C – RAG Integration

The agent retrieves academic information from

the university knowledge base using ChromaDB

and the Qwen3 embedding model.



\## Part D – Google Calendar Integration

The Google Calendar API is connected using

OAuth 2.0 authentication.



The agent retrieves the next 10 upcoming

calendar events using read-only access.



\## Project Files

\- agent.py

\- part\_a\_agent.py

\- part\_b\_agent.py

\- part\_c\_agent.py

\- part\_d\_agent.py

\- requirements.txt



\## Installation

1\. Install Python and Ollama.

2\. Download the required Ollama models.

3\. Create and activate a virtual environment.

4\. Install dependencies using requirements.txt.

5\. Configure Google Calendar OAuth credentials.

6\. Run agent.py using Python.



\## Testing and Results

The agent successfully retrieved university

handbook information and upcoming Google

Calendar events.



Google OAuth authentication was also tested

successfully.



\## Limitations

\- The language model may generate inaccurate

&#x20; interpretations of calendar event times.

\- Performance depends on available hardware.

\- Calendar integration requires internet access.

\- RAG accuracy depends on retrieved documents.



\## Security and Privacy

OAuth credentials, authentication tokens,

personal calendar data and private memory

databases must not be uploaded to GitHub.



\## Conclusion

This practical demonstrates how a local large

language model can be extended with external

tools, persistent memory, document retrieval

and Google Calendar integration.



\## Practical Evidence



\- \[Calculator](screenshots/03\_calculator.png)

\- \[Memory Save](screenshots/04\_memory\_save.png)

\- \[Memory Search](screenshots/05\_memory\_search.png)

\- \[Knowledge Retrieval](screenshots/06\_knowledge\_retrieval.png)

\- \[Google Calendar](screenshots/07\_calendar.png)

