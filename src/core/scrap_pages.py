from playwright.sync_api import sync_playwright, Playwright
from typing import Optional

def scrap_pages(urls:list[str])->list[str]:
    """
    Retrieve HTML content for a list of given url

    Parameters
    ----------
    urls : list[str]
        Url to scrap HTML from

    Returns
    -------
    list[str]
        HTML content for each pages

    Raises
    ------
    ValueError
        If pages content retrieval failed
    """
    with sync_playwright() as playwright:
        output = _run(playwright=playwright,urls=urls)
    if output:
        return output
    else:
        raise ValueError("No pages retrieved")

def _run(playwright:Playwright,urls:Optional[list[str]])->Optional[list[str]]:
    browser = playwright.chromium.connect_over_cdp(endpoint_url='ws://127.0.0.1:9222',is_local=True)
    if browser.is_connected():
        print(f"Connected to Obscura")
    page = browser.new_page() # automaticaly create a new context

    if urls:
        output = []
        for url in urls:
            page.goto(url,wait_until='domcontentloaded')
            output.append(page.content())
        browser.close()
        return output
    else:
        print("No urls given to playwright")
        browser.close()


if __name__=="__main__":
    url = "https://example.com/"
    output = scrap_pages(urls=[url])
    if output:
        print(f"Scraped : {url} and retrieved : {output[0]}")
    
