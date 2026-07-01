import uvicorn
import logging
from src.utils.setup import setup_webscrapper

def main():
    logging.basicConfig(filename='llm-websearch.log', level=logging.INFO)
    setup_webscrapper()
    uvicorn.run(app="src.api.api:launchAPI", factory=True, host="0.0.0.0", port=5000, log_level="trace")

if __name__ == "__main__":
    main()
