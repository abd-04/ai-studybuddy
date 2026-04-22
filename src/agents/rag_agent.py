from rag.vectorstore import get_retriever

retriever = get_retriever()

def retrieve_docs(query):
    docs = retriever.get_relevant_documents(query)

    context = "\n".join([doc.page_content for doc in docs])

    print("\n[DEBUG RAG CONTEXT]:\n", context[:300])  # 👈 ADD

    return context