import streamlit as st

st.set_page_config(page_title="University AI Assistant", page_icon="🎓")
st.title("🎓 University AI Assistant")
st.caption("Lab 05 - Retrieval-Augmented Generation (RAG)")

from ingest import ingest_pdf, list_documents

with st.sidebar:
    st.header("Knowledge Base")
    uploaded = st.file_uploader("Upload university PDFs", type=["pdf"], accept_multiple_files=True)
    if st.button("Process Documents", disabled=not uploaded):
        for pdf in uploaded:
            try:
                with st.spinner(f"Processing {pdf.name}..."):
                    message = ingest_pdf(pdf)
                st.success(message)
            except Exception as exc:
                st.error(f"Processing failed: {exc}")
    st.subheader("Stored documents")
    for path in list_documents():
        st.write(path.name)

if "messages" not in st.session_state:
    st.session_state.messages = []

def show_message(message):
    with st.chat_message(message["role"]):
        st.write(message["content"])
        if message.get("sources"):
            with st.expander("Sources"):
                for i, source in enumerate(message["sources"], 1):
                    st.write(f"[Source {i}] {source['document']} - Page {source['page']}")

for message in st.session_state.messages:
    show_message(message)

if question := st.chat_input("Ask a question about the university"):
    user_message = {"role": "user", "content": question}
    st.session_state.messages.append(user_message)
    show_message(user_message)
    try:
        with st.spinner("Retrieving documents and generating answer..."):
            from rag_pipeline import ask_university
            result = ask_university(question)
        answer = {"role": "assistant", "content": result["answer"], "sources": result["sources"]}
        st.session_state.messages.append(answer)
        show_message(answer)
    except Exception as exc:
        st.error(f"Unable to answer: {exc}")
