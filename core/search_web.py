from ddgs import DDGS

def search_web(question:str)->list[str]:
    """
    Search Web pages for a given question

    Parameters
    ----------
    question : str

    Returns
    -------
    list[str]
        List of the 5 best matching url to the question
    """
    ddgs = DDGS(api_url="http://localhost:4479", spawn_api=True)
    results = ddgs.text(question, region="eu-en", max_results=5, safesearch="off", timelimit="y", page=1, backend="auto")
    urls:list[str] = [result["href"] for result in results]

    return urls


