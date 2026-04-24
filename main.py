from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from router import router

app = FastAPI(title="Task Manager API", version="1.0")


app.mount("/static", StaticFiles(directory="static"), name="static")


app.include_router(router)


@app.get("/")
async def root():
    from fastapi.responses import FileResponse
    return FileResponse("static/index.html")