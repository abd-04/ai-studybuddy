from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from rag.loader import load_pdfs
from rag.splitter import split_docs

def get_retriever():

    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    documents = load_pdfs()
    chunks = split_docs(documents)

    vectorstore = FAISS.from_documents(chunks, embedding=embeddings)

    return vectorstore.as_retriever()