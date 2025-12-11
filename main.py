from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from pathlib import Path

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def read_root():
    html_file = Path("index.html").read_text(encoding="utf-8")
    return HTMLResponse(content=html_file, status_code=200)

@app.get("/robots.txt", include_in_schema=False)
def robots():
    return FileResponse("robots.txt", media_type="text/plain")


