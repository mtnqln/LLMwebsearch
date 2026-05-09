import uvicorn
import logging
from utils.setup import setup_webscrapper

def main():
    logging.basicConfig(filename='myapp.log', level=logging.INFO)
    setup_webscrapper()
    uvicorn.run(app="api.api:launchAPI", factory=True, host="127.0.0.1", port=5000, log_level="trace")

if __name__ == "__main__":
    main()
