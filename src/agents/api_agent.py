from tools.wikipedia_tool import get_wikipedia
from tools.arxiv_tool import get_arxiv

def call_api(query):

    if "research" in query:
        print("[USING ARXIV API]")   
        return get_arxiv(query)

    print("[USING WIKIPEDIA API]")  
    return get_wikipedia(query)