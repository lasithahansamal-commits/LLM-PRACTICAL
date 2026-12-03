# Lab 05 – Retrieval-Augmented Generation (RAG)



## 1. Objective



The objective of this laboratory session was to develop a Retrieval-Augmented Generation (RAG) application that retrieves relevant information from university documents and generates context-based responses using a locally hosted large language model.



## 2. Technologies Used



- Python 3.12

- Ollama

- Llama 3.2 (3B)

- Qwen3 Embedding (0.6B)

- LangChain

- ChromaDB

- Streamlit

- PyMuPDF



## 3. Implementation



The RAG pipeline was implemented using the following stages:



1\. Upload university PDF documents.

2\. Extract text from the documents.

3\. Divide the extracted text into smaller chunks.

4\. Generate vector embeddings.

5\. Store embeddings in ChromaDB.

6\. Retrieve relevant document chunks based on user queries.

7\. Generate context-based answers using Llama 3.2.

8\. Display responses and document sources through Streamlit.



## 4. Project Files



- `app.py` – Streamlit user interface.

- `ingest.py` – Document ingestion and processing.

- `rag\_pipeline.py` – Retrieval and response generation.

- `requirements.txt` – Python dependencies.

- `screenshots/` – Practical implementation evidence.



## 5. Installation



Install the required Python dependencies:



```powershell

pip install -r requirements.txt

```



Download the required Ollama models:



```powershell

ollama pull llama3.2:3b

ollama pull qwen3-embedding:0.6b

```



## 6. Running the Application



Run the application from the repository root, where the original working files are retained:



```powershell

streamlit run app.py

```



Open the application in a browser:



http://localhost:8501



Upload and process an authorised university PDF document if the knowledge base is empty.



## 7. Results and Practical Evidence



The application successfully generated responses to questions about computing degree programmes and displayed retrieved document references with page numbers.



### RAG Application



![RAG Application](screenshots/01\_rag\_application.png)



### Document Source Retrieval



![Document Sources](screenshots/02\_rag\_sources.png)



## 8. Observations and Limitations



- The application successfully retrieved university document information.

- Source references improved response transparency.

- Local model execution reduced reliance on external LLM services.

- Some generated answers contained repeated information.

- Response accuracy depends on document quality, retrieval relevance and model performance.

- Comprehensive factual accuracy testing has not been completed.

- The reorganised lab folder has not been independently execution-tested.



## 9. Learning Outcomes



Through this laboratory session, I developed practical knowledge of:



- Retrieval-Augmented Generation.

- PDF document processing and text chunking.

- Vector embeddings and similarity search.

- Vector database integration.

- Local large language model deployment.

- Streamlit application development.

- Source-based response generation.



## 10. Conclusion



This laboratory session demonstrated the practical implementation of a RAG-based university AI assistant. The system retrieved relevant document information and generated responses with source references. Further evaluation is required to improve factual accuracy and retrieval quality.

## Practical Evidence

- [RAG Application](screenshots/01_rag_application.png)
- [Retrieved Sources](screenshots/02_rag_sources.png)
