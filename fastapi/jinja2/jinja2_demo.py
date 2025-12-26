import fastapi
import uvicorn
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = fastapi.FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/items/{id}")
async def read_item(request: fastapi.Request, id: str):
    return templates.TemplateResponse("item.html.jinja", {"request": request, "id": id})

if __name__ == "__main__":
    print("start")
    uvicorn.run("jinja2_demo:app", host="0.0.0.0", port=8080, reload=True)