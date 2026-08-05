from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app = FastAPI(
    title='TeachFlow AI',
    version='1.0.0'
)

# Serve static files (CSS, JS, Images)
app.mount("/static", StaticFiles(directory="app/static"), name='static')

templates = Jinja2Templates(directory='app/templates')

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse(
        request=request,
        name='dashboard.html',
        context={}
    )

@app.get('/api/health')
async def health():
    return {
        "status": "healthy",
        "application": "TeachFlow AI",
        "version": "1.0.0"
    }