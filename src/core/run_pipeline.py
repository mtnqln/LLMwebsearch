from src.core.clean_pages import clean_pages
from src.core.scrap_pages import scrap_pages
from src.core.search_web import search_web
from src.utils.setup import setup_webscrapper

def run_websearch(question:str):
    # Retrieving top matching url for the question
    urls = search_web(question=question)
    
    # Using the web scrapper server obscura+playwright
    pages = scrap_pages(urls=urls)

    # Cleaning pages BeautifulSoup + readibility
    cleaned_content = clean_pages(pages=pages,urls=urls)

    return cleaned_content