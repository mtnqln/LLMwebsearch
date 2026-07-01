from fastapi import FastAPI
from src.api.dto import Question, Answer
from src.core.run_pipeline import run_websearch
import logging

logger = logging.getLogger(__name__)

def launchAPI():
    app = FastAPI()

    @app.get("/")
    async def root():
        return {"message":"Server alive"}
    
    @app.post("/websearch/")
    def websearch(question:Question):
        logger.info("Received payload. Treating ... ")
        result = run_websearch(question=question.question)
        return Answer(answer=str(result))
    
    return app

