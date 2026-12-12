import random
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def random_color():
    color = f"#{random.randint(0, 0xFFFFFF):06x}".upper()
    return f"""
    <html>
      <head><title>Color</title><meta charset="utf-8"></head>
      <body style="background-color: {color}; display: flex; flex-direction: column; justify-content: center; align-items: center; height: 100vh; margin: 0; font-family: sans-serif;">
        <div style="background: #fff; padding: 15px 35px; border-radius: 8px; font-size: 28px; font-weight: bold; box-shadow: 0 4px 10px rgba(0,0,0,0.2);">
          {color}
        </div>
        <button onclick="location.reload()" style="margin-top: 15px; padding: 10px 25px; font-size: 16px; background: #222; color: #fff; border: none; border-radius: 6px; cursor: pointer;">
          Цвет
        </button>
      </body>
    </html>
    """
