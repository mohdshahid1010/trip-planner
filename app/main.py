import logging
import uvicorn

from fastapi import FastAPI
from app.api.routes import router as api_router
from app.utils.gunicorn_config import host, port


def create_app() -> FastAPI:
    app = FastAPI(
        title="OpenAI Trip Planner Service",
        version="1.0.0",
        debug=True
    )

    app.include_router(api_router, prefix="/api")

    @app.get("/")
    def root():
        return {"message": "Welcome to the OpenAI Trip Planner Service!"}

    return app


app = create_app()

if __name__ == "__main__":

    try:
        logging.basicConfig(level=logging.INFO)
        logging.info("Starting OpenAI Trip Planner API...")
        uvicorn.run("app.main:app", host=host, port=port, reload=True)
        logging.info("Application is UP!")

    except Exception as e:
        logging.error(f"Application failed to start {e}")
