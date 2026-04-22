import arxiv

def get_arxiv(query):

    search = arxiv.Search(query=query, max_results=2)

    results = []

    for paper in search.results():
        results.append(paper.title + ": " + paper.summary[:200])

    return "\n".join(results) if results else "No papers found."