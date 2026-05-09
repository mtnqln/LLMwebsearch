from readability import Document
from bs4 import BeautifulSoup

def clean_pages(pages: list[str],urls:list[str])->list[dict[str,str]]:
    """
    Clean pages by retrieving only the title and content without HTML tags

    Parameters
    ----------
    pages : list[str]
    urls : list[str]

    Returns
    -------
    list[dict[str,str]]
        List of dict containing the url title and summary for a given pages
    """
    output:list[dict[str,str]] = []
    for index,page in enumerate(pages):
        doc = Document(input=page)
        soup = BeautifulSoup(doc.summary(),'html.parser') # Cleaning the html tags
        output.append({
            "url":urls[index],
            "title":doc.title(),
            "summary":soup.get_text()
        })
    return output