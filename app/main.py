from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <head><title>PrivLoc</title></head>
        <body style="font-family: Arial; text-align:center; margin-top:50px;">
            <h1>🔐 PrivLoc Backend Running ✅</h1>
            <p>Use Streamlit UI for full functionality</p>
            <a href="http://localhost:8501">Open Streamlit App</a>
        </body>
    </html>
    """

@app.get("/api/privacy")
def privacy_api(noise: str = "Low"):
    if noise == "Low":
        privacy = 40
        utility = 90
    elif noise == "Medium":
        privacy = 65
        utility = 75
    else:
        privacy = 85
        utility = 60

    return {
        "privacy": privacy,
        "utility": utility,
        "risk": 100 - privacy
    }