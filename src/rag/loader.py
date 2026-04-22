import os
from langchain_community.document_loaders import PyPDFLoader

def load_pdfs(folder_path="data/pdfs"):

    documents = []

    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(folder_path, file))
            documents.extend(loader.load())

    return documents