from fastapi import FastAPI

from presentation.routers import health

app = FastAPI(title="Vou Nada! API", version="0.1.0")

app.include_router(health.router)
