from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Depends
from pydantic import BaseModel, ValidationError

app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/", response_class=HTMLResponse)
def get_calculator():
    html_content = """
    <!DOCTYPE html>
    <html lang=\"en\">
    <head>
        <meta charset=\"UTF-8\" />
        <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\" />
        <title>WebCalc</title>
        <style>
            .op-btn { padding: 10px; margin: 5px; cursor: pointer; }
            .active { background-color: #4caf50; color: white; }
        </style>
    </head>
    <body>
        <h1>WebCalc</h1>
        <input type=\"number\" id=\"num1\" placeholder=\"First number\" />
        <input type=\"number\" id=\"num2\" placeholder=\"Second number\" />
        <div id=\"operations\">
            <button class=\"op-btn\" id=\"add\">Add</button>
            <button class=\"op-btn\" id=\"sub\">Sub</button>
            <button class=\"op-btn\" id=\"mul\">Mul</button>
            <button class=\"op-btn\" id=\"div\">Div</button>
        </div>
        <div id=\"result\"></div>
        <script>
            // Operation selection behavior: only one active at a time
            const buttons = document.querySelectorAll('.op-btn');
            buttons.forEach(btn => {
                btn.addEventListener('click', () => {
                    buttons.forEach(b => b.classList.remove('active'));
                    btn.classList.add('active');
                });
            });
        </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content, status_code=200)

# Placeholder validation endpoint used in earlier tickets
@app.post("/validate")
def validate_numbers(payload: dict):
    try:
        num1 = float(payload.get('num1') or 0)
        num2 = float(payload.get('num2') or 0)
    except ValueError:
        raise HTTPException(status_code=400, detail="Both inputs must be numeric")
    return {"ok": True}
