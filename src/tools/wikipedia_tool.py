import wikipedia

def get_wikipedia(query):

    try:
        return wikipedia.summary(query, sentences=2)
    except:
        return "No Wikipedia result found."