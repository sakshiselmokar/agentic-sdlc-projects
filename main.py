from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow CORS for all origins (development convenience)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/login", response_class=HTMLResponse)
def login_page():
    html_content = (
        "<!DOCTYPE html>"
        "<html><head><title>Login</title></head>"
        "<body>"
        "<h1>Sign In</h1>"
        "<form method=\"post\" action=\"/login\">"
        "<label for=\"email\">Email:</label>"
        "<input type=\"email\" id=\"email\" name=\"email\" required placeholder=\"example@domain.com\"/>"
        "<br/>"
        "<label for=\"password\">Password:</label>"
        "<input type=\"password\" id=\"password\" name=\"password\" required minlength=\"8\"/>"
        "<br/>"
        "<button type=\"submit\">Login</button>"
        "</form>"
        "</body></html>"
    )
    return HTMLResponse(content=html_content)
