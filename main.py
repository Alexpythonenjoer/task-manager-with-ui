from fastapi import FastAPI
from router import router

app = FastAPI(title="Task Manager API", version="1.0")
app.include_router(router)